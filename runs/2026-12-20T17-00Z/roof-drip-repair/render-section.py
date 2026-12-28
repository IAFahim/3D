import bpy,sys,pathlib
from mathutils import Vector
p=pathlib.Path(__file__).parent;v=sys.argv[sys.argv.index('--')+1];s=bpy.context.scene
keep={'North two-room sleeping range · court corrugated pitch','North two-room sleeping range · drip-edge rail'}
for o in bpy.data.objects:
 if o.type=='MESH':o.hide_render=o.name not in keep
def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
t=(4.25,3.63,3.19)
camera=bpy.data.cameras.new('Rail comparison');cam=bpy.data.objects.new(camera.name,camera);s.collection.objects.link(cam);cam.location=(6.5,3.63,3.19);aim(cam,t);camera.type='ORTHO';camera.ortho_scale=.25;s.camera=cam
l=bpy.data.lights.new('Rail comparison key','AREA');l.energy=70;l.shape='DISK';l.size=1.0
x=bpy.data.objects.new(l.name,l);s.collection.objects.link(x);x.location=(4.4,2.9,3.8);aim(x,t)
s.world.color=(.26,.26,.26);s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=48;s.cycles.use_denoising=False;s.cycles.seed=73;s.render.threads_mode='FIXED';s.render.threads=2;s.render.resolution_x=480;s.render.resolution_y=360;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.filepath=str(p/(v+'-section.png'));bpy.ops.render.render(write_still=True)
