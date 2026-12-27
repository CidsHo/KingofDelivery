site=path.parents[1]/'Park_04'/'Site'
grid={'__file__':str(site/'blocks.py'),'__name__':'grid'}
exec(compile((site/'blocks.py').read_text(),str(site/'blocks.py'),'exec'),grid)
grid['verify']()
rows=[row for row in csv.DictReader((site/'Lots.csv').open(encoding='utf-8-sig')) if row['Use']=='shop']
assert len(rows)==15
def write(name,header,rows):
    with (path/name).open('w',encoding='utf-8',newline='') as f:
        wr=csv.writer(f,lineterminator='\n');wr.writerow(header.split());wr.writerows(rows)
def fixed(name):return finish(key+' '+name)
def camera(name,p,t,lens,shift=0):
    dat=b.data.cameras.new(key+' '+name)
    dat.lens=lens;dat.clip_start=.035;dat.clip_end=430;dat.shift_y=shift;dat.display_size=.21
    cam=obj(key+' '+name,dat,p)
    cam.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler()
    cameras.append([key,cam.name,*turn(*p[:2]),p[2],*turn(*t[:2]),t[2],lens,shift])
    return cam
def shell():
    # All opaque facades are INSIDE the lot line. Only the entry shade is allowed to project.
    box(0,depth/2,-.051,width,depth,.086,slate)
    box(0,depth/2,-.01,width-.018,depth-.015,.02,cement if k%2 else tile)
    for x in [i for i in range(1,int(width))]:box(x-width/2,depth/2,.0004,.006,depth-.024,.001,slate)
    for j in range(1,int(depth)):box(0,j,.0005,width-.028,.005,.001,slate)
    for side in (-1,1):
        box(side*(width/2-.113),depth/2,1.99,.21,depth,3.98,wall)
        box(side*(width/2-.219),depth/2,.063,.022,depth,.126,iron)
    box(0,depth-.102,1.997,width,.203,3.994,wall)
    box(0,depth/2,4.122,width-.024,depth-.024,.377,slate if family=='bike' else plaster)
    fixed('Ground shell')
    for sign in (-1,1):
        x=sign*(width/2-.167)
        box(x,.164,2.18,.334,.328,4.36,skin)
        box(sign*1.262,.215,1.56,.104,.36,3.12,frame)
        box(sign*1.245,.029,1.56,.019,.017,3.12,led)
        span=width/2-1.626
        nx=max(1,round(span/2.423))
        for i in range(nx):
            xx=sign*(1.312+span*(i+.5)/nx)
            box(xx,.164,1.598,span/nx,.018,2.889,glass)
            box(xx,.165,.151,span/nx,.242,.302,skin)
            box(xx,.123,2.668,span/nx,.093,.066,frame)
            box(xx+sign*(span/nx/2-.031),.164,1.562,.076,.281,3.124,frame)
            box(xx,.126,1.089,.313,.018,.018,snow)
            if (k+i)%3==0:
                box(xx,.149,2.875,span/nx-.108,.026,.342,accent)
    box(0,.191,3.734,width-.38,.292,1.228,skin)
    box(0,.388,3.506,2.65,.143,.772,nut)
    box(0,.034,3.769,min(width-.671,5.56+1.027*(k%3)),.052,.981,accent)
    for x in (-2.32,2.32):
        for i in range(3):
            box(x+i*.074,.006,3.747,.02,.007,.509-.142*i,brass if k%2 else logo)
    box(0,.159,3.164,width-.146,.269,.088,frame)
    # Cantilever and edge return. The sidewalk remains clear below 3.12 m.
    extent=(.89,1.045,.691)[k%3]
    box(0,-extent/2+.013,3.235,width-.028,extent+.027,.111,frame)
    box(0,-extent+.014,3.247,width-.044,.047,.147,accent)
    box(0,-extent+.05,3.173,width-.123,.032,.021,exitlamp)
    for i in range(int(width/3)):
        x=-width/2+1.46+i*3
        box(x,-.401,3.153,.081,.801,.093,frame)
        box(x,-.398,3.101,.066,.428,.018,logo)
    fixed('Threshold')
    for i in range(26):
        o=place(slat,0,.301)
        o.name=key+' shutter '+str(i).zfill(2)
        drive(o,'location',key+'Closed',f'min({3.18+i*.012:.4f},{3.18+i*.12:.4f}-3.12*x)',2)
    section(key+' Text')
    meshlabel(key,'zh',(0,.003,3.956),.348)
    meshlabel(key,'en',(0,.003,3.563),.171)
    section(key+' Envelope')
    # Recessed windows on all elevations, with independent lit and sleeping panes.
    box(0,depth/2,(h+4.215)/2,width-.484,depth-.484,h-4.215,skin)
    for face,(x,y,a,w) in enumerate(((0,0,0,width),(width/2,depth/2,90,depth),(0,depth,180,width),(-width/2,depth/2,-90,depth))):
        box(0,.138,4.36,w,.274,.26,skin)
        count=max(3,round((w-.53)/(1.957+.226*(k%3))))
        pitch=(w-.53)/count
        for level in range(1,storeys):
            z=4.45+(level-1)*3.65
            box(0,.165,z+.211,w,.324,.449,skin)
            box(0,.145,z+3.264,w,.28,.864,skin)
            for i in range(count):
                u=(i+.5-count/2)*pitch
                m=rng.choice((goldlit,goldlit,upper,upper,coollit,upper))
                box(u,.199,z+1.632,pitch-.069,.069,2.423,m)
                box(u,.136,z+2.196,pitch,.094,.049,frame)
                box(u+pitch*.187,.139,z+1.607,.043,.092,2.369,frame)
                if i%3==k%3:
                    box(u,.122,z+.612,pitch-.071,.125,.369,frame)
                if (level+i+k)%4==0:
                    box(u,.086,z+2.467,pitch-.077,.165,.557,skin)
            for i in range(count+1):
                thick=((i+k)%3==0)
                box((i-count/2)*pitch,.113,z+1.613,.186 if thick else .089,.222,2.455,skin if thick else frame)
            for side in (-1,1):box(side*(w/2-.14),.135,z+1.616,.28,.26,2.418,skin)
            box(0,.083,z+.432,w,.16,.055,frame)
        finish(key+' Upper '+str(face),(x,y,0),a)
    box(0,depth/2,h+.094,width,depth,.184,slate)
    for x in (-1,1):
        box(x*(width/2-.129),depth/2,h+.307,.241,depth,.434,skin)
        box(0,depth/2+x*(depth/2-.129),h+.307,width-.282,.241,.434,skin)
    for i in range(1,round(width/2)):
        box(-width/2+i*2,depth/2,h+.191,.032,depth-.669,.018,iron)
    box(.553,depth*.63,h+.315,3.605,2.558,.245,cement)
    for i in range(2):
        place(hvac,-.32+i*1.734,depth*.64,h+.438)
        box(1.465-i*.32,depth*.457,h+.343,.295,depth*.155,.314,sat)
    box(1.308,depth*.367,h+.424,1.027,1.122,.526,slate)
    for i in range(6):box(1.308,depth*.367-.564,h+.318+.047*i,.921,.022,.023,iron)
    fixed('Roof')
def sales():
    # Alternate routes turn at the till. The N/E/S/W transform is shared with the QA and plan.
    hand=.919 if k%2 else -.919
    cx=hand-.472
    cy=depth-1.877
    place(checkout,cx,cy)
    box(cx,depth-.251,1.856,3.627,.069,3.276,accent)
    for i in range(10):box(cx-1.655+i*.371,depth-.319,1.782,.027,.07,3.072,nut if k%2 else brass)
    # Sculpted category icon behind the clerk.
    plate(cx,depth-.401,2.223,.639,.078,nut)
    orb(cx,depth-.456,2.223,.565,.019,brass)
    if family=='bike':
        for i in (-1,1):orb(cx+.187*i,depth-.485,2.191,.135,.015,led)
        rod([(cx-.187,depth-.485,2.191),(cx-.04,depth-.485,2.364),(cx+.127,depth-.485,2.364),(cx+.187,depth-.485,2.191)],.018,led)
    elif family in ('flora','market'):
        rod([(cx,depth-.478,1.981),(cx,depth-.482,2.451)],.018,led)
        for i in (-1,1):
            rod([(cx,depth-.482,2.097),(cx+.18*i,depth-.482,2.204),(cx+.245*i,depth-.482,2.376),(cx+.103*i,depth-.482,2.323),(cx,depth-.482,2.097)],.019,led)
    elif family=='books':
        for i in (-1,1):
            rod([(cx,depth-.491,2.009),(cx+.263*i,depth-.491,2.086),(cx+.263*i,depth-.491,2.424),(cx,depth-.491,2.351),(cx,depth-.491,2.009)],.019,led)
    else:
        for i in (-1,0,1):
            x=cx+i*.146
            rod([(x,depth-.49,2.106),(x+.031,depth-.49,2.223),(x-.026,depth-.49,2.342),(x+.002,depth-.49,2.417)],.021,led)
        rod([(cx-.291,depth-.49,2.062),(cx+.291,depth-.49,2.062)],.019,led)
    for side in (-1,1):
        # Back and side-wall runs. Small lots get the same usable centre aisle.
        for i in range(int((width/2-2.872)/1.966)):
            x=side*(3.628+1.96*i)
            if abs(x-cx)<2.781 or (i==0 and side*hand<0):continue
            place(walls[family][i%2],x,depth-.498)
        side_n=int((depth-1.63)/2.074)
        for j in range(side_n):
            y=1.78+j*(depth-2.972)/max(1,side_n-1)
            place(walls[family][j%2],side*(width/2-.506),y,0,-side*90)
    # Window groups and central stock displays are linked meshes.
    nx=max(1,int((width/2-1.586)/2.751))
    ny=max(1,int((depth-2.579)/2.79))
    for side in (-1,1):
        for i in range(nx):
            x=side*(2.534+i*max(0,(width/2-4.553))/max(1,nx-1))
            for j in range(ny):
                y=1.341+j*(depth-4.824)/max(1,ny-1)
                if ny==1:y=1.814
                if family=='coffee' and i==nx-1 and j==0:
                    place(islands['bake'][i%4],x,y)
                else:place(islands[family][(i+j+k+(side==1))%4],x,y,0,(180 if side==1 and j%2 else 0))
    # Keep the longer spans supported between merchandise aisles. Low kick plates show use.
    if nx>=2:
        for sign in (-1,1):
            for j in range(max(1,int(depth/7.6))):
                x=sign*(2.534+.5*(width/2-4.553)/(nx-1))
                y=(depth-2.058)*(j+.5)/max(1,int(depth/7.6))
                box(x,y,1.937,.411,.411,3.874,skin,.012)
                box(x,y,.111,.439,.439,.222,frame,.005)
                box(x,y,2.238,.419,.419,.293,accent)
                box(x,y,2.403,.42,.42,.012,brass)
    # Low stacked baskets or window planters; keep the walking line and the glass clear.
    for sign in (-1,1):
        if family in ('market','home','books'):
            x=1.618*sign
            for i in range(5):
                box(x,.568,.133+i*.051,.379,.291,.261,accent,.016)
                box(x,.568,.249+i*.051,.391,.306,.037,iron,.008)
            box(x,.568,.483,.339,.259,.016,nut)
            for i in range(5):box(x-.124+i*.062,.417,.123,.017,.017,.162,iron)
        else:plant(1.63*sign,.558,.0,1,1.26)
    if family not in ('coffee','books'):
        for sign in (-1,1):
            x=sign*2.524
            for i in (-1,1):cyl(x+i*.534,2.84,3.416,.005,.914,iron,5)
            box(x,2.84,2.735,1.411,.066,.461,accent,.009)
            for i in range(3):
                plate(x+(i-1)*.296,2.801,2.736,.079-.019*abs(i-1),.012,(cream,brass,cream)[i])
            box(x,2.815,2.501,1.309,.02,.014,led)
    if family=='coffee':
        # Working espresso service, burr grinder, cup stacks, pitchers, and two stool ledges.
        side_espresso=1 if hand>0 else -1
        x=side_espresso*3.64
        box(x,depth-1.58,.44,2.325,.793,.88,nut,.022)
        box(x,depth-1.58,.908,2.393,.827,.056,lime,.013)
        box(x,depth-1.53,1.157,.811,.497,.421,iron,.014)
        box(x,depth-1.694,1.308,.891,.286,.159,sat,.011)
        box(x,depth-1.782,.977,.991,.295,.064,sat,.009)
        for j in (-1,1):
            cyl(x+j*.216,depth-1.791,1.19,.068,.147,iron)
            cyl(x+j*.216,depth-1.791,1.067,.051,.108,snow)
            cyl(x+j*.848,depth-1.747,1.036,.071,.199,sat)
        cyl(x+.68,depth-1.52,1.049,.106,.227,iron)
        cyl(x+.68,depth-1.52,1.263,.116,.201,cocoa)
        cyl(x+.68,depth-1.52,1.366,.122,.028,sat)
        for j in range(4):cups(x-.796,depth-1.66,.936+j*.033,cream)
    # A package room door, back stock, low racks and service safety equipment.
    door_side=1 if hand<0 else -1
    x=door_side*3.104
    box(x,depth-.824,1.158,1.157,.088,2.316,skin)
    box(x,depth-.873,1.147,1.022,.035,2.267,nut)
    box(x+.367,depth-.906,1.061,.158,.054,.026,sat)
    for i in range(3):
        box(x+.186,depth-1.157,.182+.368*i,.591,.502,.362,tag)
        box(x+.186,depth-1.157,.366+.368*i,.062,.502,.009,cream)
        box(x+.328,depth-1.413,.189+.368*i,.159,.009,.098,snow)
    x=-door_side*2.79
    cyl(x,depth-1.104,.292,.089,.584,berry)
    cyl(x,depth-1.104,.621,.042,.077,iron)
    box(x,depth-1.196,.346,.114,.013,.136,snow)
    # Suspended rails and ceiling services are grouped with the non-interactive fixtures.
    count=max(2,round(width/4.18))
    for i in range(count):
        x=(i+.5)*width/count-width/2
        box(x,depth/2,3.779,.153,depth-1.141,.159,iron)
        for j in range(max(2,round(depth/3.29))):
            y=(j+.5)*depth/max(2,round(depth/3.29))
            box(x,y,3.697,.124,1.775,.025,led)
    for i in range(5):box(0,depth-.98+i*.091,3.91,2.083,.063,.091,sat)
    fixed('Fixtures')
    # A centre approach stays level. Turn once at the till and face the handoff pad.
    routes[key]={'z':0,'pts':[turn(0,q) for q in (-1,0,cy-1.396)]+[turn(hand,cy-1.396),turn(hand,cy-.947)],'drop':[*turn(hand,cy-.105),.944]}
    return hand
routes={};registry=[];cameras=[];show={}
for k,row in enumerate(rows,1):
    key=row['ID']
    assert key==f'R{k:02}'
    side,family=catalog[k-1]
    storeys=int(row['Floors'])
    x0,y0,x1,y1=[int(row[n])/100 for n in 'Xmin_cm Ymin_cm Xmax_cm Ymax_cm'.split()]
    site_data=next(v for v in grid['lots'] if v[0]==key)
    assert grid['bb'](site_data)==(x0,y0,x1,y1) and storeys==site_data[-1]
    h=4.5+3.65*(storeys-1)
    width,depth=(x1-x0,y1-y0) if side in ('N','S') else (y1-y0,x1-x0)
    angle={'N':180,'S':0,'E':90,'W':-90}[side]
    co,si=round(cos(rad(angle))),round(sin(rad(angle)))
    doorx,doory=(x0+x1)/2+si*depth/2,(y0+y1)/2-co*depth/2
    section(key+' Envelope')
    mount=root
    mount=obj(key+' Datum',None,(doorx,doory,0),angle)
    mount.empty_display_size=.17
    mount['Store']=key
    accent=accents[k-1]
    frame=(iron,bronze,slate)[k%3]
    skin=(terracotta,plaster,cement,lime,slate)[(k-1)%5]
    wall=plaster if family not in ('bike','books') else lime
    shell()
    section(key+' Shop')
    hand=sales()
    section(key+' Lighting')
    watt=width*depth*4.12
    tone=(1,.799,.558) if family in ('coffee','bake','home') else (1,.94,.848)
    for sign in (-1,1):
        for i,y in enumerate((.261,.739)):
            x=width*sign*.237
            light(key+' Ceiling',(x,depth*y,3.622),(x,depth*y,0),round(watt),width*.293,tone,'Interior',depth*.249)
    light(key+' Valance',(0,-.498,3.08),(0,-.991,1.513),47,2.238,(1,.77,.54),'Sign',.141)
    section(key+' Cameras')
    cam=camera('Aisle',(-.126,1.027,1.53),(.569,6.436,1.454),17.18,.017)
    camera('Counter',(0,depth-5.034,1.53),(hand*.55,depth-1.11,1.248),21.1,.012)
    camera('Facade',(.24,-5.064,1.53),(0,0,1.738),18.5,.092)
    if k==1:s.camera=cam
    show.setdefault(family,cam.name)
    registry.append([key,family,strings[key]['Fascia']['zh'],side,width,depth,storeys,round(h,3),doorx,doory,angle,*routes[key]['drop'],key+'Closed'])
mount=root
write('Stores.csv','store kind display bearing width_m depth_m floors roof_m entry_x_m entry_y_m yaw_deg drop_x_m drop_y_m drop_z_m closed',registry)
write('Cameras.csv','store camera x_m y_m z_m aim_x_m aim_y_m aim_z_m lens_mm shift_y',cameras)
(path/'Routes.json').write_text(json.dumps(routes,indent=1)+'\n')
(path/'Shots.json').write_text(json.dumps(show,indent=1)+'\n')
b.context.view_layer.update()
b.ops.file.pack_all()
b.ops.wm.save_as_mainfile(filepath=str(path/'Row.blend'),compress=True)
print('P10',len(s.objects),len(b.data.lights),sum(len(m.loop_triangles) for m in b.data.meshes if m.users),sum(len(o.data.loop_triangles) for o in s.objects if o.type=='MESH'),flush=True)
