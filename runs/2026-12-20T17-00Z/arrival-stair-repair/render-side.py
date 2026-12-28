import bpy,pathlib,sys
from mathutils import Vector
p=pathlib.Path(__file__).parent;v=sys.argv[sys.argv.index('--')+1];s=bpy.context.scene
keep={f'Arrival stair · tread {i}' for i in range(1,5)}
for o in bpy.data.objects:
 if o.type=='MESH':o.hide_render=o.name not in keep

def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
t=(-4.2,-7.25,-.35);c=bpy.data.cameras.new('Arrival comparison');o=bpy.data.objects.new('Arrival comparison',c);s.collection.objects.link(o);o.location=(-6.7,-7.85,.63);aim(o,t);c.type='ORTHO';c.ortho_scale=1.85;s.camera=o
l=bpy.data.lights.new('Arrival comparison key','AREA');l.energy=260;l.shape='DISK';l.size=2.4
x=bpy.data.objects.new(l.name,l);s.collection.objects.link(x);x.location=(-5.6,-7,.95);aim(x,t)
s.world.color=(.22,.22,.22);s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=48;s.cycles.use_denoising=False;s.cycles.seed=73;s.render.threads_mode='FIXED';s.render.threads=4;s.render.resolution_x=480;s.render.resolution_y=360;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.filepath=str(p/(v+'-side.png'));bpy.ops.render.render(write_still=True)
