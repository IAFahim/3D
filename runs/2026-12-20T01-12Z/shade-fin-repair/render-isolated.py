import bpy,pathlib,sys
from mathutils import Vector
p=pathlib.Path(__file__).parent;variant=sys.argv[sys.argv.index('--')+1]
s=bpy.context.scene
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=32;s.cycles.use_denoising=False;s.cycles.seed=73;s.render.threads_mode='FIXED';s.render.threads=4
s.render.resolution_x=480;s.render.resolution_y=360;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.film_transparent=False
if s.world is None:s.world=bpy.data.worlds.new("Diagnostic neutral world")
s.world.color=(.30,.30,.30)
def aim(o,point):o.rotation_euler=(Vector(point)-o.location).to_track_quat('-Z','Y').to_euler()
c=bpy.data.cameras.new('Diagnostic comparison camera');cam=bpy.data.objects.new('Diagnostic comparison camera',c);s.collection.objects.link(cam);c.type='ORTHO';c.clip_start=.01;s.camera=cam
l=bpy.data.lights.new('Diagnostic area key','AREA');l.energy=450;l.shape='DISK';l.size=3.0;light=bpy.data.objects.new(l.name,l);s.collection.objects.link(light)
def render(view,look,loc,scale,lightloc,energy,size):
 cam.location=loc;aim(cam,look);c.ortho_scale=scale;light.location=lightloc;aim(light,look);l.energy=energy;l.size=size
 s.render.filepath=str(p/(variant+'-'+view+'.png'))
 bpy.ops.render.render(write_still=True)

# Isolate actual 3 fins and landing owner288 without touching saved source. Lobby283 is deliberately
# excluded because it has the same top plane and causes unrelated black overlap in full-scene crop.
keep={'288','289','290','291'}
for o in bpy.data.objects:
 if o.type=='MESH':o.hide_render=o.name[:3] not in keep
render('fin-isolated',(15.065,-6.285,.42),(20.0,-7.1,1.45),1.8,(18.5,-5.1,3.8),450,3)
