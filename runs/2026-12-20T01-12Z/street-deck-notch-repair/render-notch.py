import bpy,pathlib,sys
from mathutils import Vector
p=pathlib.Path(__file__).parent;variant=sys.argv[sys.argv.index('--')+1];s=bpy.context.scene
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
 print('LOCKED',view,'look',look,'camera',loc,'scale',scale,'light',lightloc,energy,size,'resolution',s.render.resolution_x,s.render.resolution_y,flush=True)
 bpy.ops.render.render(write_still=True)
# Floor-level all-mesh crossing at actual verified opening z=6.6 (Blender y=-6.6).
render('notch-full',(11.40,-6.60,.20),(9.8,-8.5,1.65),2.10,(10.0,-7.0,2.75),250,2)
# Same local view with only original deck and lobby, followed by broader isolated view.
for o in bpy.data.objects:
 if o.type=='MESH':o.hide_render=o.name[:3] not in {'000','283'}
render('notch-isolated',(11.40,-6.60,.20),(9.8,-8.5,1.65),2.10,(10.0,-7.0,2.75),250,2)
s.render.resolution_x=640;s.render.resolution_y=480
render('notch-wide',(11.30,-3.6,.08),(15.5,-10.0,10.0),9.4,(14,-4.0,8),1200,6)
# No save: diagnostic camera/light/render visibility are in memory only.
