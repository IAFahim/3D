import bpy,pathlib,sys
from mathutils import Vector
p=pathlib.Path(__file__).parent;v=sys.argv[sys.argv.index('--')+1];s=bpy.context.scene
keep={'Lounge parquet finish.001','Deep lounge seat.001','Lounge back.001','Lounge arm low.001','Lounge arm high.001'}|{f'Upper lounge sofa foot L1 {i}' for i in range(1,5)}
for o in bpy.data.objects:
 if o.type=='MESH':o.hide_render=o.name not in keep

def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
t=(-4.15,-3.55,3.66);c=bpy.data.cameras.new('Sofa support comparison');o=bpy.data.objects.new('Sofa support comparison',c);s.collection.objects.link(o);o.location=(-1.9,-1.6,4.08);aim(o,t);c.type='ORTHO';c.ortho_scale=3.0;s.camera=o
l=bpy.data.lights.new('Sofa comparison fill','AREA');l.energy=330;l.shape='DISK';l.size=2.2
x=bpy.data.objects.new(l.name,l);s.collection.objects.link(x);x.location=(-2.4,-2.7,4.7);aim(x,t)
s.world.color=(.24,.24,.24);s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=48;s.cycles.use_denoising=False;s.cycles.seed=73;s.render.threads_mode='FIXED';s.render.threads=4;s.render.resolution_x=480;s.render.resolution_y=360;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.filepath=str(p/(v+'-sofa.png'));bpy.ops.render.render(write_still=True)
