"""Run in Blender 4.3 or later. Read the actual shipped GLBs, not authoring geometry."""
import bpy, math, json, sys, os, struct, bmesh
from mathutils import Vector
from pathlib import Path
base=Path(__file__).resolve().parents[1]
scratch=Path(os.environ.get("BARIND_INTERMEDIATES",base))
settings=json.loads((base/'cameras.json').read_text())
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
jobs=set(args or ['ortho','orbit','billboard','checks'])
def load(lod):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(base/'model'/(lod+'.glb')))
    mesh=[o for o in bpy.data.objects if o.type=='MESH']
    assert len(mesh)==(3 if lod=='interactive' else 1) and all(min(o.dimensions)>0 for o in mesh)
    m=mesh[0]
    if lod!='collision':
        assert len(m.material_slots)==1
        textures=[n for n in m.active_material.node_tree.nodes if n.type=='TEX_IMAGE']
        assert len(textures)==3 and all(tuple(n.image.size)==(128,128) for n in textures)
    print(lod,len(m.data.polygons),'triangles',tuple(m.dimensions),'Blender XYZ')
    return m
def scene_for(lod):
    m=load(lod)
    s=bpy.context.scene
    s.render.engine='CYCLES'
    s.cycles.use_denoising=False
    s.cycles.use_light_tree=False
    s.cycles.use_adaptive_sampling=False
    s.cycles.max_bounces=1
    s.cycles.diffuse_bounces=1
    s.cycles.glossy_bounces=0
    s.cycles.sample_clamp_indirect=1.1
    s.cycles.seed=23
    s.render.use_persistent_data=True
    s.render.resolution_percentage=100
    s.render.film_transparent=True
    s.render.use_stamp_filename=False
    s.render.image_settings.file_format='PNG'
    s.render.image_settings.color_mode='RGBA'
    s.render.image_settings.color_depth='8'
    s.render.image_settings.compression=92
    s.view_settings.view_transform='Standard'
    s.world=bpy.data.worlds.new('Diffuse sky')
    s.world.color=settings['illumination']['sky']
    for src in settings['illumination']['lights']:
        bpy.ops.object.light_add(type='SUN')
        o=bpy.context.object
        o.rotation_euler=(-Vector(src['directionToLight'])).to_track_quat('-Z','Y').to_euler()
        o.data.angle=math.radians(src['angle'])
        o.data.energy=src['energy']
        o.data.color=src['color']
    bpy.ops.object.camera_add()
    s.camera=bpy.context.object
    s.camera.data.type='ORTHO'
    s.camera.data.clip_start=.1
    s.camera.data.clip_end=100.
    return s
def shot(s,location,focus,span,w,h,path,samples):
    cam=s.camera
    cam.location=location
    view=Vector(focus)-Vector(location)
    cam.rotation_euler=(0,0,0) if abs(view[2])+1e-5>=view.length else view.to_track_quat('-Z','Y').to_euler()
    cam.data.ortho_scale=span
    s.render.resolution_x=w
    s.render.resolution_y=h
    s.cycles.samples=samples
    path.parent.mkdir(exist_ok=True,parents=True)
    s.render.filepath=str(path)
    bpy.ops.render.render(write_still=True)
def ring(s,rig,count,out,samples,azimuth_offset=0.,start=0,end=None):
    target=Vector(rig['target'])
    phi=math.radians(rig['elevation'])
    for i in range(start,count if end is None else end):
        a=(i+azimuth_offset)*math.tau/count
        offset=Vector((math.sin(a)*math.cos(phi),-math.cos(a)*math.cos(phi),math.sin(phi)))*20.
        shot(s,target+offset,target,rig['span'],*rig['size'],out/f'{i:02d}.png',samples)
if 'checks' in jobs:
    for lod in ['LOD2','LOD1','collision']:load(lod)
s=scene_for('LOD0')
if 'ortho' in jobs or 'quick' in jobs:
    for name,rig in settings['orthographic'].items():
        shot(s,rig['eye'],rig['target'],rig['span'],*rig['size'],base/'render'/(name+'.png'),3 if 'quick' in jobs else 96)
if 'orbit' in jobs:
    rig=settings['orbit']
    ring(s,rig,rig['frames'],scratch/'.frames',22,start=int(os.getenv('BARIND_ORBIT_START','0')),end=int(os.getenv('BARIND_ORBIT_END',rig['frames'])))
if 'billboard' in jobs:
    rig=settings['impostor']
    ring(s,rig,rig['frames'],base/'billboard',14)
    ring(s,dict(rig,elevation=rig['highElevation']),rig['frames'],base/'billboard'/'high',14)
    target=Vector(rig['target'])
    shot(s,target+Vector((0,0,20)),target,rig['span'],*rig['size'],base/'billboard'/'top.png',16)
if 'lod' in jobs:
    rig=settings['impostor']
    for lod in ['LOD0','LOD1','LOD2']:
        s=scene_for(lod)
        ring(s,dict(rig,size=[512,512]),8,scratch/'.checks'/lod,8)
        if lod=='LOD2':
            ring(s,rig,rig['frames'],scratch/'.checks'/lod/'mid',16,.5)
            high=dict(rig,elevation=rig['highElevation'])
            ring(s,high,rig['frames'],scratch/'.checks'/lod/'high',16,.5)
            target=Vector(rig['target'])
            shot(s,target+Vector((0,0,20)),target,rig['span'],*rig['size'],scratch/'.checks'/lod/'top.png',16)
if 'edit' in jobs:
    import numpy as np
    # Build editable, independently selectable assemblies without remeshing.
    s=scene_for('LOD0')
    original=next(o for o in s.objects if o.type=='MESH')
    s.unit_settings.system='METRIC'
    s.render.fps=24
    s.frame_start=1
    s.frame_end=49
    raw=(base/'model'/'LOD0.glb').read_bytes()
    j=struct.unpack_from('<I',raw,12)[0]
    doc=json.loads(raw[20:20+j])
    groups=doc['meshes'][0]['extras']['startIndexByComponent']
    groups=groups+[['END',len(original.data.polygons)*3]]
    objects={}
    joint={r['name']:r for r in settings['doors']}
    for n in original.active_material.node_tree.nodes:
        if n.type=='VERTEX_COLOR':n.layer_name='Color'
    for (name,a),(_,b) in zip(groups,groups[1:]):
        bm=bmesh.new()
        bm.from_mesh(original.data)
        bm.faces.ensure_lookup_table()
        keep=set(list(bm.faces)[a//3:b//3])
        bmesh.ops.delete(bm,geom=[f for f in bm.faces if f not in keep],context='FACES')
        mesh=bpy.data.meshes.new(name)
        bm.to_mesh(mesh)
        bm.free()
        mesh.materials.append(original.active_material)
        assert len(mesh.polygons)==(b-a)//3 and len(mesh.uv_layers)>0 and mesh.color_attributes
        mesh.color_attributes.active_color_index=0
        mesh.color_attributes.render_color_index=0
        obj=bpy.data.objects.new(name,mesh)
        s.collection.objects.link(obj)
        obj.matrix_world=original.matrix_world.copy()
        if name in joint:
            spec=joint[name]
            x,z,w=spec['pivot']
            pivot=Vector((x,-w,z))
            for v in obj.data.vertices:v.co-=pivot
            obj.location=pivot
            for f,r in [(1,0),(25,spec['degreesOpenY']),(49,0)]:
                obj.rotation_euler.z=math.radians(r)
                obj.keyframe_insert(data_path='rotation_euler',index=2,frame=f)
            for fc in obj.animation_data.action.fcurves:
                for key in fc.keyframe_points:key.interpolation='LINEAR'
        objects[name]=obj
    bpy.data.objects.remove(original,do_unlink=True)
    s.frame_set(1)
    s.camera.location=(8,-14,7.4)
    s.camera.rotation_euler=(Vector((0.,0.,1.88))-s.camera.location).to_track_quat('-Z','Y').to_euler()
    s.camera.data.ortho_scale=11.7
    s.render.resolution_x=972;s.render.resolution_y=729
    s.cycles.samples=48
    s.render.filepath='//Barind.png'
    bpy.ops.file.pack_all()
    assert all(i.packed_file for i in bpy.data.images if i.type=='IMAGE')
    s.cycles.use_persistent_data=False
    path=str(base/'model'/'Barind.blend')
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=path,compress=True)
    bpy.ops.wm.open_mainfile(filepath=path)
    s=bpy.context.scene
    assert sum(len(o.data.polygons) for o in s.objects if o.type=='MESH')==groups[-1][1]//3
    for f in range(1,50):
        s.frame_set(f)
        target=math.radians(90)*min(f-1,49-f)/24
        assert abs(bpy.data.objects['West entry'].rotation_euler.z-target)<1e-6
    s.frame_set(1)
    # Same framing as the GLB; compare a second independent load of the packed file.
    rig=settings['orthographic']['front']
    shot(s,rig['eye'],rig['target'],rig['span'],*rig['size'],scratch/'edit-proof.png',16)
    s.frame_set(25)
    for name in ['Corrugated tin pitches','Folded ridge and barge trim','Interior timberwork','Slope-seated barge laths']:
        bpy.data.objects[name].hide_render=True
    shot(s,(3.9,-10.5,21),(0,-.24,2.02),12.15,768,588,base/'render'/'cutaway.png',36)
if 'entry' in jobs:
    s=scene_for('interactive')
    k=bpy.data.objects['West entry hinge']
    anim=k.animation_data.action or next(t.strips[0].action for t in k.animation_data.nla_tracks if len(t.strips))
    a,b=anim.frame_range
    for t,tag in [(0,'closed'),(.125,'quarter'),(.25,'half'),(.375,'three-quarter'),(.5,'open'),(.625,'return-three-quarter'),(1,'again')]:
        f=a+t*(b-a);s.frame_set(int(f),subframe=f-int(f))
        assert abs(k.matrix_local.to_quaternion().angle-min(t,1-t)*math.pi)<1e-5
        if t<1:shot(s,(.64,-7.9,2.33),(0,-1.05,1.62),2.7,456,430,base/'render'/('door-'+tag+'.png'),48)
if 'details' in jobs:
    s=scene_for('LOD0')
    shot(s,(12.1,-3.9,3.92),(4.03,-.25,3.63),5.9,624,408,base/'render'/'gable-detail.png',64)
    shot(s,(3.1,-7.9,3.14),(0,-2.72,.25),2.95,576,416,base/'render'/'tread-detail.png',64)
