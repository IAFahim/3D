import bpy,pathlib,sys
from mathutils import Vector
p=pathlib.Path(__file__).parent;arm,part=sys.argv[sys.argv.index('--')+1:];s=bpy.context.scene
keep={'Working rainwater visual downpipe.001','Open undercroft rectangular pier.002','Room 1 north cross-vent bay masonry','North gutter visual connector'}|{f'North downpipe visual wall tie {i}' for i in range(1,4)}
for o in bpy.data.objects:
 if o.type=='MESH':o.hide_render=o.name not in keep

def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
y=1.2 if part=='lower' else 3.7;t=(.19,7.92,y);c=bpy.data.cameras.new('Visual wall tie comparison');o=bpy.data.objects.new('Visual wall tie comparison',c);s.collection.objects.link(o);o.location=(-1.45,8.35,y+.16);aim(o,t);c.type='ORTHO';c.ortho_scale=.65 if part=='lower' else .42;s.camera=o
l=bpy.data.lights.new('Tie comparison fill','AREA');l.energy=90;l.shape='DISK';l.size=1.5
x=bpy.data.objects.new(l.name,l);s.collection.objects.link(x);x.location=(-.8,8.7,y+.6);aim(x,t)
s.world.color=(.25,.25,.25);s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=48;s.cycles.use_denoising=False;s.cycles.seed=73;s.render.threads_mode='FIXED';s.render.threads=4;s.render.resolution_x=480;s.render.resolution_y=360;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.filepath=str(p/(arm+'-'+part+'.png'));bpy.ops.render.render(write_still=True)
