"""Derive parametric low-detail mesh generator from the approved CDL v01 source."""
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=(R.parent/'C_Delivery_v01/Source/CDL_v01_build.py').read_text()
s=s[s.index('def cm('):s.index('# viewport and render placements')]
s=s.replace('i<12 or i>=84','i<4 or i>=28').replace('36<=i<60','12<=i<20')
s=s.replace('range(97)','range(33)').replace('pi/48','pi/16').replace('pi*i/48','pi*i/16').replace('i/96','i/32').replace('a+96','a+32').replace('N=96','N=32')
s=s.replace('th,m,8)','th,m,6)').replace('N=10','N=6').replace("15,.085","7,.045").replace('i/112 for i in range(1,113)','i/24 for i in range(1,25)')
s=s.replace('i/32,27.98) for i in range(33)','i/8,27.98) for i in range(9)').replace('i/20','i/4').replace('range(-20,21)','range(-4,5)')
s=s.replace('i/32,1.4) for i in range(33)','i/8,1.4) for i in range(9)')
s=s.replace('i/32,z) for i in range(33)','i/16,z) for i in range(17)').replace('i/32 if s<0 else 1-i/32','i/16 if s<0 else 1-i/16').replace('i/32,zs[j]','i/16,zs[j]')
s=s.replace('i*pi/16),y,25+.415*sin(i*pi/16)) for i in range(33)','i*pi/6),y,25+.415*sin(i*pi/6)) for i in range(13)').replace(".065,'Cord',8",".065,'Cord',4")
s=s.replace('i/16 for i in range(17)','i/4 for i in range(5)').replace('for i in range(17)] for z in range(12)','for i in range(0,17,4)] for z in (0,2,4,6,8,10,11)').replace('lambda i,j:(i/16,j/11)','lambda i,j:(i/4,min(2*j,11)/11)')
s=s[:s.index('for i in range(102)')]+s[s.index('cup=finish'):]
s=s.replace("lathe(profile,'Tea')","lathe(profile,['Tea']*4+['Dew']+['Tea']*4)")
s=s.replace("(-.02,5.54),",'').replace('(-.77,1),','').replace('(3.51,.63),(3.6,.83)','(3.51,.63),(3.6,.83)')
s=s.replace('_v01','_Lite_v02')
(R/'Source/lite.py').write_text(s)
