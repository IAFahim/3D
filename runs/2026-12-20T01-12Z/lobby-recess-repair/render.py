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
 s.render.filepath=str(p/(variant+'-'+view+'.png'));bpy.ops.render.render(write_still=True)
# Same local east-facing camera as prior fin checkpoint. All model meshes visible.
render('floor-detail',(15.065,-6.285,.42),(20.0,-7.1,1.45),1.8,(18.5,-5.1,3.8),450,3)
s.render.resolution_x=640;s.render.resolution_y=640
render('overview',(7.6,-7.7,9.6),(33.0,-29.0,22.0),32.,(23,-15,29),3500,12)
# Isolate actual two overlapping owners only, no geometry alteration in saved source.
# Elevated camera reveals intended landing and neighboring lobby surface and rear face.
for o in bpy.data.objects:
 if o.type=='MESH':o.hide_render=o.name[:3] not in {'283','288'}
s.render.resolution_x=512;s.render.resolution_y=384
render('floor-isolated',(13.255,-5.80,.08),(18.8,-11.3,6.4),5.25,(17,-5.2,5.7),850,5)
