"""Dependency-free glTF 2.0 writer. One node, four opaque sections, no textures or script payload."""
from math import sqrt
from struct import pack
import json
names=('P13_Solid','P13_Glass','P13_Warm','P13_Cool')
def linear(hex_color):
    def component(i):
        c=int(hex_color[i:i+2],16)/255
        return c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4
    return tuple(max(1,round(component(i)*255)) for i in (0,2,4))
def yup(v):return (v[0],v[2],-v[1])
def normal(a,b,c):
    u,v,w=[k-j for j,k in zip(a,b)]
    x,y,z=[k-j for j,k in zip(a,c)]
    n=(v*z-w*y,w*x-u*z,u*y-v*x)
    d=sqrt(sum(v*v for v in n))
    assert d>1.e-9,(a,b,c)
    return tuple(v/d for v in n)
class Block:
    def __init__(self,name):
        self.name=name
        self.parts=[[] for n in names]
    def face(self,points,material):
        slot,color=material
        self.parts[slot].append((list(points),color))
    def box(self,x,y,z,w,d,h,material):
        assert min(w,d,h)>0
        verts=[(x+i*w/2,y+j*d/2,z+a*h) for a in (0,1) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]
        for q in ((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)):
            self.face([verts[i] for i in q],material)
    def save(self,filename,origin):
        data=bytearray()
        accessors=[];views=[];primitives=[]
        mats=[{'name':n,'pbrMetallicRoughness':{'metallicFactor':.22 if i else .025,'roughnessFactor':.32 if i else .56},'extras':{'night_rgb':[[0,0,0],[0,0,0],[1.,.555,.243],[.45,.748,1.]][i]}} for i,n in enumerate(names)]
        def chunk(arr,fmt,kind,dtype,element=False,pos=False):
            data.extend(b'\0'*(-len(data)%4))
            start=len(data)
            for item in arr:data.extend(pack('<'+fmt,*item))
            views.append({'buffer':0,'byteOffset':start,'byteLength':len(data)-start,'target':34963 if element else 34962})
            ac={'bufferView':len(views)-1,'componentType':dtype,'count':len(arr),'type':kind}
            if pos:ac.update(min=list(map(min,zip(*arr))),max=list(map(max,zip(*arr))))
            if dtype==5121:ac['normalized']=True
            accessors.append(ac)
            return len(accessors)-1
        counts=[]
        for slot,polys in enumerate(self.parts):
            coord=[];norm=[];rgba=[];indices=[]
            for pts,hex_color in polys:
                first=len(coord)
                n=normal(*pts[:3])
                coord.extend(yup(q) for q in pts)
                norm.extend([yup(n)]*len(pts))
                rgba.extend([(*linear(hex_color),255)]*len(pts))
                for j in range(1,len(pts)-1):
                    indices.extend([(first,),(first+j,),(first+j+1,)])
            counts.append(len(indices)//3)
            assert len(coord)<65536 and indices,(self.name,slot,len(coord))
            attrs={'POSITION':chunk(coord,'fff','VEC3',5126,pos=True),'NORMAL':chunk(norm,'fff','VEC3',5126),'COLOR_0':chunk(rgba,'BBBB','VEC4',5121)}
            primitives.append({'attributes':attrs,'indices':chunk(indices,'H','SCALAR',5123,True),'mode':4,'material':slot})
        ident='P13_'+self.name
        doc={'asset':{'version':'2.0','generator':'KingofDelivery / P13 analytic blocks'},'scene':0,'scenes':[{'nodes':[0]}],
          'nodes':[{'name':ident,'mesh':0,'extras':{'lot':self.name,'park_origin_m':origin}}],
          'meshes':[{'name':ident,'primitives':primitives}],'materials':mats,'accessors':accessors,'bufferViews':views,'buffers':[{'byteLength':len(data)}]}
        txt=json.dumps(doc,separators=(',',':')).encode()
        txt+=b' '*(-len(txt)%4)
        data.extend(b'\0'*(-len(data)%4))
        filename.write_bytes(pack('<4sII',b'glTF',2,28+len(txt)+len(data))+pack('<I4s',len(txt),b'JSON')+txt+pack('<I4s',len(data),b'BIN\0')+data)
        return counts
