"""Linked merchandise pods, wall fixtures, till and services."""
def vase(x,y,z,m,r=.074,h=.195,n=8):
    loft([[(x+r*j*cos(2*pi*i/n),y+r*j*sin(2*pi*i/n),z+f*h) for i in range(n)]
          for j,f in ((.7,0),(1,.28),(.926,.69),(.55,.89),(.58,1))],m)
def plant(x,y,z,j,scale=1):
    r=.114*scale
    cyl(x,y,z+.106*scale,r,.212*scale,(clay,glaze,terracotta)[j%3],8)
    cyl(x,y,z+.203*scale,r*1.044,.026*scale,nut,8)
    for i in range(7):
        a=2*pi*i/7+j
        h=r*(4.1+sin(a*4))
        u,v=cos(a),sin(a)
        def p(a,b,c):return (x+r*(a*u-b*v),y+r*(a*v+b*u),z+c*h)
        add([(x,y,z+1.805*r),p(.89,.49,.827),p(1.446,0,1),p(.89,-.49,.827),p(.91,0,.906)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],(leaf,basil,moss)[i%3])
    if j%2==0:
        rod([(x,y,z+.19*scale),(x,y,z+.594*scale)],.005*scale,basil,4)
        ell(x,y,z+.592*scale,.092*scale,.096*scale,.071*scale,flower if j%4==0 else sunny,6)
def cups(x,y,z,m):
    cyl(x,y,z+.067,.044,.134,m,10)
    cyl(x,y,z+.138,.047,.017,iron,10)
    cyl(x,y,z+.065,.047,.061,tag,10)
def books(x,y,z,n,j):
    for i in range(n):
        h=.203+.075*((i+j*3)%5)/4
        m=(basil,wine,blue,cream,sky,clay,snow)[(i+3*j)%7]
        xx=x+.058*i
        box(xx,y,z+h/2,.055,.164,h,m)
        box(xx,y-.083,z+h*.75,.041,.005,.016,snow)
def crate(x,y,z,flavor,j):
    box(x,y,z+.025,.785,.408,.05,nut)
    for side in (-1,1):
        box(x,y+side*.2,z+.067,.774,.016,.105,oak)
        box(x+side*.382,y,z+.067,.016,.39,.104,oak)
    for ux in range(5):
        for uy in range(2):
            xx=x+(ux-2)*.144;yy=y+(uy-.5)*.174
            if flavor=='market':
                ell(xx,yy,z+.121,.068,.072,.071,(berry,leaf,sunny,basil)[j%4],6)
            else:ell(xx,yy,z+.105,.055,.084,.054,(gold,tag,cocoa)[j%3],6)
    box(x,y-.211,z+.098,.105,.011,.061,snow)
def bike(x,y,z,m):
    for t in (-1,1):
        xx=x+t*.526
        points=[(xx+.314*cos(a*pi/10),y,z+.338+.314*sin(a*pi/10)) for a in range(20)]
        rod(points,.024,rubber,5,True)
        for i in range(4):rod([points[i*2],points[i*2+10]],.003,sat,3)
        rod([(xx,y-.051,z+.338),(xx,y+.058,z+.338)],.022,iron,8)
    def tube(a,b,material=m,r=.018):
        rod([(x+u,y,z+v) for u,v in (a,b)],r,material,6)
    hub=(-.526,.338);pedal=(-.091,.323);neck=(-.182,.763);fork=(.369,.758)
    for a,b in ((hub,pedal),(hub,neck),(pedal,neck),(neck,fork),(pedal,fork),(fork,(.526,.338))):
        tube(a,b)
    tube(neck,(-.217,.912),iron,.014)
    box(x-.222,y,z+.918,.227,.131,.032,rubber,.015)
    tube(fork,(.332,.944),iron,.016)
    rod([(x+.29,y-.246,z+.91),(x+.332,y-.139,z+.944),(x+.332,y+.139,z+.944),(x+.29,y+.246,z+.91)],.015,rubber,6)
    rod([(x-.091,y-.056,z+.323),(x-.091,y+.051,z+.323)],.067,iron,10)
    box(x-.091,y,z+.178,.13,.363,.021,black)
    tube(pedal,(-.091,.178),sat,.013)
    box(x,y,z+.015,.737,.528,.03,iron)
def island(kind,j):
    m=(sky,wine,basil,clay)[j]
    if kind=='coffee':
        cyl(0,0,.02,.238,.04,iron,12)
        cyl(0,0,.376,.032,.69,sat,8)
        cyl(0,0,.742,.423,.055,oak,24)
        cups(-.148,.066,.77,snow)
        if j%2==0:
            box(.118,-.062,.774,.193,.112,.008,blue,0,-13)
            box(.12,-.062,.78,.168,.106,.009,snow,0,-13)
        for t in (-1,1):
            x=t*(.684+j*.012)
            for u in (-1,1):
                for v in (-1,1):cyl(x+u*.156,v*.148,.232,.018,.464,nut,6)
            box(x,0,.465,.42,.414,.054,hide,.022)
            box(x+t*.196,0,.665,.035,.411,.334,oak,.016)
    else:
        height=.241 if kind=='bike' else .754
        box(0,0,height/2,1.71,.879,height,nut if j%2 else oak,.009)
        box(0,0,height+.008,1.762,.916,.042,cream if kind!='bike' else iron,.009)
        z=height+.029
        if kind=='bike':bike(0,0,z,(red,sky,moss,clay)[j])
        if kind=='books':
            for t in (-1,1):
                for u in (-1,1):
                    for i in range((j+int(t+u))%3+3):
                        x,y=.449*t,.218*u
                        box(x,y,z+.016+i*.034,.474,.315,.032,snow)
                        box(x,y,z+.032+i*.034,.49,.319,.006,(m,blue,wine)[(i+j)%3])
                        box(x,y-.148,z+.019+i*.034,.488,.033,.029,m)
        if kind=='flora':
            for i in range(5):
                for u in (-1,1):plant((i-2)*.322,.198*u,z,j+i+int(u),.78+.29*((i+u+j)%3))
        if kind=='home':
            for i in range(6):
                for u in (-1,1):
                    vase((i-2.5)*.277,.205*u,z,(glaze,clay,snow,basil)[(i+j)%4],.103,.223+.063*((i+j)%3))
        if kind in ('market','bake'):
            for t in (-1,1):
                for u in (-1,1):crate(.421*t,.216*u,z,kind,int(j+(t+1)/2+u+1))
            if kind=='bake':
                for x in (-.818,.818):
                    for y in (-.417,.417):cyl(x,y,z+.215,.011,.43,brass,6)
                box(0,0,z+.427,1.692,.85,.012,glass)
                box(0,0,z+.443,1.691,.023,.015,brass)
    return mesh(kind+' island '+str(j))
def shelf(kind,j):
    box(0,.207,1.33,1.867,.046,2.66,nut if kind in ('coffee','books') else oak)
    for t in (-1,1):box(t*.90,0,1.327,.049,.487,2.654,iron)
    for row in range(5):
        z=.196+.588*row
        box(0,0,z,1.826,.465,.042,cream)
        box(0,-.231,z-.013,1.753,.012,.022,brass)
        if row==4:break
        z+=.021
        if kind=='flora':
            for i in range(4):plant((i-1.5)*.434,-.032,z,i+row+j,.803)
        elif kind=='books':
            for t in (-1,1):books(t*.429-.335,-.032,z,12,row*3+j+int(t))
        elif kind in ('home','coffee'):
            for i in range(7):
                vase((i-3)*.244,-.058,z,(glaze,clay,snow,sky,blue,terracotta)[(i+j+row)%6],.096,.209+.072*((i+j+row)%3))
        else:
            for i in range(7):
                c=(clay,wine,blue,basil,snow)[(row+i+j)%5]
                h=.198+.038*((row+i+j)%3)
                x=(i-3)*.243
                box(x,-.034,z+h/2,.212,.253,h,c)
                box(x,-.166,z+h*.62,.139,.01,.05,tag)
                box(x,-.162,z+h-.034,.219,.015,.028,cream)
        if row in (1,3):box(0,-.24,z-.047,1.707,.017,.012,led)
    return mesh(kind+' rack '+str(j))
def register():
    box(0,0,.447,3.12,.794,.894,oak,.013)
    box(0,0,.908,3.241,.866,.064,lime,.012)
    for i in range(28):box(-1.478+i*.109,-.406,.48,.046,.037,.72,nut)
    box(0,-.429,.844,3.037,.012,.024,led)
    box(-.323,.084,.964,.248,.199,.048,iron,.004)
    cyl(-.323,.106,1.087,.033,.219,sat,8)
    box(-.323,.082,1.24,.458,.042,.271,iron,.007)
    box(-.323,.105,1.24,.433,.008,.238,upper)
    box(-.585,-.203,.974,.132,.159,.068,iron,.009,11)
    for i in range(3):box(.048,.184,.943+i*.006,.241,.195,.005,snow,0,i*11)
    box(.073,.182,.962,.013,.13,.008,blue,0,-22)
    cups(-1.321,.12,.94,cream)
    plant(1.311,.061,.94,0,.872)
    # Padded delivery landing, 52 cm by 40 cm.
    box(.472,-.105,.942,.524,.408,.004,hide2)
    for t in (-1,1):box(.472+t*.239,-.105,.9445,.006,.354,.0009,clay)
    box(-1.038,.13,1.106,.267,.146,.332,tag)
    rod([(-1.119,.117,1.257),(-1.09,.117,1.34),(-.982,.117,1.34),(-.955,.117,1.257)],.005,hide3,5)
    return mesh('Counter')
def unit():
    box(0,0,.377,1.327,.902,.754,sat,.015)
    box(0,0,.765,1.375,.925,.052,slate)
    for i in (-1,1):
        cyl(.324*i,0,.799,.271,.024,iron,16)
        for j in range(7):box(.324*i,.061*(j-3),.814,.403,.018,.015,sat)
    for j in range(12):box(0,-.46,.106+.046*j,1.172,.019,.018,iron)
    return mesh('Air handler')
types=sorted(set(v[1] for v in catalog))
islands={t:[island(t,j) for j in range(4)] for t in types}
walls={t:[shelf(t,j) for j in range(2)] for t in types}
checkout=register();hvac=unit()
box(0,0,0,2.42,.032,.12,shut)
box(0,-.022,-.038,2.42,.012,.017,bronze)
slat=mesh('Roller blade')
