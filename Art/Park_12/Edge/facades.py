"""Metric bays. Origin at the outer face, local +Y inward. Physical glazing is recessed."""
linen=mat('Voile','e5d8bc',.78,noise=('b6b1a5',(42,42,1.2),.0016))
stone=mat('Light stone','dacdbb',.61,noise=('b0a894',(16,17,21),.0009))
teal=mat('Anodised petrol','456068',.34,.44)
mirrored=mat('Reflector','949997',.11,.76)
mauve=mat('Heather','805866',.66)
opal=mat('Parcel sign','f5dec3',.48,light=('Interior',1.95))
smoke=mat('Shallow glass','69848b',.21,.15)
# Front window reflections remain transparent at player height.
bs=glass.node_tree.nodes['Principled BSDF']
bs.inputs['Base Color'].default_value=col('7d9fac')
next(n for n in glass.node_tree.nodes if n.type=='MIX_SHADER').inputs[0].default_value=.147
pane=b.data.materials.new('Edge balcony panel');pane.use_nodes=True
nodes=pane.node_tree.nodes;links=pane.node_tree.links
mix=nodes.new('ShaderNodeMixShader');clear=nodes.new('ShaderNodeBsdfTransparent')
mix.inputs[0].default_value=.24
clear.inputs[0].default_value=(.83,.92,.94,1)
nodes['Principled BSDF'].inputs['Base Color'].default_value=col('376778')
nodes['Principled BSDF'].inputs['Roughness'].default_value=.18
links.new(clear.outputs[0],mix.inputs[1]);links.new(nodes['Principled BSDF'].outputs[0],mix.inputs[2]);links.new(mix.outputs[0],nodes['Material Output'].inputs[0])
panes=[upper,goldlit,upper,coollit,goldlit,upper]
def curtain(x,y,z,w,h,m,angle=0,folds=8):
    # Alternating folds are modelled so that a side view still reads as fabric.
    p=[]
    for i in range(folds+1):
        u=x-w/2+i*w/folds
        v=y+.055*(i%2)
        p.extend([(u+angle,v,z+.01*(i%2)),(u,v,z+h)])
    add(p,[(i*2,i*2+2,i*2+3,i*2+1) for i in range(folds)],m)
def apartment(style,balcony,small=False):
    # Reference pitch is 5 m. Slabs, spandrels, bays and columns are drawn separately.
    ww=3.45 if not small else 2.56
    depth=1.385 if balcony else .214
    base=.256 if balcony else (.822 if small else .658)
    height=2.683-base
    back=depth+.712
    tone=(linen,plaster,glaze,stone,linen,mauve)[style]
    box(0,back,(base+2.683)/2,ww+.09,.055,height+.046,panes[style])
    for t in (-1,1):
        box(t*(ww/2+.012),depth+.344,1.52,.078,.731,2.481,slate)
        box(0,depth+.344,base+height*(t+1)/2,ww,.711,.052,slate)
    # A broad opaque back and side reveals confine each optical room to the window opening.
    if style in (0,2,5):
        box(-.194,depth+.456,base+.174,ww*.593,.248,.324,nut)
        box(-.24,depth+.312,base+.182,ww*.506,.057,.265,oak)
    elif style==3:
        box(.267,depth+.493,base+.27,ww*.58,.055,.536,sat)
        for i in range(3):box(.267,depth+.46,base+.153+i*.138,ww*.565,.018,.036,iron)
    for i in (-1,1):
        full=(.342,.225,.426,.189,.276,.37)[(style+(1 if i==1 else 0))%6]
        w=ww*full
        curtain(i*(ww-w)*.5,depth+.158,base+.021,w,height-.013,tone,-i*.04,7)
    box(0,depth-.012,base+height*.5,ww,.012,height,glass)
    for x in (-ww/2,ww*.079,ww/2):box(x,depth-.034,base+height*.5,.077,.089,height+.094,iron)
    for z in (base,2.684):box(0,depth-.037,z,ww+.107,.11,.067,iron)
    if style%2:box(0,depth-.047,2.192,ww,.093,.046,iron)
    if balcony:
        box(0,.746,.108,4.696,1.461,.192,stone)
        box(0,.094,.776,4.407,.042,.948,pane if style%3 else slate)
        box(0,.094,1.261,4.529,.097,.076,iron)
        for i in range(5):box(-2.211+i*1.1055,.088,.703,.043,.058,1.07,iron)
        if style in (0,3,4):
            for i in range(2):
                x=1.357+i*.337
                cyl(x,.513,.382,.144,.351,terracotta if i else stone,8)
                for j in range(7):
                    a=j*2*pi/7
                    add([(x,.517,.523),(x+.21*cos(a),.517+.23*sin(a),.786),(x+.31*cos(a+.233),.517+.283*sin(a+.23),.997+.213*sin(a*2)),(x+.217*cos(a+.41),.517+.215*sin(a+.41),.739)],[(0,1,2),(0,2,3)],leaf if j%2 else basil)
        if style==2:
            box(-1.52,.847,.558,.887,.464,.713,sat)
            plate(-1.576,.609,.556,.258,.048,slate)
            for i in range(7):box(-1.574,.573,.348+i*.069,.509,.028,.018,cement)
        if style==5:
            box(.779,.784,.413,.778,.55,.441,tag)
            box(.779,.784,.637,.037,.55,.016,cream)
            box(-.629,.471,.814,.63,.336,1.215,cream)
            box(-.632,.289,.983,.591,.012,.16,blue)
    return mesh(('Balcony ' if balcony else 'Service ' if small else 'Home ')+str(style))
def office_bay(style):
    # Reference pitch 3 m. Open blinds show monitor backs or storage, low shades vary by bay.
    base=.515
    y=.167
    box(0,1.064,1.843,2.998,.065,2.796,panes[style])
    for t in (-1,1):
        box(1.471*t,.591,1.84,.057,.917,2.789,slate)
        box(0,.596,1.849+t*1.342,2.974,.919,.071,slate)
    if style in (0,1,3,4):
        box(0,.689,.962,2.298,.568,.089,nut)
        for x in (-.575,.572):
            box(x,.624,1.317,.071,.076,.621,iron)
            box(x,.587,1.512,.704,.092,.432,iron)
        box(-.978,.561,1.214,.234,.246,.425,cement)
    else:
        box(-.269,.722,.992,1.989,.369,.959,oak)
    blind=(.56,.83,1.929,.195,1.465,.389)[style]
    box(0,.349,3.22-blind/2,2.799,.023,blind,(linen,stone,slate)[style%3])
    box(0,.326,3.212-blind,2.811,.047,.036,iron)
    box(0,y,1.862,2.998,.012,2.733,glass)
    box(.317,.138,1.86,.049,.083,2.717,iron)
    return mesh('Office '+str(style))
def bush(i):
    for j in range(4):
        x=(j-1.5)*.472
        for u in range(2):
            y=-.18+.346*u
            rings=[]
            for radius,height in ((.24,.04),(.39,.246),(.264,.526),(.128,.572)):
                rings.append([(x+cos(a*pi/3)*radius,y+sin(a*pi/3)*radius,height+rng.uniform(-.056,.079)) for a in range(6)])
            loft(rings,(leaf,moss,basil)[(i+u+j)%3])
    return mesh('Hedge '+str(i))
def plant():
    cyl(0,0,.245,.227,.49,stone,12)
    cyl(0,0,.483,.24,.042,bronze,12)
    for i in range(18):
        a=2*pi*i/18
        h=1.01+.256*sin(5*a)
        x,y=.288*cos(a),.272*sin(a)
        add([(0,0,.488),(x-.086*sin(a),y+.086*cos(a),h),(1.355*x,1.355*y,h+.164),(x+.084*sin(a),y-.084*cos(a),h),(x,y,h+.031)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],(leaf,moss,basil)[i%3])
    return mesh('Potted leaves')
homes=[[apartment(i,kind==1,kind==2) for i in range(6)] for kind in range(3)]
work=[office_bay(i) for i in range(6)]
hedges=[bush(i) for i in range(3)]
pot=plant()
def module(ref,x,y,z,angle,scale):
    item=place(ref,x,y,z,angle)
    item.scale.x=scale
    return item
def shell():
    box(0,d/2,-.062,w,d,.109,cement)
    # A 1.8 m front garden is recessed into the lot on both sides of the lobby.
    for t in (-1,1):
        wing=(w-lobby)/2
        x=t*(lobby/2+wing/2)
        box(x,(d+2.286)/2,pitch/2,wing,d-2.286,pitch,skin)
        box(x,1.185,.163,wing-.286,1.346,.326,stone)
        box(x,1.185,.323,wing-.34,1.247,.062,nut)
        groups=max(1,int(wing/2.09))
        for i in range(groups):
            u=x-(groups-1)*1.013+i*2.026
            place(hedges[(i+index)%3],u,1.186,.344)
        n=max(2,round(wing/(3 if office else 4.8)))
        for j in range(n):
            u=x-wing/2+(j+.5)*wing/n
            ww=wing/n-.311
            box(u,2.213,pitch*.509,ww,.126,pitch-.943,upper)
            box(u,2.125,pitch*.503,ww,.077,.073,frame)
            box(u,2.115,pitch*.516,.083,.071,pitch-.9,frame)
        box(x,2.016,pitch-.219,wing,.533,.384,frame)
    box(0,(d+end)/2,pitch*.5,lobby,d-end,pitch,skin)
    box(0,d-.117,pitch/2,w,.232,pitch,skin)
    for side in (-1,1):
        c=(d-2.407)/4
        for j in range(4):
            box(side*(w/2-.026),2.401+(j+.5)*c,pitch*.446,.047,c-.254,pitch-.971,frame)
    finish(key+' Garden wings')
    # Main volume interior behind individual shallow bays, leaving a genuine depth recess.
    box(0,d/2,(roof+pitch)/2,w-3.553,d-4.944,roof-pitch,slate)
    for side,(x,y,a,length) in enumerate(((0,0,0,w),(w/2,d/2,90,d),(0,d,180,w),(-w/2,d/2,-90,d))):
        n=max(2,round(length/(3.064 if office else 5.114)))
        bay=length/n
        ratio=bay/(3 if office else 5)
        south=side==0
        for level in range(1,floors):
            z=level*pitch
            # Continuous slab edges and shadow reveals in front of all four orientations.
            if office:
                box(0,.692,z+.214,length,1.354,.5,skin)
                box(0,.682,z+3.55,length,1.338,.678,skin)
                box(0,.089,z+.454,length,.149,.085,frame)
                if index!=2:box(0,.126,z+3.365,length,.244,.094,frame)
            else:
                box(0,.83,z+2.92,length,1.634,.441,skin)
                box(0,.823,z+.097,length,1.624,.201,skin)
            for j in range(n):
                pos=(j+.5)*bay-length/2
                deco=(rng.randrange(6)+level+index*2)%6
                if office:
                    me=work[deco]
                else:
                    balcony=south and (j in (0,n-1) or (j+index)%3==0)
                    small=not south
                    me=homes[1 if balcony else 2 if small else 0][deco]
                    ww=2.56 if small else 3.45
                    fy=1.385 if balcony else .214
                    for t in (-1,1):
                        box(pos+t*(5+ww)*.25*ratio,fy+.274,z+1.522,(5-ww)*.5*ratio,.722,2.636,skin)
                    if not balcony:
                        box(pos,.388,z+.346,bay,.679,.893 if small else .609,skin)
                        box(pos,.153,z+(.789 if small else .633),ww*ratio+.177,.284,.068,frame)
                    if balcony:
                        for t in (-1,1):box(pos+t*(bay/2-.067),.831,z+1.456,.128,1.473,2.808,skin)
                u,v=(x+pos,y) if side==0 else (x,y+pos) if side==1 else (x-pos,y) if side==2 else (x,y-pos)
                module(me,u,v,z,a,ratio)
        if office:
            for j in range(n+1):
                u=bay*(j-n/2)
                if j in (0,n):u*=.991
                box(u,.158,(roof+pitch)/2,.088 if index==2 else .15,.292,roof-pitch,frame)
        else:
            for t in (-1,1):
                box(t*(length*.5-.15),.844,(roof+pitch)/2,.287,1.643,roof-pitch,skin)
        finish(key+' Face '+str(side),(x,y,0),a)
    if office:box(0,d/2,roof-.423,w,d,.862,skin)
    box(0,d/2,roof+.096,w,d,.212,skin)
    for t in (-1,1):
        box(t*(w/2-.135),d/2,roof+.367,.256,d,.468,frame)
        box(0,d/2+t*(d/2-.135),roof+.367,w-.296,.256,.468,frame)
    box(0,d/2,roof+.242,w-.581,d-.581,.089,cement)
    for i in range(1,round(w/3)):
        box(-w/2+3*i,d/2,roof+.29,.061,d-.812,.018,iron)
    v=d/2+(2 if office else 1)
    rw,rd=(14,7) if office else (9,5)
    box(0,v,roof+1.667,rw,rd,2.766,skin)
    box(0,v,roof+3.093,rw+.346,rd+.322,.121,frame)
    box(-1.656,v-rd/2-.068,roof+1.407,1.461,.126,2.203,slate)
    for j in range(12):box(1.554,v-rd/2-.051,roof+1.073+.114*j,2.781,.109,.052,iron)
    for t in (-1,1):
        x=t*(rw/2+2.995)
        box(x,v,roof+.518,3.624,2.489,.461,slate)
        for j in (-1,1):
            xx=x+.775*j
            box(xx,v,roof+1.214,1.438,1.817,.976,sat)
            for u in (-1,1):
                cyl(xx,v+u*.447,roof+1.724,.387,.061,slate,12)
                for i in range(6):box(xx,v+.447*u-.242+.095*i,roof+1.769,.631,.022,.024,iron)
        box(x,v-2.136,roof+.526,.549,2.891,.472,cement)
        box(x*.68,v-3.316,roof+.526,abs(x)*.736,.539,.471,cement)
    finish(key+' Roof')
