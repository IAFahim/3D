import bpy,json,pathlib,hashlib
p=pathlib.Path(__file__).parent
new=[o for o in bpy.data.objects if o.name.startswith('Dining bench trestle L')];assert len(new)==6
for o in new:
 pts=[o.matrix_world@v.co for v in o.data.vertices];print(o.name,[[min(z[i] for z in pts),max(z[i] for z in pts)] for i in range(3)],len(o.data.vertices),len(o.data.polygons),[m.name for m in o.data.materials]);assert o.type=='MESH' and o.data.materials[0].name=='timber'
assert len(bpy.data.collections['2 · Optional apartments · details and rooms'].objects)==81
bpy.ops.object.select_all(action='DESELECT')
for o in new:o.select_set(True)
bpy.context.view_layer.objects.active=new[0]
bpy.ops.export_scene.gltf(filepath=str(p/'source-supports-export.glb'),export_format='GLB',use_selection=True,export_yup=True)
print('REOPEN PASS',len(new))
