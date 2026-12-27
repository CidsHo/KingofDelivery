"""Map placement. Keep asset construction separate from district placement."""
roadZ=-.006
choices=[(0,0),(1,1),(2,4),(0,2),(3,5),(1,7),(2,0),(0,3)]
roads=[(-67,[(-129,1),(-116,-1),(99,1),(108,1),(131,-1)]),
       (61,[(-129,-1),(-119,-1),(-69,1),(-36,-1),(-28,-1),(6,1),(35,-1),(44,-1),(100,1),(132,-1)])]
def vehicle(x,y,yaw,lane):
    i=len(rows)
    typ,c=choices[(5*i+2)%len(choices)]
    if i in (1,8,19,27):add('V%02d'%i,'Closed lorry',x,y,roadZ,yaw,lane,truck)
    else:add('V%02d'%i,['Saloon','Compact','Estate','Van'][typ]+' '+str(c),x,y,roadZ,yaw,lane,lambda:car(typ,c))
for y,lineup in roads:
    for x,sg in lineup:vehicle(x,y+sg*5.263,180 if sg==1 else 0,'11 South traffic' if y<0 else '12 North traffic')
for x in [-92,76]:
    for j,y in enumerate([-98,-89,-43,-15,17,26,86,95]):
        sg=1 if j%3 else -1
        vehicle(x+sg*5.283,-95.4 if x==76 and j==0 else y,90 if sg==1 else -90,'13 West traffic' if x<0 else '14 East traffic')
def pick(index,asset,x,y,yaw,fn):
    num=len(rows)
    add('P%02d-%02d'%(index,num),asset,x,y,0,yaw,'2%02d '%index+zones[index-1],fn)
zones=['Cycle stands C','Delivery pickup B','Lunch benches','Terrace B','Parcel pickup A','West alley','East rest',
    'Roadworks','Unloading','Recycling','Office cycle stands','Repairs','Court','North seating','Housing']
def cycles(n,x,y,count,spacing):
    for j in range(count):
        u=x+(j-(count-1)*.5)*spacing
        if j%3==1:pick(n,'Scooter',u,y,90,lambda:scooter(paint[5],False))
        elif j%3==2:pick(n,'Yellow bicycle',u,y,90,lambda:bicycle(amber))
        else:pick(n,'Teal bicycle',u,y,90,lambda:bicycle(jade))
cycles(1,-55,11.8,6,.823)
cycles(11,101,49,5,.88)
cycles(15,20,85,3,.839)
for j in range(2):
    m=[jade,amber][j]
    pick(2,'Delivery scooter '+str(j),34.03+j*.821,11.764,90,lambda:scooter(m,True))
pick(2,'Pickup locker',36.764,12.466,0,booth)
pick(5,'Pickup locker',-4.639,.138,0,booth)
pick(5,'Delivery scooter 1',-2.842,-.44,90,lambda:scooter(amber,True))
for i in range(2):pick(3,'Slatted bench',-62+(i-.5)*2.397,46.535,180,bench)
pick(4,'Sunshade',31,47.3,0,umbrella)
pick(6,'Sorting bins',-45,-12.8,90,recycle)
pick(7,'Sunshade',24,-28.4,0,umbrella)
pick(8,'Maintenance',48.983,36.646,0,repair)
pick(8,'Safety posts',49,38.132,0,bollards)
pick(9,'Open lorry',55,42.427,0,lambda:truck(True))
pick(9,'Delivery trolley',53.882,44.321,0,trolley)
pick(10,'Sorting bins',64.46,-30,90,recycle)
pick(12,'Maintenance',-112,-35,0,repair)
pick(13,'Sunshade',-111,23,0,umbrella)
pick(14,'Slatted bench',15.262,72.197,0,bench)
