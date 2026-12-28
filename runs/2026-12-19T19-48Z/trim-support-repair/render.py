import bpy,sys,pathlib
from mathutils import Vector
P=pathlib.Path(__file__).parent;v=sys.argv[sys.argv.index('--')+1];s=bpy.context.scene
keep=["level 0 south matched ring slab","level 0 west matched ring slab","level 0 east matched ring slab","reading court safety edge 13.32/12.0","reading court safety edge 20.7/12","reading court safety edge 13.65/11.55"]
def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
camera=bpy.data.cameras.new('Trim comparative camera');cam=bpy.data.objects.new(camera.name,camera);s.collection.objects.link(cam);cam.location=(17.1,16.1,2.65);aim(cam,(17.1,11.65,.95));camera.type='ORTHO';camera.ortho_scale=7.65;s.camera=cam
light=bpy.data.lights.new('Trim comparison area','AREA');light.energy=650;light.shape='DISK';light.size=5.0;o=bpy.data.objects.new(light.name,light);s.collection.objects.link(o);o.location=(16.5,15.1,5.4);aim(o,(17.1,11.65,.95))
if s.world is None:s.world=bpy.data.worlds.new('Trim comparison neutral')
s.world.color=(.35,.35,.35);s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=32;s.cycles.use_denoising=False;s.cycles.seed=73;s.render.threads_mode='FIXED';s.render.threads=2;s.render.resolution_x=640;s.render.resolution_y=480;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG'
s.render.filepath=str(P/(v+'-full-detail.png'));bpy.ops.render.render(write_still=True)
for o in bpy.data.objects:
 if o.type=='MESH':o.hide_render=o.name not in keep and not o.name.startswith('Reading court ')
s.render.filepath=str(P/(v+'-isolated.png'));bpy.ops.render.render(write_still=True)
