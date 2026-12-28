import bpy,pathlib
p=pathlib.Path(__file__).parent;s=bpy.context.scene
assert s.camera and s.camera.name=='Court overview',s.camera
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=48;s.cycles.use_denoising=False;s.cycles.seed=73;s.render.threads_mode='FIXED';s.render.threads=4;s.render.resolution_x=720;s.render.resolution_y=540;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.filepath=str(p/'candidate-full.png');bpy.ops.render.render(write_still=True)
