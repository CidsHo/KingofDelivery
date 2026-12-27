"""One independent mesh per lot. Geometry is generated directly at distance scale, not decimated."""
from math import pi,sin,cos
import random
def wall(hexcode):return (0,hexcode)
bone=wall('d7d1c3');sand=wall('c5b699');chrome=wall('8b9292');pale=wall('ece8df')
brick=wall('a55e43');bronze=wall('996545');iron=wall('404746');teal=wall('496462')
roofmat=wall('9fa29b');rail=wall('6c7f81');joint=wall('545654');mid=wall('a2a294')
colors=[wall(c) for c in ('35725d','6d4031','324d59','883f35','788364','a45d42','366b51','ba7c43','385962','78a5ae','8b3f38','e36833','667455','632a25','355369')]
old_tones={1:teal,2:brick,3:wall('397773'),4:wall('63833e'),5:wall('a5462a')}
class Design:
    def __init__(self,key,w,d,f,orientation):
        self.key=key;self.w=w;self.d=d;self.f=f
        self.n=int(key[1:]) if len(key)>1 else 0
        self.direction='SENW'.index(orientation)
        self.block=Block(key);self.box=self.block.box;self.face=self.block.face
        self.rng=random.Random(key+'p13')
        self.windows=0
    def pane(self,force=None):
        r=self.rng.random()
        kind=force if force is not None else 2 if r<.207 else 3 if r<.303 else 1
        if self.windows<3:kind=[2,3,1][self.windows]
        self.windows+=1
        if self.key in ('A','B','C') or self.key[0]=='W':
            colors=['586f78','637d87','4b646a','789194','627a80'] if self.key!='B' else ['66878a','719092','527575','78989c']
        else:colors=['45595c','687573','525f62','89928b','4c595c']
        return kind,self.rng.choice(colors)
    def project(self,side,u,inward,z):
        return ((u,inward-self.d/2,z),(self.w/2-inward,u,z),(-u,self.d/2-inward,z),(inward-self.w/2,-u,z))[side]
    def box_at(self,side,u,z,width,thickness,height,distance,m):
        x,y,_=self.project(side,u,distance,z)
        self.box(x,y,z,thickness if side%2 else width,width if side%2 else thickness,height,m)
    def cover(self,side,u,z,width,height,inward,m):
        self.face([self.project(side,x,inward,v) for x,v in ((u-width/2,z),(u+width/2,z),(u+width/2,z+height),(u-width/2,z+height))],m)
    def wrap(self,z,w,d,r,h,m,y=0,parts=3):
        p=[(a*(w*.5-r)+r*cos((k+i/parts)*pi/2),y+b*(d*.5-r)+r*sin((k+i/parts)*pi/2)) for k,(a,b) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))) for i in range(parts+1)]
        lo=[(x,t,z) for x,t in p];hi=[(x,t,z+h) for x,t in p]
        self.face(lo[::-1],m);self.face(hi,m)
        for i in range(len(p)):self.face((lo[i-1],lo[i],hi[i],hi[i-1]),m)
    def corners(self,w,d,y,z,height):
        # Three glazed facets per corner follow the actual straight-run tangent.
        for k,(sx,sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
            def arc(t,level):
                a=(k+t/3)*pi/2
                return (sx*(w*.5-2.55)+2.595*cos(a),y+sy*(d*.5-2.55)+2.595*sin(a),level)
            for j in range(3):
                self.face([arc(j+.031,z),arc(j+.969,z),arc(j+.969,z+height),arc(j+.031,z+height)],self.pane())
    def portal(self,size,height,projection,m,offset=0,deep=.17):
        s=self.direction
        self.box_at(s,offset,height,size+.36,projection,.27,-projection*.5,m)
        self.cover(s,offset,.03,size-.22,height-.051,-.16,self.pane(2))
        for t in (-1,1):
            self.box_at(s,offset+t*(size/2-.068),0,.17,deep+.14,height,-deep*.5,m)
        self.cover(s,offset,0,.156,height,-.227,iron)
    def tower(self):
        a=self.key=='A'
        if a:
            self.wrap(0,48,50,2.75,5.735,iron)
            self.wrap(5.735,48.48,50.48,2.99,.265,bronze)
            for side in range(4):
                span=42 if side%2==0 else 44
                for i in range(span//2):
                    x=2*i-span/2+1
                    if side==0 and abs(x-12)<8:continue
                    self.cover(side,x,.19,1.862,5.194,-.048,self.pane())
            self.portal(16.,5.21,3.52,bronze,12.)
        y=3 if a else 0
        w,d=(36,36) if a else (self.w,self.d)
        m=bone if self.key!='B' else pale
        self.roof=72 if a else round(5.4+(self.f-1)*3.6,3)
        # A keeps a single 36 m shaft from 2F. Only B and C have projecting white ribbons.
        z=6 if a else 0
        self.wrap(z,w,d,2.55,self.roof-z,iron,y)
        for i in range(1 if a else 0,self.f):
            h=(4.8 if i<5 else 3.6) if a else (5.4 if i==0 else 3.6)
            for side in range(4):
                length=(w if side%2==0 else d)-5.1
                count=round(length/2)
                pitch=length/count
                for j in range(count):
                    x=(j+.5)*pitch-length/2
                    if i==0 and side==0 and abs(x)<4.48:continue
                    a1=x-(pitch-.121)/2;a2=x+(pitch-.121)/2
                    def p(u,v):
                        return ((u,y-d/2-.042,v),(w/2+.042,y+u,v),(-u,y+d/2+.042,v),(-w/2-.042,y-u,v))[side]
                    self.face((p(a1,z+.036),p(a2,z+.036),p(a2,z+h-(.445 if a else .64)),p(a1,z+h-(.445 if a else .64))),self.pane())
            self.corners(w,d,y,z+.036,h-(.481 if a else .676))
            if not a:self.wrap(z+h-.414,w+.836,d+.836,2.871,.422,m,y)
            z+=h
        if a:
            # Upright fins deliberately cross the narrow dark spandrels.
            for s in range(4):
                for j in range(-15,16,4):
                    x,y0=((j,y-d*.5-.101),(w*.5+.101,y+j),(-j,y+d*.5+.101),(-w*.5-.101,y-j))[s]
                    for z,h,mf in ((6,19.2,bronze),(25.2,46.8,bone)):
                        self.box(x,y0,z,.18 if s%2==0 else .264,.264 if s%2==0 else .18,h,mf)
            self.wrap(72,36,36,2.55,.46,bone,y)
        else:
            self.portal(9.,5.144,3.361,bronze)
            self.wrap(self.roof,w+1.7,d+1.7,3.1,.61,pale,y)
        self.box(0,y+1,self.roof+(.46 if a else .60),14,12,3.6,chrome)
        self.box(0,y+1,self.roof+(4.06 if a else 4.2),14.35,12.35,.28,roofmat)
    def housing(self):
        w,d,n=self.w,self.d,self.n
        self.roof=self.f*3.1
        base=(bone,sand,pale,mid,roofmat,bone,brick,sand)[n-1]
        self.box(0,0,0,w,d,self.roof,base)
        for s in range(4):
            length=d if s%2 else w
            bays=max(2,round(length/5.11));pitch=length/bays
            for i in range(self.f):
                z=i*3.1
                for j in range(bays):
                    x=(j+.5)*pitch-length/2
                    if s==0 and i==0 and abs(x)<2.5:continue
                    balcony=(i and s==0 and (j in (0,bays-1) or (j+n)%3==0))
                    low=z+(.284 if balcony else .648 if s==0 else .803)
                    ww=pitch*(.724 if s==0 else .568)
                    self.cover(s,x,low,ww,z+2.694-low,-.056,self.pane())
                    self.cover(s,x+.148,low,.123,z+2.694-low,-.093,iron)
                    if balcony:
                        self.box_at(s,x,z+.105,pitch-.299,.934,.196,-.451,bone)
                        self.cover(s,x,z+.26,pitch-.42,.932,-.918,rail if (i+j)%3 else joint)
                        self.cover(s,x,z+1.187,pitch-.345,.106,-.926,iron)
                        for dx in (-pitch*.388,0,pitch*.388):
                            self.cover(s,x+dx,z+.24,.079,.981,-.945,iron)
                        if (j+i+n)%4==1:
                            self.box_at(s,x-.882,z+.294,.742,.436,.551,-.551,mid)
                            self.cover(s,x-.917,z+.399,.5,.29,-.779,iron)
                    elif s==0:self.cover(s,x,low-.095,ww+.061,.095,-.066,midsill)
                    if (j+i*3+s+n)%7 in (0,3):
                        self.cover(s,x+ww*.326,low,ww*.259,z+2.694-low,-.127,bone if j%3 else mid)
        self.portal(3.89,2.714,1.46,iron)
        self.box(0,0,self.roof,w,d,.49,roofmat)
        self.box(0,1,self.roof+.49,9,5,2.664,base)
        for t in (-1,1):self.box(7.46*t,1,self.roof+.49,3.2,2.201,1.251,chrome)
    def office(self):
        w,d,n=self.w,self.d,self.n
        self.roof=self.f*3.9+.8
        trim=(sand,teal,roofmat)[n-1]
        self.box(0,0,0,w,d,self.roof,trim)
        for s in range(4):
            length=d if s%2 else w
            count=round(length/3.064);pitch=length/count
            for i in range(self.f):
                z=i*3.9
                for j in range(count):
                    x=(j+.5)*pitch-length/2
                    if i==0 and s==0 and abs(x)<3.116:continue
                    self.cover(s,x,z+.48,pitch-.151,2.735,-.065,self.pane())
                    self.cover(s,x+.317,z+.48,.099,2.735,-.114,iron)
                    blind=(i+j*3+s+n)%7
                    if blind in (0,3,4):
                        hh=.415+.169*blind
                        self.cover(s,x,z+3.204-hh,pitch-.158,hh,-.097,mid if blind%2 else sand)
                self.cover(s,0,z+3.218,length,.24,-.088,iron if n==2 else pale)
            for j in range(1,count):
                self.cover(s,j*pitch-length/2,.03,.106,self.roof-.06,-.118,iron)
        self.portal(6.18,3.444,2.101,teal)
        self.box(0,0,self.roof,w,d,.492,roofmat)
        self.box(0,2,self.roof+.492,14,7,2.662,chrome)
        for t in (-1,1):self.box(9.945*t,2,self.roof+.492,3.228,2.201,1.239,mid)
    def retail(self,old):
        n=self.n
        width=self.d if self.direction%2 else self.w
        accent=(old_tones[n] if old else colors[n-1])
        base=((sand,brick,bone,mid,pale)[n-1] if old else (brick,bone,mid,sand,roofmat)[(n-1)%5])
        pitch,retail=(3.46,4.2) if old else (3.65,4.5)
        self.roof=retail+(self.f-1)*pitch
        self.box(0,0,0,self.w,self.d,self.roof,base)
        for side in range(4):
            # Shared party walls on the S strip have no protruding window panels.
            if old and ((side==1 and n!=5) or (side==3 and n!=1)):continue
            span=self.d if side%2 else self.w
            count=max(2,round(span/(2.805 if old else 2.36)))
            bay=span/count
            for f in range(1,self.f):
                z=retail+(f-1)*pitch
                for j in range(count):
                    x=(j+.5)*bay-span/2
                    self.cover(side,x,z+.565,bay*(.62 if old else .87),2.062 if old else 2.248,-.039,self.pane())
                    self.cover(side,x,z+.561,.097,2.122 if old else 2.261,-.083,iron)
                    if old and (j+n)%2==1:
                        self.box_at(side,x,z+.401,bay*.724,.562,.217,-.245,rail)
                        self.cover(side,x,z+.625,bay*.724,.601,-.523,joint)
            if side!=self.direction:continue
            opening=(1.46 if self.key=='S03' else 2.28 if old else 2.42)
            dx=1. if self.key=='S03' else 0.
            for sign in (-1,1):
                available=(width-opening)/2-sign*dx-.123
                if available<.12:continue
                qty=max(1,round(available/2.1))
                for j in range(qty):
                    x=dx+sign*(opening/2+available*(j+.5)/qty)
                    self.cover(side,x,.236,available/qty-.095,2.449,-.058,self.pane())
            self.portal(opening,2.735 if old else 3.082,1.071 if old else .891,accent,dx)
            self.cover(side,0,2.943 if old else 3.325,width-.26,.926, -.086,accent)
            self.cover(side,0,3.211 if old else 3.633,min(2.367,width*.6),.174,-.108,(2,'e6dabf'))
            if old:
                self.box_at(side,0,2.722,width-.125,1.425,.214,-.629,accent)
                for j in range(count*2):
                    self.cover(side,(j+.5)*span/(count*2)-span/2,2.729,.263,.186,-1.358,pale)
            else:
                self.box_at(side,0,3.102,width-.145,.97,.18,-.422,iron)
        self.box(0,0,self.roof,self.w,self.d,.267,chrome)
        if not old:
            for side in range(4):
                span=self.d if side%2 else self.w
                self.box_at(side,0,self.roof+.228,span,.19,.263,.108,base)
                if side!=self.direction:
                    self.cover(side,0,2.88,span-.13,.174,-.037,iron)
                    for j in range(1,int(span/3)):
                        self.cover(side,3*j-span/2,.79,1.117,1.26,-.065,self.pane())
            self.box(0,.699,self.roof+1.246,3.577,2.451,.126,iron)
            self.box(1.244,-.78,self.roof+.258,.49,1.921,.564,mid)
        elif self.f>1:
            self.box(0,-self.d*.19,self.roof+.276,self.w*.734,.51,.953,sand)
            for t in (-1,1):self.box(self.w*.342*t,.897,self.roof+.268,.19,.14,.998,iron)
        if self.key!='S03':self.box(0,.699,self.roof+.267,min(3.55,width*.67),2.409,1.53 if old else .979,mid)
    def create(self):
        if self.key in ('A','B','C'):self.tower()
        elif self.key[0]=='H':self.housing()
        elif self.key[0]=='W':self.office()
        else:self.retail(self.key[0]=='S')
        return self.block
midsill=wall('aab0a6')
