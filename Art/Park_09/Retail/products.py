"""Pattern pieces, fold lines, racks, abstract display forms, and field equipment."""
def jacket(fabric,worn=False,long=False):
    # Origin is on the floor. Shoulder seam is 146 cm above an individual plinth.
    trim=coal if sport else fabric
    depth=.125 if worn else .052
    cuff=.106 if sport else .087
    bottom=.918 if sport else (.706 if long else .948)
    rows=[(bottom,.239,depth+.02),(bottom+.031,.238,depth+.016),(.984,.216,depth+.014),(1.119,.18 if worn else .194,depth-.004),(1.273,.209,depth+.012),(1.395,.221,depth+.006),(1.45,.212,depth-.013),(1.491,.084,depth*.56)]
    rings=[[(x,y,z+.006*sin(x*30+.23*j)) for x,y,z in oval(0,0,z,w,d,20,.008,1+j*.22)] for j,(z,w,d) in enumerate(rows)]
    loft(rings,fabric)
    rod(rings[1],.0036,trim,4,True)
    for side in (-1,1):
        x=.317 if worn else .276
        offset=-.077 if worn else -.009
        ys=offset*(1.8 if side>0 else .39)
        sleeves=[(x,ys,.905,.052,.049),(x,ys,.953,.057,.053),(x-.003,ys*.7,1.068,.071,.06),(.276,ys*.39,1.167,.069,.055),(.258,.004,1.263,.077,.063),(.218,0,1.394,.081,.068),(.2,0,1.45,.053,.046)]
        loft([oval(side*u,v,z,a,d if worn else d*.65,10,.004,i*.5) for i,(u,v,z,a,d) in enumerate(sleeves)],fabric)
        loft([oval(side*x,ys,z,.056,.052 if worn else .038,10) for z in (.898,.933)],coal if sport else trim)
        if worn:
            body([(side*x,ys-.022,.759,.021,.022),(side*x,ys-.02,.807,.039,.026),(side*x,ys,.88,.024,.024),(side*x,ys,.92,.03,.026)],figure,10)
        if not sport:
            # Separate collar/lapel planes and welt pockets.
            pts=[(side*a,-depth-d,z) for a,d,z in [(.103,-.046,1.491),(.154,-.013,1.405),(.101,.011,1.398),(.129,.008,1.364),(.013,.021,1.182)]]
            add(pts,[(0,1,2),(2,3,4),(2,4,0)],fabric if fabric!=plum else hide2)
            rod(pts,.003,trim,5,True)
            rod([(side*.085,-depth-.02,1.022),(side*.166,-depth+.02,1.02)],.007,trim,5)
        else:
            rod([(side*.094,-depth-.015,.981),(side*.133,-depth+.014,1.091)],.006,coal,5)
            box(side*.129,-depth+.009,1.084,.009,.009,.037,grass)
    if sport:
        neck=depth*.72
        body([(0,0,1.445,.118,neck),(0,0,1.529,.101,neck),(0,0,1.541,.098,neck*.91)],fabric,12)
        rod([(0,-d-.012,z) for z,w,d in rows]+[(0,-neck-.002,1.529)],.006,coal,5)
        box(0,-neck-.014,1.476,.014,.011,.048,grass)
        box(.106,-depth-.005,1.317,.046,.006,.009,grass)
        if worn:
            for i in range(3):
                rod(oval(0,0,1.162+i*.068,.188+i*.009,depth+i*.005,18),.003,fabric,4,True)
    else:
        rod([(.01,-d-.01,z) for z,w,d in rows[:4]],.004,trim,5)
        for z in (1.144,1.063,.993):
            plate(.024,-depth-.018,z,.008,.006,brass)
    if not worn:
        rod([(-.205,0,1.43),(0,0,1.501),(.205,0,1.43)],.009,oak,6)
        rod([(0,0,1.48),(0,0,1.558),(.03,0,1.571),(.03,0,1.6),(0,0,1.624),(-.027,0,1.612),(-.027,0,1.587)],.0035,fixture,5)
    if worn or fabric==clothset[1]:
        rod([(-.034,-depth,1.442),(-.076,-depth-.046,1.304)],.0015,hide3,4)
        box(-.076,-depth-.046,1.274,.047,.005,.073,tag)
        box(-.076,-depth-.05,1.281,.032,.003,.042,snow)
def shoe(x,y,z,m):
    for dz,w,d,dy,mb in ((.016,.063,.145,0,rubber),(.038,.062,.144,0,m)):
        loft([oval(x,y+dy,z+dz+off,w,d,12) for off in (-.014,.014)],mb)
    body([(x,y,z+.047,.06,.141),(x,y+.003,z+.073,.059,.127),(x,y+.045,z+.101,.054,.087),(x,y+.068,z+.164,.053,.062)],m,12)
    if sport:
        for i in range(4):
            rod([(x-.032,y-.059+i*.017,z+.091+.008*i),(x+.032,y-.059+i*.017,z+.091+.008*i)],.003,ivory,5)
        for k in range(3):box(x,y-.085+k*.063,z+.004,.089,.031,.008,rubber)
        box(x,y+.127,z+.156,.022,.01,.054,grass)
def form(fabric,index):
    trousers=(sport or index%2==0)
    pants=coal if sport else (denim if index==0 else plum)
    for side in (-1,1):
        x=side*(.124 if index!=1 else .152)
        off=.054*side
        shoe(x,off-.063,0,coal if not sport else fawn)
        leg=[(x,off,.139,.06,.071),(x,off,.213,.08,.079),(x,off,.38,.082,.088),(.97*x,off*.5,.499,.072,.079),(.83*x,0,.745,.094,.098),(.096*side,0,.936,.105,.118),(.088*side,0,1.028,.1,.109)]
        body(leg,pants,12)
    if not trousers:
        loft([oval(0,0,z,w,d,28,.011,i*.32) for i,(z,w,d) in enumerate([(.354,.346,.198),(.394,.34,.191),(.571,.286,.173),(.814,.231,.14),(1,.188,.105)])],ivory)
    jacket(fabric,True,index==1)
    body([(0,0,1.455,.047,.057),(0,0,1.586,.052,.049),(0,-.022,1.59,.052,.056),(0,-.015,1.638,.078,.087),(0,.004,1.746,.084,.096),(0,.01,1.794,.05,.063),(0,.01,1.806,.021,.031)],figure,16)
    if sport:
        body([(0,0,1.709,.094,.109),(0,0,1.769,.09,.105),(0,0,1.805,.068,.081),(0,0,1.825,.025,.027)],coal,16)
        loft([oval(0,-.105,z,.081,.07) for z in (1.708,1.715)],coal)
    else:
        loft([oval(0,0,z,.184,.132,18) for z in (1.102,1.134)],hide2)
        box(0,-.138,1.119,.047,.013,.036,brass,.003)
    return mesh('Display form '+str(index+1))
def folded(m):
    box(0,0,.037,.339,.274,.074,m,.026)
    box(0,-.035,.068,.285,.206,.018,m,.007)
    rod(oval(0,.035,.084,.067,.038,12),.006,m,5,True)
    box(.085,-.137,.032,.018,.007,.037,tag)
    return mesh('Fold '+m.name)
def pack(m):
    body([(0,0,0,.127,.098),(0,0,.041,.169,.123),(0,0,.2,.183,.137),(0,0,.403,.159,.113),(0,0,.512,.141,.097),(0,0,.536,.105,.082)],m,14)
    box(0,-.111,.174,.239,.102,.245,coal,.044)
    box(0,-.134,.186,.222,.066,.17,m,.028)
    rod([(-.083,-.172,.212),(.082,-.172,.212)],.003,iron,5)
    box(.074,-.176,.196,.009,.009,.039,grass)
    for side in (-1,1):
        rod([(side*.122,-.077,.117),(side*.151,-.081,.271),(side*.113,-.082,.452)],.013,coal,6)
        rod([(side*.081,.08,.043),(side*.117,.159,.245),(side*.085,.121,.44),(side*.056,.058,.505)],.023,coal,6)
        box(side*.144,-.089,.286,.036,.024,.031,iron,.005,n=1)
    box(0,-.03,.456,.315,.222,.101,m,.044)
    rod([(-.042,0,.513),(-.042,0,.566),(.042,0,.566),(.042,0,.513)],.009,coal,6)
    pictogram(0,-.145,.454,.134,grass)
    return mesh('Trek pack '+m.name)
def rolled(m):
    roll(0,0,.115,.115,.386,m)
    for t in (-1,1):
        roll(t*.116,0,.115,.118,.024,coal)
        box(t*.116,-.119,.118,.028,.011,.044,iron)
    box(.016,-.116,.13,.051,.007,.02,tag)
    return mesh('Roll '+m.name)
hanging=[];stacks=[];packs=[];mats=[]
for i,m in enumerate(clothset):
    jacket(m,False,i%2==1)
    hanging.append(mesh('Hanger '+m.name))
    stacks.append(folded(m))
    if sport:
        packs.append(pack(m))
        mats.append(rolled(m))
mannequins=[form(clothset[i],j) for j,i in enumerate((1,4,0))]
def put(items,j,x,y,z,turn=0,k=1):
    me=items[j%len(items)]
    return obj(me.name.removeprefix(shop+" "),me,(x,y,z),turn,k)
