"""Lobby shell, closed lift bank, furniture and delivery landing."""
def parcel(x,y,z,w=.35,d=.25,h=.233,m=tag):
    box(x,y,z+h/2,w,d,h,m,.004)
    box(x,y,z+h-.001,.059,d+.002,.005,cream)
    box(x,y-d/2-.002,z+h*.65,.059,.006,h*.699,cream)
    box(x+.032,y-.015,z+h+.004,.153,.11,.003,snow,0,4)
    box(x+.082,y-d/2-.006,z+h*.55,.087,.005,.069,snow)
def lifts():
    count=3 if office else 2
    x0=.0 if office else .41
    for j in range(count):
        xx=x0+(j-(count-1)*.5)*2.342
        box(xx,end-.145,1.249,1.809,.211,2.498,frame)
        box(xx,end-.266,1.186,1.647,.136,2.372,black)
        for t in (-1,1):
            box(xx+.385*t,end-.339,1.135,.759,.034,2.27,sat if office else slate)
            box(xx+.769*t,end-.366,1.168,.045,.047,2.336,bronze)
        box(xx,end-.329,2.404,.33,.047,.111,black)
        for t in (-1,1):box(xx+.031*t,end-.356,2.401,.041,.012,.035,opal)
        if j<count-1:
            box(xx+1.171,end-.214,1.157,.148,.089,.385,iron)
            for dz in (-.059,.059):plate(xx+1.171,end-.262,1.157+dz,.032,.018,opal if dz<0 else sat)
        box(xx,end-.372,.007,1.722,.182,.014,iron)
    finish(key+' Locked lift bank')
def mail():
    # Lockers, lower parcel doors and individual mail slots. Local -Y points into the lobby.
    box(0,.083,1.315,3.237,.284,2.63,iron)
    for j in range(7):
        for i in range(9):
            x=(i-4)*.346
            z=.977+j*.202
            box(x,-.069,z,.337,.031,.192,(cement,slate,stone)[(i//3+index)%3])
            box(x,-.09,z+.019,.221,.015,.022,iron)
            box(x-.089,-.093,z-.044,.074,.008,.034,cream)
            if (j*5+i)%17==3:box(x,-.104,z+.031,.15,.066,.019,snow)
    for i in range(6):
        x=(i-2.5)*.518
        box(x,-.067,.482,.502,.046,.699,oak)
        box(x,-.101,.698,.209,.019,.027,bronze)
    box(0,-.079,2.422,3.043,.045,.028,led)
    finish(key+' Mail compartments',(lobby/2-.271,2.892,0),-90)
def lounge():
    # Modular seat cushions, table and a couple of well-thumbed magazines.
    box(0,0,.226,3.432,.904,.452,nut,.052)
    box(0,.386,.634,3.423,.223,.774,hide3,.039)
    for j in (-1,0,1):
        x=j*1.053
        box(x,-.069,.478,1.031,.739,.169,hide,.041,n=2)
        box(x,.237,.747,1.032,.19,.567,hide,.053,n=2)
    for i in (-1,1):box(i*1.646,0,.579,.174,.887,.435,hide2,.037)
    cyl(0,-1.679,.171,.246,.342,brass,16)
    cyl(0,-1.679,.369,.547,.054,lime,28)
    for j in range(3):
        box(.095,-1.667,.403+j*.011,.293,.357,.011,(blue,tag,snow)[j],0,14-j*11)
    cyl(-.257,-1.757,.477,.054,.162,glaze)
    finish(key+' Visitor seating',(lobby/2-.656,4.011,0),-90)
    box(0,0,.006,4.875,3.286,.012,blue)
    for i in (-1,1):box(i*2.319,0,.013,.019,3.073,.002,tag)
    finish(key+' Woven rug',(lobby/2-1.855,4.011,0),-90)
def counter():
    # Clear drop zone centred near the leading edge. A 52 by 40 cm pad accepts both kits.
    w=3.368 if office else 2.616
    desk_y=5.439 if office else 4.102
    drop_x=-2.272 if office else -1.547
    centre=drop_x-.506
    box(centre,desk_y,.457,w,.822,.914,oak if not office else frame,.019)
    box(centre,desk_y,.924,w+.085,.878,.062,lime if office else cream,.009)
    box(centre,desk_y-.422,.475,w-.126,.062,.731,skin)
    for j in range(15):
        x=centre-(w-.28)/2+(w-.28)*j/14
        box(x,desk_y-.462,.475,.022,.028,.676,brass if office else oak)
    box(centre,desk_y-.464,.839,w-.214,.017,.017,led)
    box(drop_x,desk_y-.161,.958,.524,.401,.006,hide2)
    for t in (-1,1):box(drop_x+t*.239,desk_y-.161,.96,.004,.367,.003,clay)
    x=centre-.34
    if office:
        box(x,desk_y+.042,.974,.281,.199,.038,iron,.009)
        cyl(x,desk_y+.042,1.126,.026,.264,iron)
        box(x,desk_y+.013,1.277,.539,.058,.328,black,.012)
        box(x,desk_y+.045,1.277,.517,.017,.291,blue)
        rod([(x,desk_y+.005,1.202),(x,desk_y-.068,1.022),(x+.082,desk_y+.083,.972)],.009,rubber,6)
        box(x-.629,desk_y-.125,.978,.241,.185,.046,sat,.007,-16)
        box(x-.639,desk_y-.134,1.023,.082,.103,.057,black,.011,-16)
        cyl(centre+w*.399,desk_y+.194,1.033,.048,.154,tag,12)
        cyl(centre+w*.399,desk_y+.194,1.119,.051,.025,rubber,12)
    else:
        parcel(x-.299,desk_y+.103,.955,.57,.389,.316)
        parcel(x-.245,desk_y+.132,1.276,.408,.278,.161,snow)
        parcel(x+.191,desk_y+.092,.955,.299,.312,.21)
    for j in range(4):box(x-.003,desk_y-.239,.958+j*.004,.216,.24,.004,snow,0,rng.uniform(-14,12))
    box(x-.008,desk_y-.234,.982,.014,.17,.012,blue,0,23)
    finish(key+' Parcel reception')
    section(key+' Type')
    label_x=centre
    label_y=desk_y-.491
    box(label_x,label_y,.532,1.096,.046,.381,iron,.006)
    finish(key+' Service plate')
    meshlabel(key,'zh',(label_x,label_y-.029,.608),.113,'Service',opal)
    meshlabel(key,'en',(label_x,label_y-.029,.459),.067,'Service',opal)
    target_y=desk_y-.978
    routes[key]={'z':0,'pts':[turn(0,y) for y in (-1,0,target_y)]+[turn(drop_x,target_y)],'drop':[*turn(drop_x,desk_y-.161),.961]}
def interior():
    cen=door*.5
    door_h=3.245 if office else 2.55
    for t in (-1,1):
        x=(lobby/2-.095)*t
        box(x,end/2,pitch/2,.186,end,pitch,skin)
        box(x-.092*t,end/2,.121,.062,end,.242,frame)
        for i in range(1,int(end)):
            box(x-.103*t,i,pitch*.5,.023,.025,pitch-.29,frame)
    box(0,end-.118,pitch/2,lobby-.022,.235,pitch,stone if office else skin)
    box(0,end*.5,pitch-.118,lobby,end,.198,plaster)
    nx=13 if office else 8
    ny=9 if office else 7
    for i in range(nx):
        for j in range(ny):
            box(((i+.5)/nx-.5)*lobby,(j+.5)*end/ny,-.008,lobby/nx-.004,end/ny-.004,.016,tile if office else cement)
    box(0,1.016,.006,door+.208,1.371,.012,slate)
    for j in range(14):
        box(0,.419+j*.09,.012,door+.188,.012,.003,iron)
    for t in (-1,1):
        span=lobby/2-cen
        mid=t*(span*.5+cen)
        box(mid,.121,door_h/2,span,.018,door_h,glass)
        for v in (-1,1):
            box(mid+t*v*(span/2-.042),.137,door_h/2,.084,.178,door_h,frame)
        box(mid,.143,.144,span,.204,.288,frame)
        box(mid,.113,door_h*.5,.056,.151,door_h,frame)
        box(mid,.089,1.142,span-.123,.008,.026,cream)
        box(t*(cen+.143),.076,1.101,.063,.051,.533,sat,.009)
        if not office:
            box(mid,.176,door_h/2,span*.582,.022,door_h*.805,oak)
    box(0,.162,(pitch+door_h)/2,lobby,.321,pitch-door_h,frame)
    projection=1.875 if office else 1.328
    box(0,-projection*.5,door_h+.269,lobby+.223,projection+.241,.185,frame)
    box(0,-projection*.5,door_h+.163,lobby+.218,projection+.238,.033,oak)
    box(0,-projection-.127,door_h+.277,lobby+.1,.035,.412,skin)
    box(0,-projection-.159,door_h+.278,3.342,.039,.4,frame)
    box(0,-projection-.139,door_h+.067,lobby-.18,.022,.011,logo)
    for x in (-1,1):
        box(x*(lobby/2-.638),-projection*.483,door_h+.139,.09,projection*.722,.029,exitlamp)
    for y in (1.705,end-.91):
        box(0,y,pitch-.225,lobby-.562,.016,.047,frame)
        box(0,y,pitch-.259,lobby-.622,.019,.021,led)
    for i in range(4):
        for t in (-1,1):cyl(t*lobby*.26,(i+.56)*end/4,pitch-.239,.084,.047,led,12)
    finish(key+' Lobby')
    section(key+' Type')
    meshlabel(key,'zh',(-.588,-projection-.191,door_h+.272),.184)
    meshlabel(key,'en',(.674,-projection-.191,door_h+.272),.108)
    section(key+' Lobby')
    lifts()
    if office:
        lounge()
        for x in (-1,1):place(pot,x*(lobby/2-.741),end-1.174)
        for i in range(5):
            box(-lobby/2+.202,3.462+.632*i,1.955,.094,.604,2.139,oak if i%2 else frame)
        finish(key+' Reception wall')
    else:
        mail()
        place(pot,lobby/2-.768,end-1.16)
        for i in range(3):
            parcel(-lobby/2+.691,end-1.126,.38*i+.001,.651,.532,.376)
        box(-lobby/2+.261,2.045,.478,.096,.314,.951,frame,.01)
        box(-lobby/2+.332,2.045,.964,.137,.24,.271,iron,.012)
        box(-lobby/2+.409,2.045,.98,.023,.182,.202,blue)
        finish(key+' Parcels and intercom')
    place(pot,-lobby/2+.822,.812)
    counter()
