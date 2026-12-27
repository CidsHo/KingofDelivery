section('10 Shell')
top=3.88 if sport else 3.78
box(4,3.9,-.044,8,7.8,.083,iron)
if sport:
    for i in range(8):
        for j in range(8):box(i+.5,j*.975+.4875,-.008,.997,.973,.016,concrete,.001,n=1)
else:
    for i in range(32):
        start=0
        for end in [(.67+i%3*.689)+2.45*j for j in range(3)]+[7.8]:
            box(i*.25+.125,(start+end)/2,-.008,.248,end-start-.002,.016,cream,.0007,n=1)
            start=end
for xx in (.052,7.948):box(xx,3.90,top/2,.104,7.8,top,wall)
box(4,7.733,top/2,8,.134,top,wall)
box(4,4.05,top+.066,8,7.5,.132,dark if sport else plaster)
finish('Structure')
for x in (1.056,2.87,5.13,6.944):
    box(x,4.07,top-.036,.053,6.734,.072,fixture)
    for j in range(5):
        y=1.013+j*1.504
        cyl(x,y,top-.169,.065,.19,dark if sport else snow)
        cyl(x,y,top-.265,.052,.009,led)
if sport:
    for y in (1.733,4.167,6.948):
        box(4,y,3.679,7.612,.124,.145,dark)
        box(4,y,3.60,4.731,.044,.018,led)
    rod([(3.832,.76,3.705),(3.832,7.455,3.705)],.148,sat,20)
    for j in range(6):rod([(3.832,1.167+1.13*j,3.705),(3.832,1.204+1.13*j,3.705)],.157,iron,20)
else:
    for yy,r in ((3.229,.913),(5.822,.708)):
        for i in range(3):
            x,y=4+r*cos(i*2*pi/3),yy+r*sin(i*2*pi/3)
            cyl(x,y,3.431,.003,.694,brass,6)
        for zz,m in ((3.104,brass),(3.077,led)):
            rod(oval(4,yy,zz,r,r,48),.016,m,6,True)
finish('Suspended tracks')
section('20 Shopfront')
# 2640 clear width. Roller cassette is wholly within the fascia.
for side in (-1,1):
    x=4+side*2.67
    box(4+side*3.9,.131,2.042,.20,.262,4.084,wall,.006)
    box(4+side*1.372,.168,1.53,.104,.251,3.06,fixture)
    box(4+side*1.334,.037,1.53,.015,.01,3.06,led)
    for zz,hh in ((.061,.122),(3.018,.084)):box(x,.156,zz,2.465,.2,hh,fixture,.004)
    for xx in (x-1.186,x+1.186):box(xx,.139,1.53,.038,.124,3.06,fixture)
    box(x,.123,1.548,2.374,.012,2.89,glass)
    for j in range(8):box(x-.955+j*.275,.106,1.085,.052,.005,.012,snow)
box(4,.206,3.572,7.619,.29,1.024,dark if sport else plum,.009)
box(4,.429,3.329,2.809,.14,.538,dark if sport else nut)
for z in (3.09,4.056):box(4,.053,z,7.568,.03,.027,grass if sport else brass)
finish('Display channels and fascia')
pictogram(0,0,0,1.32,logo)
finish('Fascia icon',(2.89,.033,3.606))
label('Fascia','zh',(4.245,.048,3.696),.239,logo)
label('Fascia','en',(4.245,.048,3.387),.123,logo)
section('21 Roller')
for i in range(45):
    if i<2:
        box(0,0,0,2.64,.032,.068,dark if sport else bronze,.002,n=1)
        box(0,-.019,-.021,2.632,.009,.011,iron)
        if i==0:box(0,-.024,-.012,2.634,.023,.044,iron,.003)
        blade=mesh('Roller bar' if not i else 'Blade')
    o=obj(f'Shutter {i:02}',blade,(4,.343,0))
    drive(o,'location','Closed',f'min({3.094+i*.007:.5f},{3.094+i*.068:.5f}-3.06*x)',2)
for x in (2.653,5.347):box(x,.342,1.58,.054,.122,3.16,iron)
finish('Guides')
section('30 Windows')
for j,x in enumerate((1.436,6.564)):
    side=1 if j==0 else -1
    box(x,.974,.108,2.228,1.42,.216,dark if sport else nut,.014)
    box(x,.974,.219,2.241,1.428,.046,ash if sport else lime,.009)
    box(x,.254,.12,2.121,.026,.018,flash if sport else brass)
    if sport:
        # Staggered risers and climbing cord. The right-hand window shows the equipment kit.
        xx=x+side*.529
        for i in range(4):
            xx2=x-.974+i*.636
            rod([(xx2,1.602,.253),(xx2+(-1)**i*.535,1.602,2.946)],.009,grass if i==1 else orange,7)
        box(xx,.992,.425,.766,.68,.366,ash,.018)
        box(xx,.992,.59,.77,.685,.045,iron,.003)
        put(packs,j+1,xx,.963,.6125,-side*10,1.21)
        put(mats,2+j,x,.472,.242,side*7)
        put(mannequins,2*j,x-side*.431,.961,.242,side*14,1.015)
        for i in range(2):
            xx2=x+side*(.831+.112*i)
            y=.496+.017*i
            cyl(xx2,y,.895,.0085,1.285,sat,8)
            cyl(xx2,y,1.455,.021,.18,coal,10)
            cyl(xx2,y,.326,.034,.012,iron,12)
            cyl(xx2,y,.867,.012,.063,orange,8)
    else:
        # Tall fabric strips and two individually posed display forms.
        for i in range(6):
            xx=x-.906+i*.362
            box(xx,1.655,1.761,.276,.021,2.739-.074*i,rose if i%3==j else ivory,.006,(-1)**i*16,n=1)
        cyl(x,.982,.336,.626,.188,plaster,36)
        cyl(x,.982,.423,.635,.023,brass,36)
        put(mannequins,j,x,.973,.4345,side*15,1.018)
        cyl(x-side*.767,.659,.511,.225,.538,plum,24)
        for t in range(3):put(stacks,j+t,x-side*.767,.652,.78+.088*t,-9+j*18)
    finish('Window '+str(j+1))
section('31 Walls')
# A conventional hanger hook sits around the rail. Each garment retains its own mesh.
def rack(x,y,angle,kind,length=1.819):
    from math import radians as rr
    a=rr(angle)
    for side in (-1,1):
        cyl(side*(length*.5-.047),0,1.014,.017,1.969,fixture,10)
        box(side*(length*.5-.047),0,.031,.139,.544,.062,fixture,.004,n=1)
    box(0,0,.177,length,.636,.107,panel,.009)
    roll(0,0,1.973,.017,length-.053,fixture)
    box(0,0,2.133,length,.635,.053,panel,.009)
    box(0,-.276,2.098,length-.04,.022,.012,led)
    finish('Rail',(x,y,0),angle)
    count=int((length-.25)/.178)
    for i in range(count):
        dist=.18*(i-(count-1)*.5)
        put(hanging,kind+i//3,x+dist*cos(a),y+dist*sin(a),.368,angle+90+(-1)**i*1.25)
    for i in range(3):
        dist=.491*(i-1)
        if sport:put(packs,kind+i,x+dist*cos(a),y+dist*sin(a),2.1595,angle)
        else:
            for j in range(2+(i+kind)%3):put(stacks,kind+i,x+dist*cos(a),y+dist*sin(a),2.1595+.088*j,angle)
def cubes(x,y,angle,kind):
    a=rad(angle)
    box(0,.279,1.47,1.769,.074,2.94,ash if sport else oak)
    for side in (-1,1):box(.854*side,0,1.47,.057,.533,2.94,fixture)
    for j in range(5):
        z=.268+.648*j
        box(0,0,z,1.695,.502,.046,panel,.004)
        if j:box(0,-.206,z-.028,1.658,.016,.01,led)
        if j==4:break
        for i in range(3):
            u=.496*(i-1)
            xx,yy,zz=x+u*cos(a),y+u*sin(a),z+.023
            if sport:
                if j%2==1:put(packs,i+j+kind,xx,yy,zz,angle+rng.uniform(-9,9),.96)
                else:
                    put(mats,i+kind,xx,yy,zz,angle)
                    put(mats,i+kind,xx,yy,zz+.236,angle)
            else:
                for k in range(2+(j+i)%3):
                    put(stacks,kind+i+j,xx,yy,zz+k*.088,angle+rng.uniform(-4,4))
    finish('Shelf bay',(x,y,0),angle)
for side in (0,1):
    x=.526 if side==0 else 7.474
    a=90 if side==0 else -90
    for j in range(2):
        y=3.054+1.936*j
        if (side+j)%2==0 or (not sport and j==1):rack(x,y,a,2*side+j)
        else:cubes(x,y,a,side+j)
    for y in (3.054,4.99):
        box(x+(-.324 if side==0 else .324),y,1.864,.072,1.866,3.416,oak if not sport else dark)
    finish('Slatwall '+str(side))
# Fitting room at right rear, or pack fit bench and full-length mirror.
section('32 Fitting')
x=6.55
box(x,6.077,2.854,2.407,.202,.608,fixture,.006)
box(x,5.962,2.789,2.296,.033,.401,feature)
box(x,5.943,2.615,2.198,.011,.009,led)
finish('Service lintel')
label('Service','zh',(x,5.936,2.873),.127,snow)
label('Service','en',(x,5.936,2.704),.065,snow)
section('32 Fitting')
for i in (-1,1):
    xx=x+i*1.165
    box(xx,6.8,1.569,.076,1.584,3.138,panel)
    box(xx,6.004,1.52,.083,.03,3.04,fixture)
box(x,7.612,1.418,2.21,.064,2.772,feature)
box(x,7.56,1.323,1.473,.023,2.392,reflect)
for i in (-1,1):box(x+i*.76,7.551,1.319,.026,.022,2.391,led)
if sport:
    box(6.748,6.888,.199,1.727,.511,.398,dark,.025)
    box(6.748,6.888,.41,1.749,.538,.081,ash,.017)
    put(packs,1,7.182,6.862,.4505,-16)
    shoe(6.479,6.472,0,hide)
    shoe(6.662,6.517,0,hide)
    for xx in (5.58,5.717):
        cyl(xx,6.716,.664,.009,1.327,sat,8)
        cyl(xx,6.716,1.234,.025,.207,rubber,10)
else:
    roll(x,6.131,2.481,.021,2.262,brass)
    for i in range(21):
        xx=5.518+.0813*i
        y=6.121+.027*sin(i*2.03)
        rings=[oval(xx-.225*(1-z/2.46)*(i/20)**3,y+.017*sin(z*3.46+i),z,.054,.04,10) for z in (.046,.336,1.37,2.415,2.447)]
        loft(rings,rose)
        cyl(xx,y,2.468,.019,.08,brass,8)
    cyl(7.27,6.807,.181,.249,.362,brass,20)
    cyl(7.27,6.807,.39,.272,.132,plum,24)
finish('Changing and fit booth')
section('33 Floor display')
if sport:
    # Stepped terrain, torso form and light climbing wall.
    box(2.182,3.52,.123,1.188,1.946,.246,dark,.017)
    box(2.182,3.52,.25,1.204,1.966,.04,grass,.009)
    box(2.167,3.843,.529,1.089,1.138,.518,ash,.008)
    box(2.167,3.843,.788,1.102,1.148,.046,dark,.006)
    put(mannequins,0,2.164,3.897,.811,33)
    put(packs,0,2.101,2.927,.27,19)
    put(mats,4,2.53,2.967,.27,88)
    for i in range(8):
        box(2.166,4.548,1.498,.942,.028,2.56,pine)
        if i==0:break
    for i in range(14):
        x=1.84+.297*(i%3)+rng.uniform(-.055,.055);z=.515+i*.161
        plate(x,4.489,z,.047+.03*rng.random(),.091,orange if i%2==0 else grass)
        plate(x,4.439,z,.011,.012,iron)
    finish('Trail plinth')
    box(5.907,3.669,.329,1.201,1.987,.658,iron,.018)
    box(5.907,3.669,.683,1.219,2.009,.05,ash,.008)
    box(5.907,4.142,.876,1.047,.827,.336,concrete,.021)
    box(5.907,4.142,1.049,1.074,.841,.043,ash,.008)
    for xx in (5.629,5.821,6.019,6.211):shoe(xx,3.086,.708,hide if xx<5.95 else pine)
    for i in range(3):
        xx=5.64+i*.231
        cyl(xx,3.505,.827,.048,.238,(dark,grass,orange)[i])
        cyl(xx,3.505,.959,.039,.034,rubber)
        rod([(xx-.025,3.505,.976),(xx,3.505,1.008),(xx+.025,3.505,.976)],.006,iron,6)
    put(packs,4,5.723,4.095,1.0705,-14)
    put(packs,2,6.176,4.048,1.0705,8)
    finish('Trekking boots and kit')
else:
    # Oval presentation islands and a half-empty fitting rail near the lounge.
    for xx,yy,h,r in ((2.095,3.622,.332,.602),(5.934,3.639,.721,.659)):
        cyl(xx,yy,h/2,r-.058,h,plum if xx<4 else oak,36)
        cyl(xx,yy,h-.012,r,.05,brass,36)
        cyl(xx,yy,h+.019,r,.032,lime,36)
        finish('Circular island')
    put(mannequins,2,2.088,3.632,.367,27,1.017)
    for j in range(3):
        xx,yy=5.934+.336*cos(j*2*pi/3),3.639+.355*sin(j*2*pi/3)
        for n in range((2,4,3)[j]):put(stacks,4-j,xx,yy,.756+.088*n,-14+j*9+rng.uniform(-3,3))
    # Open sample hanger mount for a hero garment on the back wall.
    box(1.655,7.477,1.821,1.879,.246,3.049,cream,.024)
    roll(1.655,7.107,2.443,.018,1.634,brass)
    for xx in (.866,2.444):cyl(xx,7.107,2.729,.018,.572,brass)
    finish('Sample rail')
    put(hanging,2,1.677,7.066,.841,0,1)
    for xx in (1.173,2.128):
        rod([(xx-.19,7.127,2.275),(xx,7.127,2.362),(xx+.19,7.127,2.275),(xx-.19,7.127,2.275)],.009,oak,6)
        cyl(xx,7.127,2.407,.005,.106,brass,6)
    box(1.736,6.225,.182,1.379,.578,.364,plum,.084)
    box(1.736,6.225,.388,1.403,.614,.166,rose,.078)
    put(stacks,0,1.366,6.163,.471,12)
    finish('Lounge')
if sport:cubes(1.558,7.274,0,2)
section('34 Counter')
box(3.883,7.536,1.715,2.566,.223,3.43,ash if sport else rose,.01)
for i in range(18):
    x=2.687+i*.141
    box(x,7.395,1.716,.044,.052,3.413,dark if sport else oak)
plate(3.872,7.314,2.128,.856,.127,pine if sport else plum)
orb(3.872,7.236,2.128,.814,.012,grass if sport else brass)
pictogram(3.872,7.206,2.128,1.72,led)
box(3.855,5.799,.465,2.363,.776,.93,panel,.025)
box(3.855,5.395,.454,2.257,.045,.739,feature,.007)
for x in (2.838,4.872):box(x,5.362,.456,.016,.018,.691,fixture)
box(3.855,5.799,.948,2.433,.876,.076,concrete if sport else lime,.016)
box(3.855,5.38,.901,2.204,.028,.013,led)
box(4.126,5.819,1.005,.293,.208,.038,iron,.007)
cyl(4.126,5.878,1.147,.034,.253,sat)
box(4.126,5.846,1.279,.497,.043,.301,black,.012)
box(4.126,5.869,1.279,.466,.008,.277,blue)
box(4.431,5.502,1.012,.11,.151,.052,iron,.007,-16)
box(4.439,5.53,1.04,.085,.064,.012,blue,.003,-16)
for i in range(4):box(4.736,5.895,.988+i*.004,.216,.288,.004,snow,0,4*i)
box(4.763,5.863,1.009,.012,.139,.012,black,.003,16)
cyl(4.855,5.542,1.069,.046,.166,tag)
cyl(4.855,5.542,1.157,.048,.018,rubber)
for i in range(2):
    x,y,h=3.075+i*.354,5.74+i*.076,.394-i*.058
    for a in (-1,1):
        box(x,y+a*.077,.986+h/2,.323,.006,h,tag if sport else ivory)
        box(x+a*.159,y,.986+h/2,.006,.156,h,tag if sport else ivory)
        rod([(x+.073*cos(j*pi/12),y+a*.078,.973+h+.118*sin(j*pi/12)) for j in range(13)],.004,hide3,6)
    pictogram(x,y-.087,.994+h/2,.301,feature)
finish('Sales wrap')
section('40 Lighting')
key=(.9,.967,1) if sport else (1,.865,.742)
for x in (1.33,6.67):
    light('Display window',(x,.497,2.976),(x,1.194,1.128),124,1.004,key)
    light('Shelf wash',(x,3.941,3.337),(.344 if x<4 else 7.656,4.294,1.622),184,2.528,key)
    light('Island',(x+.866 if x<4 else x-.866,2.391,3.271),(x,3.608,1.242),197,1.499,key)
    light('Rear bay',(x,5.582,3.24),(x,7.378,1.416),135,1.504,key)
light('Counter',(3.802,6.272,3.198),(4,7.27,1.397),139,1.68,key)
light('Entry',(4,.61,3.046),(4,.491,2.523),18,2.309,key,'Sign',.088)
section('90 Cameras')
shots=[]
def camera(name,p,t,lens,shift=0):
    data=b.data.cameras.new(shop+' '+name)
    data.lens=lens
    data.clip_start=.026
    data.clip_end=200
    data.shift_y=shift
    data.display_size=.1
    o=obj(name,data,p)
    o.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler()
    shots.append((o.name,*p,*t,lens,shift))
    return o
s.camera=camera('Inside',(3.794,1.168,1.53),(4.266,5.66,1.451),18,.003)
camera('Arcade',(4,-4.689,1.53),(4,0,1.53),19.99,.06)
camera('Counter',(3.883,3.145,1.53),(4.565,6.402,1.433),21,.009)
camera('Display',(3.621,2.627,1.53),(2.143,3.678,1.334),23,.022)
with (path/(shop+'_Cameras.csv')).open('w',encoding='utf-8',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('camera x_m y_m z_m aim_x_m aim_y_m aim_z_m lens_mm shift_y'.split())
    w.writerows(shots)
b.context.view_layer.update()
b.ops.file.pack_all()
b.ops.wm.save_as_mainfile(filepath=str(path/(shop+'.blend')),compress=True)
print('SHOP',shop,len(s.objects),sum(len(o.data.loop_triangles) for o in s.objects if o.type=='MESH'),flush=True)
