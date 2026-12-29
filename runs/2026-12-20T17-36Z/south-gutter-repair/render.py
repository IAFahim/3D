import bpy,pathlib,sys
from mathutils import Vector
p=pathlib.Path(__file__).parent;arm,view=sys.argv[sys.argv.index('--')+1:];assert arm in ('original','candidate') and view in ('isolated','full');s=bpy.context.scene
keep={'Working rainwater visual downpipe','Drip gutter and insulated fascia','South gutter visual connector'}
if view=='isolated':
 for o in bpy.data.objects:
  if o.type=='MESH':o.hide_render=o.name not in keep
def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
t=(14.90,-2.28575,5.6085);c=bpy.data.cameras.new('South connector comparison');o=bpy.data.objects.new('South connector comparison',c);s.collection.objects.link(o);o.location=(16.3,-2.30,5.68);aim(o,t);c.type='ORTHO';c.ortho_scale=.43 if view=='isolated' else 1.05;c.clip_start=.01;s.camera=o
l=bpy.data.lights.new('South connector fill','AREA');l.energy=90;l.shape='DISK';l.size=1.5
x=bpy.data.objects.new(l.name,l);s.collection.objects.link(x);x.location=(15.7,-2.8,6.1);aim(x,t)
s.world.color=(.25,.25,.25);s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=48;s.cycles.use_denoising=False;s.cycles.seed=73;s.render.threads_mode='FIXED';s.render.threads=4;s.render.resolution_x=480;s.render.resolution_y=360;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.filepath=str(p/(arm+'-'+view+'.png'));bpy.ops.render.render(write_still=True)
