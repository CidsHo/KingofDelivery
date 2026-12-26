import bpy as b,csv,os
v='B_SH003_v01'
rows=list(csv.reader(open(v+'_Catalog.csv',encoding='utf-8-sig')))[1:]
with open(v+'_QA.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['模块','回读尺寸最大误差cm','UV0','原点偏差cm','回读三角面','结果'])
 for row in rows:
  b.ops.wm.read_factory_settings(use_empty=True)
  b.ops.import_scene.fbx(filepath=os.path.abspath(row[1]),use_image_search=False)
  o,=[o for o in b.context.scene.objects if o.type=='MESH']
  err=max(abs(a*100-float(c)) for a,c in zip(o.dimensions,row[2:5]));uv=len(o.data.uv_layers);pivot=o.location.length*100;tri=len(o.data.loop_triangles)
  ok=err<.01 and uv and pivot<.001 and tri==int(row[7])
  w.writerow([row[0],round(err,6),uv,pivot,tri,'PASS' if ok else 'CHECK'])
