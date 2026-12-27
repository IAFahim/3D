import bpy,sys,pathlib
from mathutils import Vector
p=pathlib.Path(__file__).parent;label=sys.argv[sys.argv.index('--')+1];s=bpy.context.scene
for o in bpy.data.objects:
 if o.type=='LIGHT':o.hide_render=True
# Fixed comparison camera inside the ground-floor lounge, unchanged across renders.
c=bpy.data.cameras.new('comparison');cam=bpy.data.objects.new('comparison',c);s.collection.objects.link(cam);cam.location=(-2.85,-2.75,1.25);cam.rotation_euler=(Vector((-4.125,-1.21,.53))-cam.location).to_track_quat('-Z','Y').to_euler();c.lens=44;c.clip_start=.03;s.camera=cam
for i,(pos,power,size) in enumerate([((-2.6,-1.8,2.4),90,2),((-4.0,-2.4,1.6),45,1.5)]):
 l=bpy.data.lights.new('comparison area '+str(i),'AREA');o=bpy.data.objects.new(l.name,l);s.collection.objects.link(o);o.location=pos;o.rotation_euler=(Vector((-4.125,-1.21,.53))-o.location).to_track_quat('-Z','Y').to_euler();l.energy=power;l.shape='DISK';l.size=size
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=16;s.cycles.use_denoising=False;s.render.resolution_x=480;s.render.resolution_y=340;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.filepath=str(p/(label+'.png'));s.render.film_transparent=False;s.render.threads_mode='FIXED';s.render.threads=2
bpy.ops.render.render(write_still=True);print('RENDER PASS',label)
