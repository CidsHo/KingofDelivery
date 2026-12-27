C=collection('Tower')
# Unbroken floor plate. Two aluminium eyebrow ribbons tilt upward around the SW corner.
mirror=[mat('Curtain '+str(i),h,.139,.57,.015,.002) for i,h in enumerate(['546674','687884','3f5362','718390'])]
shade=[mat('Interlayer '+str(i),h,.28,.22,.11,k)for i,(h,k)in enumerate([('817663',.04),('454d51',.02),('c99e69',2.2),('8b9190',.4),('ccbc90',1.4)])]
sp=mat('Argent fins','8f969d',.28,.57)
def side(p,q,bot,top,n):
 a0=V(p);a1=V(q);v=a1-a0;u=V((v.y,-v.x)).normalized()
 for i in range(n):
  x=a0.lerp(a1,i/n);y=a0.lerp(a1,(i+1)/n)
  h=top-bot
  if i%3==0 or not i:finish=pick(shade if rnd()<.49 else mirror)
  plane(finish,x-u*.17,y-u*.17,bot,top)
  plane(pane,x,y,bot,top)
  between(dark,x-u*.018,y-u*.018,top-.382,.14,.741)
  for t in range(4):between(sp,x+u*.063,y+u*.063,top-.128-.157*t,.071,.054)
  between(al,x+u*.06,y+u*.06,bot+.018,.183,.097)
  between(dark,x+u*.026,x+u*.176,(bot+top)/2,.067,h)
  between(al,x+u*.168,x+u*.20,(bot+top)/2,.032,h)
  if i%2==0:between(bronze,x+u*.17,x+u*.242,(bot+top)/2,.046,h-.12)
plan=[(-30.66,-41.45),(-29.45,-42.66),(5.43,-42.66),(6.66,-41.43),(6.66,-6.55),(5.43,-5.34),(-29.43,-5.34),(-30.66,-6.55)]
for z in [10.8,15.6,20.4]+[25.2+i*3.6 for i in range(14)]:
 top=z+(4.8 if z<25 else 3.6)
 for i,p in enumerate(plan):
  if 46<z<47 and i in [1,3]:continue
  side(p,plan[(i+1)%8],z,top,1 if i%2==0 else 21)
done('A • Street curtain and vent ribbons')
# Angular hood: lifted edge, mitred mirrored blades and seam joints. Visible air gap below upper facade.
for wing in [0,1]:
 def pt(u,d,h):return (-30+u,-42-d,h) if not wing else (-30-d,-42+u,h)
 def points(t):
  u=-.34+t*(14.17 if wing==0 else 19.95)
  w=4.14*(1-t)+.64*t
  return (pt(u,.25,10.06),pt(u-3.72*(1-t),w,13.25-3.19*t))
 n=97 if not wing else 135
 for j in range(n):
  a,p=points(j/n);d,q=points((j+1)/n)
  F(copper if j%5 else wood,[a,p,q,d]);rod(bronze,a,p,.021,6)
  if j%12==0:rod(lit,a,p,.016,8)
  aa,pp,qq,dd=[V(z) for z in (a,p,q,d)]
  F(mirror[0],[p,q,(*q[:2],15.69),(*p[:2],15.69)])
  if j%8==0:rod(dark,p,(*p[:2],15.72),.04,8)
  for k in range(4):
   H0=V((0,0,.097*k));rod(al if k!=2 else black,pp+H0,qq+H0,.058,8)
  rod(al,(*p[:2],15.7),(*q[:2],15.7),.104,8)
  F(dark,[(*p[:2],15.69),(*q[:2],15.69),(*d[:2],15.69),(*a[:2],15.69)])
  if j%35==8:light(pp.lerp(aa,.44)-V((0,0,.38)),72,3.4,(1,.64,.36),target=pp.lerp(aa,.39),nt=140)
done('A • Mitred copper underside')
# Return walls at the back of the two wings, with no opening to retail.
for p,q in [((-30,-21.96),(-30,-6.14)),((-16,-42),(5.95,-42))]:
 if p[0]==-16:
  # Existing mall behind this line must stay open on G
  side(p,q,6.03,10.8,12)
 else:
  side(p,q,6.03,10.8,10)
done('A • Second floor side returns')

