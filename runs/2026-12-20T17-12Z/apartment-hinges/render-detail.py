import bpy, sys,pathlib
from mathutils import Vector
p=pathlib.Path(__file__).parent; label=sys.argv[sys.argv.index('--')+1]; s=bpy.context.scene
for o in bpy.data.objects:
 if o.type=='LIGHT':o.hide_render=True
# Matched close view along the x side of the physical lower hinge, no hidden geometry.
target=Vector((1.468,-2.595,.449))
c=bpy.data.cameras.new('Hinge detail matched');cam=bpy.data.objects.new(c.name,c);s.collection.objects.link(cam)
cam.location=(1.09,-2.49,.52);cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler();c.type='ORTHO';c.ortho_scale=.245;c.clip_start=.005;c.clip_end=12;s.camera=cam
for i,(pos,power,size) in enumerate([((1.10,-2.40,.72),10,.28),((1.14,-2.75,.39),4,.2)]):
 l=bpy.data.lights.new('Matched area '+str(i),'AREA');o=bpy.data.objects.new(l.name,l);s.collection.objects.link(o);o.location=pos;o.rotation_euler=(target-o.location).to_track_quat('-Z','Y').to_euler();l.energy=power;l.shape='DISK';l.size=size
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=16;s.cycles.use_denoising=False;s.cycles.seed=31;s.cycles.use_animated_seed=False
s.render.resolution_x=400;s.render.resolution_y=300;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.filepath=str(p/(label+'.png'));s.render.film_transparent=False;s.render.threads_mode='FIXED';s.render.threads=2
bpy.ops.render.render(write_still=True);print('RENDER PASS',label)
