import bpy,pathlib,sys
from mathutils import Vector
P=pathlib.Path(__file__).parent;args=sys.argv[sys.argv.index('--')+1:];variant,view=args
s=bpy.context.scene
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=16;s.cycles.use_denoising=False;s.cycles.seed=73;s.render.threads_mode='FIXED';s.render.threads=2
s.render.resolution_x=480;s.render.resolution_y=360;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.film_transparent=False
if s.world is None:s.world=bpy.data.worlds.new('Diagnostic neutral')
s.world.color=(.34,.34,.34)
def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
c=bpy.data.cameras.new('Terrace comparison camera');cam=bpy.data.objects.new(c.name,c);s.collection.objects.link(cam);c.type='ORTHO';c.clip_start=.01;s.camera=cam
l=bpy.data.lights.new('Terrace comparison area','AREA');l.shape='DISK';light=bpy.data.objects.new(l.name,l);s.collection.objects.link(light)
if view=='detail':
 target=(-9.,-9.395,.18);cam.location=(-9.,-10.4,1.2);c.ortho_scale=1.10;light.location=(-8.5,-10.4,2.4);l.energy=250;l.size=2.
elif view=='full':
 target=(0.,0.,2.);cam.location=(28.,-42.,23.);c.ortho_scale=51.;light.location=(12.,-22.,20.);l.energy=2800;l.size=16.
else:raise ValueError(view)
aim(cam,target);aim(light,target)
s.render.filepath=str(P/(variant+'-'+view+'.png'))
print('LOCKED',variant,view,tuple(cam.location),target,c.ortho_scale,tuple(light.location),l.energy,l.size,flush=True)
bpy.ops.render.render(write_still=True)
