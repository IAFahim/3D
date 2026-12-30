import bpy,pathlib,sys
from mathutils import Vector
p=pathlib.Path(__file__).parent;arm,view=sys.argv[sys.argv.index('--')+1:];assert arm in ('original','candidate') and view in ('lower','upper');s=bpy.context.scene
def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
t=(14.872,-2.105,1.20 if view=='lower' else 4.50);c=bpy.data.cameras.new('South pipe attachment comparison');o=bpy.data.objects.new('South pipe attachment comparison',c);s.collection.objects.link(o);o.location=(16.5,-2.90,t[2]+.12);aim(o,t);c.type='ORTHO';c.ortho_scale=.58 if view=='lower' else 1.13;c.clip_start=.01;s.camera=o
l=bpy.data.lights.new('South pipe comparison fill','AREA');l.energy=90;l.shape='DISK';l.size=1.5
x=bpy.data.objects.new(l.name,l);s.collection.objects.link(x);x.location=(15.8,-3.2,t[2]+.8);aim(x,t)
s.world.color=(.25,.25,.25);s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=32;s.cycles.use_denoising=False;s.cycles.seed=73;s.render.threads_mode='FIXED';s.render.threads=2;s.render.resolution_x=480;s.render.resolution_y=360;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.filepath=str(p/(arm+'-'+view+'.png'));bpy.ops.render.render(write_still=True)
