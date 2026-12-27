"""Noodle tenant kit. Executed inside build.py."""
def bowl(x,y,z,food=False,n=20):
    turn(x,y,z,[(.049,0),(.051,.013),(.076,.027),(.113,.088),(.119,.103),(.112,.106),(.079,.053),(.049,.019),(.002,.017)],snow,n)
    turn(x,y,z,[(.105,.073),(.111,.082)],petrol,n,False)
    turn(x,y,z,[(.114,.09),(.117,.095)],chili,n,False)
    if food:
        cyl(x,y,z+.077,.096,.004,toast,n)
        for j in range(8):
            pts=[]
            for i in range(16):
                a=(i*.27+j)*1.40
                r=.051+.021*sin(a*3+j)
                pts.append((x+r*cos(a),y+r*sin(a),z+.079+j*.0014+.001*sin(i)))
            line(pts,.0027,dough,5)
        for j in range(12):box(x+R(-.053,.048),y+R(-.039,.058),z+.094,.009,.006,.006,scallion,j*1.48)
def holder(x,y,z):
    cyl(x,y,z+.079,.048,.158,steel,14)
    cyl(x,y,z+.157,.041,.007,black)
    for j in range(13):
        a=j*2.4
        rod((x+.025*cos(a),y+.025*sin(a),z+.154),(x+.044*cos(a),y+.044*sin(a),z+R(.254,.299)),.0045,grain,5)
def condiments(x,y,z):
    rounded(x,y,z+.011,.354,.149,.022,.013,oak,3)
    holder(x-.114,y,z+.022)
    for j in range(2):
        u=x+.011+.109*j
        turn(u,y,z+.022,[(.035,0),(.041,.012),(.04,.073),(.027,.106),(.019,.119)],umber if j else chili,14)
        cyl(u,y,z+.149,.024,.018,steel)
        rod((u,y,z+.141),(u-.038,y,z+.167),.006,steel)
def kettle(x,y,z):
    turn(x,y,z,[(.154,0),(.166,.022),(.168,.362),(.182,.367),(.177,.39),(.159,.383),(.153,.016)],steel,28)
    cyl(x,y,z+.384,.175,.011,glasssteel,24)
    cyl(x,y,z+.401,.045,.028,black,16)
    for sign in (-1,1):rod((x+.157*sign,y,z+.29),(x+.234*sign,y,z+.29),.017,black)
def steamer(x,y,z,n=3):
    for j in range(n):
        u=z+j*.096
        cyl(x,y,u+.048,.158,.095,honey,20)
        for h in [.015,.081]:cyl(x,y,u+h,.163,.012,grain,20)
    cyl(x,y,z+n*.096+.009,.169,.018,grain,22)
    for i in range(9):
        t=(i-4)*.033
        box(x+t,y,z+n*.096+.02,.03,2*(.157**2-t*t)**.5,.009,honey)
    rod((x-.041,y,z+n*.096+.038),(x+.041,y,z+n*.096+.038),.014,oak)
def noodle():
    module('11 Tile service window')
    # Right-hand clear staff access beside the service line. Pickup bags stay to the side of the tray.
    box(3.479,5.358,.458,6.698,.68,.916,cement)
    box(3.479,5.349,.921,6.804,.783,.066,steel)
    tilewall(3.479,5.006,.471,6.698,.815,38,5,chili)
    box(3.479,4.993,.048,6.698,.026,.089,gun)
    for x in [.507,3.475,6.445]:
        box(x,5.274,1.576,.381,.563,1.244,grain)
        for xx in [-.157,.157]:box(x+xx,4.981,1.576,.021,.024,1.244,brass)
        box(x,4.989,1.573,.201,.021,1.237,umber)
    box(3.479,5.373,2.889,6.723,.764,1.394,wall)
    tilewall(3.479,4.956,2.836,6.716,1.171,42,7,milk)
    for z in (2.207,3.438):box(3.479,4.954,z,6.739,.136,.091,oak)
    for x,key in [(1.995,'Order'),(4.948,'Collect')]:
        box(x,4.91,2.807,2.256,.089,.835,grain)
        box(x,4.853,2.807,2.203,.035,.775,chili)
        label(key,x,4.827,2.808,.431,logo)
        box(x,5.276,2.182,2.38,.042,.028,light)
    for x in [.521,3.48,6.45]:
        medallion(x,4.934,2.818,.246,brand)
        medallion(x,4.932,2.818,.224,bronze)
        emblem(x,4.93,2.818,.334,logo)
    for x in [.509,3.466,6.433]:
        box(x,5.302,1.005,.392,.592,.092,glasssteel)
    for j in range(19):
        box(.836+j*.287,4.956,.923,R(.012,.091),.002,R(.0008,.0038),glasssteel)
    flush('Tile window')
    module('12 Pickup and till')
    register(1.691,5.251,.954)
    condiments(.994,5.274,.954)
    for j in range(3):cup(2.573+.131*j,5.285,.954)
    for j in range(2):
        u=4.012+j*.37
        tray(u,5.237,.954,.351,.409,oak)
        bowl(u,5.215,.981,True)
        for q in range(2):
            rod((u-.123,5.37+q*.014,.993),(u+.122,5.37+q*.014,.993),.0038,grain)
    bag(5.808,5.263,.954,.255);bag(5.494,5.354,.954,.221)
    holder(4.929,5.318,.954)
    for i in range(2):scuff(5.177+i*.041,5.128,.954,.056)
    flush('Pickup station')
    module('13 Open kitchen')
    tilewall(4,7.638,1.658,7.721,2.78,35,13,milk,glasssteel)
    slab(4,7.232,7.44,.743,.88,glasssteel,steel)
    for x in [1.181,1.737,3.246]:
        kettle(x,7.224,.88)
    for j in range(2):steamer(4.971+j*.473,7.204,.88,3+j)
    for i in range(3):
        for j in range(3):bowl(5.983+i*.291,7.175,.88+j*.044)
    for i in range(3):
        x=2.182+i*.304
        rounded(x,7.251,.91,.284,.417,.06,.019,steel)
        rounded(x,7.251,.941,.248,.379,.006,.021,black)
        cyl(x,7.234,.953,.086,.035,glasssteel)
        rod((x,7.161,.958),(x,6.907,1.196),.012,steel)
        rod((x,6.971,1.133),(x,6.863,1.233),.016,oak)
    for j in range(3):
        x=3.739+j*.346
        rounded(x,7.256,.933,.321,.481,.106,.024,steel)
        rounded(x,7.256,.987,.279,.436,.007,.015,[scallion,paper,toast][j])
    box(2.45,7.141,2.387,4.257,.96,.566,glasssteel)
    box(2.45,7.087,2.091,4.442,1.115,.112,steel)
    box(2.45,7.189,2.945,1.854,.689,.611,steel)
    for i in range(51):box(.521+.076*i,6.653,2.375,.032,.013,.33,gun)
    box(2.45,6.721,2.031,3.97,.061,.011,light)
    rod((.589,7.433,1.877),(4.189,7.433,1.877),.013,steel)
    for j in range(8):
        x=1.025+j*.383
        rod((x,7.433,1.877),(x,7.414,1.485),.009,steel)
        turn(x,7.401,1.384,[(.029,0),(.069,.023),(.069,.064),(.06,.069),(.05,.027)],steel,10)
        rod((x,7.414,1.484),(x,7.414,1.43),.009,steel)
    for j in range(2):
        z=1.523+j*.446
        box(5.948,7.421,z,2.209,.368,.029,steel)
        for i in range(6):
            for h in range(3):bowl(5.147+i*.309,7.391,z+.015+h*.046,False,14)
    flush('Hood stockpots baskets and mise en place')
    for side in [-1,1]:
        module('2'+str(1 if side<0 else 2)+' Dining')
        x=1.325 if side<0 else 6.675
        booth(2.628,3.334,side)
        for j in range(2):
            y=1.752+j*1.756
            table(x,y,side)
            condiments(x+.147*side,y+.293,.747)
            rounded(x-.193*side,y+.275,.803,.152,.146,.112,.016,grain)
            box(x-.193*side,y+.275,.872,.12,.017,.04,paper)
            if (side<0 and j==0) or (side>0 and j==1):
                bowl(x,y-.028,.747,j==0)
                for k in range(2):
                    rod((x-.102,y-.232-k*.019,.753),(x+.126,y-.191-k*.022,.753),.0048,grain)
                for k in range(7):
                    cyl(x+R(-.248,.052),y+R(-.219,-.161),.7474,R(.002,.007),.00074,umber,6)
            else:
                scuff(x+.157*side,y-.109,.747,.048)
                cup(x-.174*side,y-.142,.747)
            # Enamel wall panels and warm wood rails.
            u=.138 if side<0 else 7.862
            box(u,y,2.024,.054,1.385,1.296,grain)
            box(u-.029*side,y,2.024,.013,1.271,1.181,linen)
            for k in range(11):
                v=y+(k-5)*.106
                h=.71+.224*cos(k*.619+j*3.4)
                box(u-.037*side,v,1.572+h/2,.008,.044,h,chili if k%3==1 else cement)
        flush('Booth tables and condiments')
    module('31 Window screens')
    for x in [1.448,6.542]:
        slab(x,.574,1.923,.367,.721,oak,grain)
        for t in range(9):
            u=x-.821+t*.202
            box(u,.543,1.202,.033,.05,.963,oak)
            if t%2==0:
                cyl(u,.504,.859,.082,.276,petrol,14)
                cyl(u,.504,1.01,.086,.025,honey,14)
                for k in range(2):cyl(u,.504,.817+.091*k,.084,.024,paper,14)
        box(x,.543,1.692,1.688,.069,.038,oak)
    flush('Lattice')
    module('41 Lanterns')
    for x in [1.315,6.685]:
        for y in [1.75,3.483]:shade(x,y,2.095,.96)
    for x in [2.679,4.,5.321]:shade(x,2.236,2.715,.797)
    flush('Lanterns')
noodle()
