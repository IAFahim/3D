import bpy,sys,pathlib
from mathutils import Vector
P=pathlib.Path(__file__).parent;mode=sys.argv[sys.argv.index('--')+1];s=bpy.context.scene
def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
camera=bpy.data.cameras.new('Lower flight east attachment comparative camera');cam=bpy.data.objects.new(camera.name,camera);s.collection.objects.link(cam);cam.location=(5.45,12.73,2.15);aim(cam,(5.77,12.95,1.32727277));camera.type='ORTHO';camera.ortho_scale=.54;camera.clip_start=.001;s.camera=cam
light=bpy.data.lights.new('Lower flight comparison area','AREA');light.energy=45;light.shape='DISK';light.size=.65;l=bpy.data.objects.new(light.name,light);s.collection.objects.link(l);l.location=(5.32,12.7,2.40);aim(l,(5.77,12.95,1.32727277))
if s.world is None:s.world=bpy.data.worlds.new('Lower flight comparison neutral')
s.world.color=(.35,.35,.35);s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=16;s.cycles.use_denoising=False;s.cycles.seed=73;s.render.threads_mode='FIXED';s.render.threads=2;s.render.resolution_x=480;s.render.resolution_y=360;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG'
s.render.filepath=str(P/(mode+'-detail.png'));bpy.ops.render.render(write_still=True)
