import bpy,sys
from mathutils import Vector
scene=bpy.context.scene
loc=Vector((16.52,-.59,.62));target=Vector((16.8,-.08,.45))
data=bpy.data.cameras.new("Temporary hinge detail camera");camera=bpy.data.objects.new("Temporary hinge detail camera",data);scene.collection.objects.link(camera);camera.location=loc;camera.rotation_euler=(target-loc).to_track_quat("-Z","Y").to_euler()
data.type="ORTHO";data.ortho_scale=.36;scene.camera=camera
ld=bpy.data.lights.new("Temporary matched detail light",'AREA');l=bpy.data.objects.new("Temporary matched detail light",ld);scene.collection.objects.link(l);l.location=(16.55,-.6,.75);l.rotation_euler=(target-l.location).to_track_quat("-Z","Y").to_euler();ld.energy=15;ld.shape="DISK";ld.size=.5
scene.render.engine="CYCLES";scene.cycles.device="CPU";scene.cycles.samples=96;scene.cycles.use_denoising=False
scene.render.resolution_x=480;scene.render.resolution_y=360;scene.render.resolution_percentage=100
scene.render.image_settings.file_format="JPEG";scene.render.image_settings.quality=93;scene.render.threads_mode="FIXED";scene.render.threads=2
scene.render.filepath=sys.argv[sys.argv.index("--")+1];bpy.ops.render.render(write_still=True)
