import bpy,pathlib,sys
from mathutils import Vector
p=pathlib.Path(__file__).parent;variant=sys.argv[sys.argv.index('--')+1]
s=bpy.context.scene
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=48;s.cycles.use_denoising=False;s.cycles.seed=73;s.render.threads_mode='FIXED';s.render.threads=2
s.render.resolution_x=640;s.render.resolution_y=480;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.film_transparent=False
if s.world is None:s.world=bpy.data.worlds.new("Diagnostic neutral world")
s.world.color=(.30,.30,.30)
def aim(o,point):o.rotation_euler=(Vector(point)-o.location).to_track_quat('-Z','Y').to_euler()
c=bpy.data.cameras.new('Diagnostic comparison camera');cam=bpy.data.objects.new('Diagnostic comparison camera',c);s.collection.objects.link(cam);c.type='ORTHO';c.clip_start=.01;s.camera=cam
l=bpy.data.lights.new('Diagnostic area key','AREA');l.energy=450;l.shape='DISK';l.size=3.0;light=bpy.data.objects.new(l.name,l);s.collection.objects.link(light)
def render(view,look,loc,scale,lightloc,energy,size):
 cam.location=loc;aim(cam,look);c.ortho_scale=scale;light.location=lightloc;aim(light,look);l.energy=energy;l.size=size
 s.render.filepath=str(p/(variant+'-'+view+'.png'))
 bpy.ops.render.render(write_still=True)
# Exterior east detail, all actual scene meshes retained. Crop lower attachment region.
render('fin-detail',(15.065,-10.285,1.95),(20.0,-11.1,2.98),1.8,(18.5,-9.1,5.33),450,3)
render('fin-upper',(15.065,-10.285,4.16),(20.0,-11.1,5.19),1.8,(18.5,-9.1,7.54),450,3)
# Separate full overview using exact same pose, settings and entire scene for both arms.
s.render.resolution_x=640;s.render.resolution_y=640;s.cycles.samples=32
render('overview',(7.6,-7.7,9.6),(33.0,-29.0,22.0),32.,(23,-15,29),3500,12)
