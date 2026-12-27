"""Regenerate the plan and world-space sweep proofs from measured handle vertices."""
import math,json,subprocess
from pathlib import Path
R=Path(__file__).resolve().parents[1];J=json.loads((R/'Checks/Sweep.json').read_text())
ink='#183739';jade='#116962';tan='#b55a2a';bg='#f7f6ef';pale='#d4e9e5'
def start(title,sub):
 global doc
 doc=['<svg xmlns="http://www.w3.org/2000/svg" width="1560" height="880" font-family="Noto Sans CJK SC,sans-serif">','<rect width="100%" height="100%" fill="'+bg+'"/>']
 label(65,66,title,37,ink,700);label(66,106,sub,20,jade);label(1494,64,'A  /  OF_011    +    P1',21,jade,700,'end')
 line([(65,134),(1495,134)],ink,2)
def label(x,y,s,size=20,c=ink,w=400,anchor='start'):
 doc.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{w}" text-anchor="{anchor}">{s}</text>')
def line(points,c,w=3,fill='none',dash='none'):
 pp=' '.join(f'{x:.2f},{y:.2f}' for x,y in points)
 doc.append(f'<polyline points="{pp}" stroke="{c}" stroke-width="{w}" fill="{fill}" stroke-linejoin="round" stroke-dasharray="{dash}"/>')
def dot(x,y,r,c):doc.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def end(k):
 file=R/'Preview'/('A11_'+k+'_v01.svg');file.write_text('\n'.join(doc+['</svg>']))
 subprocess.run(['inkscape',str(file),'-o',str(file.with_suffix('.png'))],check=True)
start('门扇与把手扫掠    /    Door swings','P04.B1     ·     世界坐标 cm     ·     北向上     ·     同比例     ·     每 1° 检查一次     ·     把手高度 87.45–101.20 cm')
for j,(k,name) in enumerate([('Studio','1206   设计工作室'),('Meeting','1207   会议室'),('Pantry','OF_009   茶水间')]):
 x=65+490*j;h=J['doors'][k];X,Y,Z=h['pivot'];angle=h['rest'];scale=3.44
 def rel(u,v,deg=0):
  a=math.radians(deg+angle);return (x+223+(u*math.cos(a)-v*math.sin(a)-44*math.cos(math.radians(angle))+38*math.sin(math.radians(angle)))*scale,444-(v*math.cos(a)+u*math.sin(a)-44*math.sin(math.radians(angle))-38*math.cos(math.radians(angle)))*scale)
 label(x,192,name,28,ink,700)
 base=rel(0,0)
 line([base]+[rel(89.2,0,i) for i in range(91)]+[base],pale,1,pale)
 for lo,hi in [(-15,-.4),(89.6,104)]:line([rel(lo,-4.8),rel(hi,-4.8)],ink,34)
 for t in [0,45,90]:
  line([rel(0,-2,t),rel(89.2,-2,t)],jade,11)
  line([rel(80.5,-4,t),rel(80.5,-9,t),rel(68.5,-9,t)],tan,5)
  label(*rel(68,4,t),str(t)+'°',17,ink,700,'middle')
 line([(base[0]+(u-X)*scale,base[1]-(v-Y)*scale) for u,v in J['leverTip'][k]],tan,3,'none','7 5')
 dot(*base,9,ink);dot(*base,4,'white')
 label(x,690,f'轴心  ( {X:g}, {Y:g} )',21,ink,700)
 a,b,c,d,_,_=h['handle_bounds'];label(x,729,f'X   {a:.1f} … {b:.1f}      Y   {c:.1f} … {d:.1f}',17)
 label(x,766,'门扇和把手均未检出相交' if not h['intersections'] else '复核 '+str(h['intersections']),19,jade,700)
line([(65,800),(1495,800)],ink,1);label(66,846,'绿色为门扇，橙色虚线为把手最远顶点的轨迹。下方 X、Y 为整个把手的扫掠范围。',21)
end('Sweep')
start('12F   候梯厅至东廊    /    Route 036','P04.B1     ·     平面单位 cm     ·     标高 4680     ·     虚线为会议室及茶水间支路     ·     竖向为北')
def xy(x,y):return 395+(.38*(x+1200)),193+(-2000-y)*.38
def rect(x1,y1,x2,y2,co):
 line([xy(x1,y1),xy(x1,y2),xy(x2,y2),xy(x2,y1),xy(x1,y1)],ink,2,co)
rect(-1500,-2800,-900,-2000,pale);rect(-1300,-3610,-1100,-2800,pale);rect(-1100,-3000,600,-2800,pale)
rect(200,-2800,600,-2200,'#fae4cc');rect(-1610,-3560,-1310,-3160,'#e3e5db');rect(-1090,-3460,-900,-3060,'#e3e5db')
for a in [-1346,-1054]:line([xy(a-75,-2000),xy(a+75,-2000)],ink,14)
line([xy(-1200,-2900),xy(-1200,-3360),xy(-1390,-3360)],jade,4,'none','9 8')
line([xy(-1200,-3260),xy(-1030,-3260)],jade,4,'none','9 8')
for q in J['doors'].values():
 x,y,z=q['pivot'];a=q['rest']
 line([xy(x+89*math.cos(math.radians(a+i)),y+89*math.sin(math.radians(a+i))) for i in range(91)],jade,2)
 line([xy(x,y),xy(x-89*math.sin(math.radians(a)),y+89*math.cos(math.radians(a)))],ink,4)
for x,y in [(-1200,-2780),(-1200,-2900),(506,-2900),(506,-2750)]:
 dot(*xy(x,y),11.4,'#edae71')
line([xy(x,y) for x,y in [(-1200,-2100),(-1200,-2900),(506,-2900),(506,-2640)]],tan,5)
for x,y,txt in [(343,304,'双梯'),(212,463,'1205'),(296,665,'茶水间'),(521,632,'1207'),(1001,315,'1206'),(711,459,'1208 – 1210    试装租区')]:label(x,y,txt,19,ink,700,'middle')
label(650,623,'东廊   +X    →    1706 cm',22,tan,700)
for i,(s,t) in enumerate([('01   候梯点','(−1200, −2100)'),('02   面向南，左转','(−1200, −2900)'),('03   朝东，再左转','(506, −2900)'),('04   工作室门心','(506, −2800)')]):
 label(1170,240+i*116,s,23,jade,700);label(1170,278+i*116,t,21)
label(1170,746,'↑  N    北',22,ink,700);line([(1170,784),(1360,784)],ink,5);label(1380,792,'5 m')
label(65,850,'仅用于交接路线和试拼复核，不作为消防疏散图。',19)
end('Plan')
