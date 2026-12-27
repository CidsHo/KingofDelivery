"""Derive mid-distance batched book stock from the catalog. Run on the master .blend.
GLB nodes share one of 16 meshes and one double-sided vertex colour material.
Re-run after changing the source or positions, never edit this exchange file by hand.
"""
from pathlib import Path
import json,csv,bpy,struct
from mathutils import Vector,Euler,Quaternion
from math import pi
R=Path(__file__).resolve().parent
D=R/'Delivery'
source=bpy.context.scene.objects
instances=list(csv.DictReader((R/'Data/Instances.csv').open()))
blob=bytearray()
doc={'asset':{'version':'2.0','generator':'KOD Park 16'},'accessors':[],'bufferViews':[],'meshes':[],'materials':[{'name':'KOD_Binding_RGB','pbrMetallicRoughness':{'metallicFactor':0,'roughnessFactor':.61},'doubleSided':True}],'nodes':[]}
def streams(vals,idx=False,pos=False):
 size=1 if idx else 3
 before=len(blob)
 for v in vals:blob.extend(struct.pack('<H',v) if idx else struct.pack('<3f',*v))
 doc['bufferViews'].append(dict(buffer=0,byteOffset=before,byteLength=len(blob)-before,target=34963 if idx else 34962))
 blob.extend(bytes((-len(blob))%4))
 row={'bufferView':len(doc['bufferViews'])-1,'componentType':5123 if idx else 5126,'count':len(vals),'type':'SCALAR' if idx else 'VEC3'}
 if pos:row.update(min=list(map(min,zip(*vals))),max=list(map(max,zip(*vals))))
 doc['accessors'].append(row)
 return len(doc['accessors'])-1
def quad(a,c,d,e,col):
 i=len(verts);p=list(map(Vector,[a,c,d,e]));n=(p[1]-p[0]).cross(p[2]-p[0]).normalized()
 verts.extend([(x,z,-y) for x,y,z in p]);normal.extend([(n.x,n.z,-n.y)]*4);rgb.extend([col]*4)
 indices.extend([i,i+1,i+2,i+2,i+3,i])
def slab(x0,x1,y0,y1,z0,z1,col):
 a=(x0,y0,z0);c=(x1,y0,z0);d=(x1,y1,z0);e=(x0,y1,z0)
 f=(x0,y0,z1);g=(x1,y0,z1);h=(x1,y1,z1);k=(x0,y1,z1)
 for pts in [(a,e,d,c),(f,g,h,k),(a,c,g,f),(c,d,h,g),(d,e,k,h),(e,a,f,k)]:quad(*pts,col)
lookup={};counts=[]
for i in range(16):
 key='Book%02d'%i;obj=source[key];mesh=obj.data
 def swatch(name):return tuple(bpy.data.materials['KM_'+name].diffuse_color[:3])
 cloth=swatch('Cloth%02d'%i);foil=swatch(['Brass','Soot','Wine','Ivory','Brass','Ivory'][i%6])
 paper=swatch('Tooth' if i%4==0 else 'Ivory')
 xx,yy,zz=[list(k) for k in zip(*(v.co for v in mesh.vertices))]
 a=min(xx);b=max(xx);y=min(yy);end=max(yy);h=max(zz);r=.0017 if b-a>.025 else .0008
 verts=[];rgb=[];normal=[];indices=[]
 slab(a+r,b-r,y+.006,end-.003,.002,h-.002,paper)
 slab(a,a+r,y+.002,end,0,h,cloth);slab(b-r,b,y+.002,end,0,h,cloth)
 slab(a,b,y+.00028,y+.006,0,h,cloth)
 for lo,hi in ([(.045,.057),(.72,.733),(.89,.91)] if i%3==0 else [(.795,.874),(.066,.148)] if i%3==1 else [(.75,.778),(.812,.829)]):
  quad((a,y,lo*h),(b,y,lo*h),(b,y,hi*h),(a,y,hi*h),foil)
 prim={'attributes':{'POSITION':streams(verts,pos=True),'NORMAL':streams(normal),'COLOR_0':streams(rgb)},'indices':streams(indices,True),'material':0}
 doc['meshes'].append({'name':key+'_Mid','primitives':[prim]})
 lookup[key]=i
 near=sum(len(p.vertices)-2 for p in mesh.polygons);repeat=sum(k['id']==key for k in instances)
 counts.append([key,repeat,near,len(indices)//3,near*repeat,len(indices)//3*repeat,len(mesh.materials),1])
def save(target,nodes):
 doc['nodes']=nodes;doc['scene']=0;doc['scenes']=[{'nodes':list(range(len(nodes)))}];doc['buffers']=[{'byteLength':len(blob)}]
 body=json.dumps(doc,separators=(',',':')).encode()
 body+=b' '*((-len(body))%4)
 out=struct.pack('<4sIII4s',b'glTF',2,28+len(body)+len(blob),len(body),b'JSON')+body+struct.pack('<I4s',len(blob),b'BIN\0')+blob
 target.write_bytes(out)
save(D/'Bindings.glb',[{'mesh':i,'name':key+'_Mid','translation':[i*.091,0,0]} for key,i in lookup.items()])
nodes=[];C=Quaternion((1,0,0),-pi/2)
for r in instances:
 if r['id'] not in lookup:continue
 x,y,z,a,b,c,u,v,w=[float(r[t]) for t in 'x y z rx ry rz sx sy sz'.split()]
 q=(C@Euler((a,b,c)).to_quaternion()@C.inverted()).normalized()
 nodes.append({'mesh':lookup[r['id']],'name':r['instance'],'translation':[x,z,-y],'rotation':[q.x,q.y,q.z,q.w],'scale':[u,w,v]})
save(D/'Stock.glb',nodes)
with (R/'Checks/Mid.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('id placed near mid near_expanded mid_expanded near_slots mid_slots'.split());w.writerows(counts)
print('STOCK',len(nodes),len(blob),[sum(row[i] for row in counts) for i in range(1,6)])
