import bpy,pathlib,sys
p=pathlib.Path(__file__).parent
s=bpy.context.scene
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=32;s.cycles.use_denoising=False;s.cycles.seed=9027
s.render.film_transparent=True;s.render.threads_mode='FIXED';s.render.threads=2
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
assert (s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage)==(724,724,100)
for view in ('Right','Front','Top'):
 s.camera=bpy.data.objects['Barguna | '+view]
 s.render.filepath=str(p/(view.lower()+'-cpu-batten.png'))
 print('LOCKED CAMERA',view,tuple(s.camera.location),tuple(s.camera.rotation_euler),s.camera.data.ortho_scale,flush=True)
 bpy.ops.render.render(write_still=True)
