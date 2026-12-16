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
    assert len(mesh)==1 and all(min(o.dimensions)>0 for o in mesh)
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
        shot(s,rig['eye'],rig['target'],rig['span'],*rig['size'],base/'render'/(name+'.png'),3 if 'quick' in jobs else 80)
if 'orbit' in jobs:
    rig=settings['orbit']
    ring(s,rig,rig['frames'],scratch/'.frames',22,start=int(os.getenv('DELTA_ORBIT_START','0')),end=int(os.getenv('DELTA_ORBIT_END',rig['frames'])))
if 'billboard' in jobs:
    rig=settings['impostor']
    ring(s,rig,rig['frames'],base/'billboard',32)
    ring(s,dict(rig,elevation=rig['highElevation']),rig['frames'],base/'billboard'/'high',32)
    target=Vector(rig['target'])
    shot(s,target+Vector((0,0,20)),target,rig['span'],*rig['size'],base/'billboard'/'top.png',16)
if 'lod' in jobs:
    rig=settings['impostor']
    for lod in ['LOD0','LOD1','LOD2']:
        s=scene_for(lod)
        ring(s,dict(rig,size=[512,512]),8,scratch/'.checks'/lod,14)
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
    # Use the GLB's actual index groups, exposing only the enclosed room and plinth.
    # This is an inspection view, not one of the matched external elevations.
    data=(base/'model'/'LOD0.glb').read_bytes()
    end=20+struct.unpack_from('<I',data,12)[0]
    groups=dict(json.loads(data[20:end])['meshes'][0]['extras']['startIndexByComponent'])
    cut=groups['Four-post veranda and roof framing']//3
    s=scene_for('LOD0')
    obj=next(x for x in s.objects if x.type=='MESH')
    assert 0<cut<len(obj.data.polygons)
    # Open real leaf groups around their pivots on the otherwise unaltered shell.
    leaf_names=['Door leaf L','Door leaf R']
    for n, sign in zip(leaf_names,[-1,1]):
        group_names=list(groups)
        a=groups[n]//3;b=groups[group_names[group_names.index(n)+1]]//3
        ids=set(v for p in list(obj.data.polygons)[a:b] for v in p.vertices)
        from mathutils import Matrix
        opToWorld=obj.matrix_world
        pivot=Vector((sign*settings['doors']['axisX'],settings['doors']['axisAuthorY'],.51))
        worldRotation=Matrix.Rotation(-sign*math.pi/2,3,'Z')
        for i in ids:
            pt=opToWorld@obj.data.vertices[i].co
            obj.data.vertices[i].co=opToWorld.inverted()@(pivot+worldRotation@(pt-pivot))

    bm=bmesh.new()
    bm.from_mesh(obj.data)
    bm.faces.ensure_lookup_table()
    bmesh.ops.delete(bm,geom=list(bm.faces)[cut:],context='FACES')
    bm.to_mesh(obj.data);bm.free()
    shot(s,(7,-12,17),(0,-.82,1.85),12.4,720,620,base/'render'/'shell.png',48)

if 'pulls' in jobs:
    # An interior inspection fill shows the recess depth without affecting the matched views.
    s=scene_for('LOD0')
    bpy.ops.object.light_add(type='AREA',location=(.12,-.38,2.43))
    area=bpy.context.object;area.data.energy=105;area.data.shape='DISK';area.data.size=1.1
    area.rotation_euler=(Vector((0,-2.69,1.50))-area.location).to_track_quat('-Z','Y').to_euler()
    shot(s,(.19,-.14,1.62),(0,-2.69,1.47),1.83,640,480,base/'render'/'pulls.png',56)

if 'hinges' in jobs:
    for sign,name in [(-1,'left'),(1,'right')]:
        s=scene_for('LOD0')
        hinge=settings['doors']
        target=(sign*hinge['axisX'],hinge['axisAuthorY']+.004,hinge['hardwareZ'][1]+.045)
        bpy.ops.object.light_add(type='AREA',location=(sign*.17,-1.84,1.93))
        area=bpy.context.object;area.data.energy=45;area.data.shape='DISK';area.data.size=.75
        area.rotation_euler=(Vector(target)-area.location).to_track_quat('-Z','Y').to_euler()
        shot(s,(sign*.105,-1.41,1.83),target,.38,540,480,base/'render'/('hinge-'+name+'.png'),52)
