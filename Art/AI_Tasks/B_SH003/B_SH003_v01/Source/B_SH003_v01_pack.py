import bpy as b
b.context.preferences.filepaths.save_version=0
images=[i for i in b.data.images if i.source=='FILE' and i.users]
assert len(images)==11
for i in images:
 assert i.filepath.startswith('//Textures/'),i.filepath
 if not i.packed_file:i.pack()
assert all(i.packed_file for i in images)
print('PACKED',len(images))
b.ops.wm.save_as_mainfile(filepath=b.data.filepath)
