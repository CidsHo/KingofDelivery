"""Park local civil minutes. Authoritative daytime shifts in Trading.csv."""
def minute(t):
 h,m=map(int,t.split(':'));assert 0<=h<24 and 0<=m<60
 return 60*h+m
def timetable(row):
 a=minute(row['open']);z=minute(row['close'])
 assert 15<a<z-20 and z+5<1440, row
 def span(i,j):return [(0,0.),(i,1.),(j,0.),(1440,0.)]
 return {
 'Admit':span(a,z),'Task':span(a-15,z+5),'Sign':span(a,z),
 'Outside':span(a+2,z-5),'Last':span(z-12,z),
 'Shutter':[(0,1.),(a-4,1.),(a-2,0.),(z,0.),(z+2,1.),(1440,1.)],
 'Plate':[(0,1.),(a-4,0.),(z+2,1.),(1440,1.)]}
def value(track,t,linear=False):
 for (p,u),(q,v) in zip(track,track[1:]):
  if p<=t<q:return u+(v-u)*(t-p)/(q-p) if linear else u
 return track[-1][1]
def lighting(row,which,day,night):
 t=timetable(row)[which];sun=[(0,1.),(325,1.),(460,0.),(1000,0.),(1160,1.),(1440,1.)]
 points=sorted(set([i for i,_ in t+sun]+[t[1][0]-.25,t[2][0]-.25]))
 return [(i,value(t,i)*(day+(night-day)*value(sun,i,True))) for i in points]
