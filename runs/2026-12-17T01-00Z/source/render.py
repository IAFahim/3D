"""Run in Blender 4.3 or later. Read the actual shipped GLBs, not authoring geometry."""
import bpy, math, json, sys, os, struct, bmesh
from mathutils import Vector
from pathlib import Path
base=Path(__file__).resolve().parents[1]
scratch=Path(os.environ.get("DELTA_INTERMEDIATES",base))
settings=json.loads((base/'cameras.json').read_text())
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
jobs=set(args or ['ortho','orbit','billboard','checks'])
def load(lod):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(base/'model'/(lod+'.glb')))
    mesh=[o for o in bpy.data.objects if o.type=='MESH']
    assert len(mesh)==(7 if lod=='interactive' else 1) and all(min(o.dimensions)>0 for o in mesh)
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
        shot(s,rig['eye'],rig['target'],rig['span'],*rig['size'],base/'render'/(name+'.png'),3 if 'quick' in jobs else 48)
if 'orbit' in jobs:
    rig=settings['orbit']
    ring(s,rig,rig['frames'],scratch/'.frames',12,start=int(os.getenv('DELTA_ORBIT_START','0')),end=int(os.getenv('DELTA_ORBIT_END',rig['frames'])))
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
if 'beauty' in jobs:
    target=Vector(settings['orbit']['target'])
    shot(s,target+Vector((8.,-14.,5.4)),target,11.4,1000,720,base/'render'/'perspective.png',32)


if 'shell' in jobs:
    # Existing GLB faces only: open the real leaves and cut off the veranda/roof assembly.
    s=scene_for('LOD0')
    obj=next(x for x in s.objects if x.type=='MESH')
    raw=(base/'model'/'LOD0.glb').read_bytes()
    j=20+struct.unpack_from('<I',raw,12)[0]
    pairs=json.loads(raw[20:j])['meshes'][0]['extras']['startIndexByComponent']
    group={k:(v//3,(pairs[i+1][1]//3 if i+1<len(pairs) else len(obj.data.polygons)))
           for i,(k,v) in enumerate(pairs)}
    for data in settings['doors']:
        a,b=group[data['name']]
        pts=set(v for p in list(obj.data.polygons)[a:b] for v in p.vertices)
        from mathutils import Matrix
        x,z,w=data['pivot']
        W=obj.matrix_world;P=Vector((x,-w,z));R=Matrix.Rotation(math.radians(data['degreesOpenY']),3,'Z')
        for i in pts:obj.data.vertices[i].co=W.inverted()@(P+R@(W@obj.data.vertices[i].co-P))
    bm=bmesh.new();bm.from_mesh(obj.data)
    bm.faces.ensure_lookup_table()
    selected=list(bm.faces)[group['Full-length veranda posts, bearing beam and raised ties'][0]:]
    bmesh.ops.delete(bm,geom=selected,context='FACES')
    bm.to_mesh(obj.data);bm.free()
    shot(s,(8,-12,17),(0,0,1.65),13.9,840,710,base/'render'/'shell.png',36)

if 'entry' in jobs:
    s=scene_for('LOD0')
    shot(s,(1.35,-8.7,2.40),(0.,-3.44,1.47),4.50,720,520,base/'render'/'entry-detail.png',30)
if 'rain' in jobs:
    s=scene_for('LOD0')
    shot(s,(7.9,-8.0,6.6),(4.22,-4.06,3.301),2.80,680,490,base/'render'/'gutter-detail.png',30)

if 'doors' in jobs:
    s=scene_for('interactive')
    h=bpy.data.objects['West room 1 leaf hinge']
    action=h.animation_data.action or next(t.strips[0].action for t in h.animation_data.nla_tracks if len(t.strips))
    first,last=action.frame_range
    assert last>first
    for a in ((0,-1.07,2.25),(0.,1.25,2.28)):
        bpy.ops.object.light_add(type='POINT',location=a)
        bpy.context.object.data.energy=47
        bpy.context.object.data.shadow_soft_size=.25
    show=os.getenv("DELTA_DOOR_POSES","closed,45deg,90deg,reclosed,detail").split(",")
    for fraction,tag in ((0.,'closed'),(.25,'45deg'),(.5,'90deg'),(1.,'reclosed')):
        if tag not in show:continue
        when=first+(last-first)*fraction;i=math.floor(when)
        s.frame_set(i,subframe=when-i)
        angle=h.matrix_local.to_quaternion().angle
        assert abs(angle-math.tau*min(fraction,1-fraction)*.5)<.0001,(tag,when,angle)
        shot(s,(.48,-1.675,1.50),(-1.10,-.875,1.50),1.78,760,704,base/'render'/('room-door-'+tag+'.png'),20)
    if "detail" in show:
        s.frame_set(int(first))
        bpy.ops.object.light_add(type="POINT",location=(-1.72,-1.02,2.34))
        bpy.context.object.data.energy=31
        bpy.context.object.data.shadow_soft_size=.18
        shot(s,(-1.78,-.97,2.17),(-1.029,-1.302,2.155),.47,680,650,base/'render'/'room-hardware-detail.png',24)
