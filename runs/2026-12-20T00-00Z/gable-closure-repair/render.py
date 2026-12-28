import bpy,pathlib,sys
from mathutils import Vector
p=pathlib.Path(__file__).parent;variant=sys.argv[sys.argv.index('--')+1];s=bpy.context.scene
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=32;s.cycles.use_denoising=False;s.cycles.seed=73;s.render.threads_mode='FIXED';s.render.threads=4
s.render.resolution_x=960;s.render.resolution_y=320;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.film_transparent=False
s.world=bpy.data.worlds.new("Diagnostic neutral world");s.world.color=(.30,.30,.30)
for o in bpy.data.objects:
 if o.type=='LIGHT':o.hide_render=True
def aim(o,point):o.rotation_euler=(Vector(point)-o.location).to_track_quat('-Z','Y').to_euler()
c=bpy.data.cameras.new('Diagnostic comparison camera');cam=bpy.data.objects.new('Diagnostic comparison camera',c);s.collection.objects.link(cam);c.type='ORTHO';c.clip_start=.01;s.camera=cam
l=bpy.data.lights.new('Diagnostic area key','AREA');l.energy=2000;l.shape='DISK';l.size=7.;light=bpy.data.objects.new(l.name,l);s.collection.objects.link(light)
def render(view,look,loc,scale,lightloc,energy,size):
 cam.location=loc;aim(cam,look);c.ortho_scale=scale;light.location=lightloc;aim(light,look);l.energy=energy;l.size=size
 s.render.filepath=str(p/(variant+'-'+view+'.png'));bpy.ops.render.render(write_still=True)
# Wide actual scene, exact end-on orthographic camera shows both slope closures and central vents.
render('west-gable',(0,3.6,4.42),(-11,3.6,4.42),8.2,(-6,1.5,7.0),2000,7)
render('east-gable',(10.8,3.6,4.42),(21.8,3.6,4.42),8.2,(16.8,1.5,7.0),2000,7)
s.render.resolution_x=640;s.render.resolution_y=480
render('overview',(6.8,3.4,2.5),(20,-12,11),22.,(17,-5,14),4500,12)
