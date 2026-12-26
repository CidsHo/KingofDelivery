import bpy as b,math,csv,os,sys
from mathutils import Vector
folder=sys.argv[sys.argv.index('--')+1]
s=b.context.scene
out=[]
for name,x,y,z,angle in [('Bag',236.5,404,98,0),('Ticket',242.55,395.9565,110.3,0),('Tray',265,400,98,0),('Cup',259,400,98.55,-6.8755),('Cup',271,400,98.55,6.8755)]:
 b.ops.import_scene.fbx(filepath=os.path.abspath(folder+'/SM_KOD_CDL_'+name+'_v01.fbx'),use_image_search=False)
 o,=[o for o in b.context.selected_objects if o.type=='MESH']
 o.location=Vector((x,y,z))*.01;o.rotation_euler.z+=math.radians(angle);b.context.view_layer.update()
 pts=[o.matrix_world@v.co*100 for v in o.data.vertices]
 bounds=[(min(t),max(t)) for t in zip(*pts)]
 assert all(a>=lo-.001 and d<=hi+.001 for (a,d),lo,hi in zip(bounds,(220,379,98),(280,429,143)))
 if name in ['Tray','Bag']:assert abs(bounds[2][0]-98)<.001
 out.append([name,x,y,z,angle,*[round(e,4) for pair in bounds for e in pair]])
with open('B_SH003_v01_CheckC.csv','w') as f:
 w=csv.writer(f);w.writerow(['C_v01','X_cm','Y_cm','Z_cm','Z_deg','minX','maxX','minY','maxY','minZ','maxZ']);w.writerows(out)
