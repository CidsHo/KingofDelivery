"""Compile the P0 engineering sheet with Pillow and the Noto Sans CJK family."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import csv
R=Path(__file__).resolve().parent
F=Path('/usr/share/fonts/opentype/noto')
im=Image.new('RGB',(1440*2,1280*2),'#f4f5f2')
d=ImageDraw.Draw(im)
ink='#21313a';mid='#54686b';muted='#91a29f';jade='#087e75';rust='#b45323';line='#d2dbd8';teal='#e2f3ed';warm='#fcebdc';bg='#f4f5f2'
def font(n,b=False):return ImageFont.truetype(str(F/('NotoSansCJK-'+('Bold' if b else 'Regular')+'.ttc')),n*2,index=2)
def text(x,y,t,n=20,c=ink,b=0,a='lm'):d.text((x*2,y*2),str(t),fill=c,font=font(n,b),anchor=a)
def rect(x,y,X,Y,c):d.rectangle(tuple(2*a for a in (x,y,X,Y)),fill=c)
def seg(x,y,X,Y,c=ink,w=1):d.line(tuple(2*a for a in (x,y,X,Y)),fill=c,width=2*w)
def circle(x,y,r,c,edge=None,w=1):d.ellipse(tuple(2*a for a in (x-r,y-r,x+r,y+r)),fill=c,outline=edge,width=w*2)
def tri(x,y,c,reverse=False):
 k=-1 if reverse else 1
 d.polygon([(x*2,(y+9*k)*2),((x-7)*2,(y-6*k)*2),((x+7)*2,(y-6*k)*2)],fill=c)
def label(x,y,num,co):
 circle(x,y,15,co);text(x,y-1,num,16,'white',1,'mm')
# Title
text(62,48,'KING OF DELIVERY      /      PARK 01      /      A     +     12F',18,jade,1)
text(60,116,'候梯厅南口与办公走廊',45,ink,1)
text(1378,112,'OF_012  +  OF_011     •     P0     /     v01',21,mid,1,'rm')
seg(60,169,1380,169,ink,2)
# Exact plan. Y north, position in the 12F lobby frame.
X=lambda x:157+x*.57
Y=lambda y:670-y*.57
def l(x,y,u,v,c=ink,w=5):seg(X(x),Y(y),X(u),Y(v),c,w)
def r(x,y,u,v,c):rect(X(x),Y(v),X(u),Y(y),c)
for x,y,u,v in [(0,0,600,800),(200,-810,400,0)]:
 r(x,y,u,v,'white')
 for i in range(x,u,100):l(i,y,i,v,line,1)
 for j in range(y,v,100):l(x,j,u,j,line,1)
for a,b in [(0,50),(150,650),(750,800)]:
 for x in [0,600]:l(x,a,x,b)
for x,y in [(0,100),(0,700),(600,100),(600,700)]:
 l(x,y-50,x,y+50,rust if y==100 and x==600 else muted,4)
 text(X(x)+(-15 if x==0 else 15),Y(y),('1205' if x==0 else '1206') if y==100 else ('1203' if x==0 else '1204'),19,rust if y==100 and x==600 else mid,1,'rm' if x==0 else 'lm')
l(0,800,600,800)
for x in [64,356]:
 r(x,789,x+180,800,jade);text(X(x+90),Y(752),'电梯',18,jade,1,'mm')
for start in [2,542]:r(start,420,start+56,580,line)
r(4,366,46,408,line);l(5,238,5,358,jade,4)
text(X(300),Y(577),'OF_012',24,ink,1,'mm')
text(X(300),Y(518),'600 × 800',18,mid,0,'mm')
l(0,0,210,0);l(390,0,600,0)
r(210,-10,390,0,'#c4a779')
l(200,-810,400,-810)
for x,y in [(200,-560),(400,-460)]:
 l(x,-10,x,y+50);l(x,y-50,x,-810)
 l(x,y-50,x,y+50,rust if x==400 else muted,4)
l(399,-407.5,399,-374.5,jade,5)
# Swept width 60 cm.
r(270,-610,330,300,teal);r(300,-490,350,-430,teal)
for x,y in [(300,-610),(350,-460),(300,300)]:circle(X(x),Y(y),17.1,teal)
l(300,300,300,-610,jade,3);l(300,-460,350,-460,jade,3)
for y in [137,-180,-510]:tri(X(300),Y(y),jade)
for x,y in [(300,-610),(350,-460),(300,300),(300,-5)]:circle(X(x),Y(y),5,'white',jade,2)
# South and north cameras.
for row in list(csv.DictReader((R/'Cameras.csv').open(encoding='utf-8-sig')))[:2]:
 x,y=[int(row[k]) for k in ('X_cm','Y_cm')]
 label(X(x),Y(y),'S' if y>0 else 'N',ink)
text(82,690,'O',17,mid,1)
seg(101,682,152,670,muted,1)
text(120,804,'OF_011',22,ink,1)
text(120,841,'200 × 800',18,mid)
text(445,Y(-460),'1207',23,rust,1)
text(445,Y(-460)+32,'会议室',18,mid)
seg(X(406),Y(-460),433,Y(-460),rust,2)
text(175,Y(-560),'OF_009',21,mid,1)
text(175,Y(-560)+31,'茶水间预留',17,mid)
seg(264,Y(-560),X(194),Y(-560),mid,2)
text(X(300),Y(-810)+31,'可拆端景',17,mid,0,'mm')
seg(577,274,577,219,ink,2);tri(577,221,ink,True)
text(577,203,'+Y',17,ink,1,'mm')
seg(600,608,600,696,muted,1);seg(600,652,654,652,muted,1)
text(677,651,'+X',16,mid,1,'mm')
for y in (0,-10):l(210,y,390,y,rust,1)
text(433,690,'180 × 220',18,rust,1)
seg(X(390),Y(-5),425,686,rust,2)
seg(58,1210,172,1210,ink,3);seg(58,1204,58,1216,ink,2);seg(172,1204,172,1216,ink,2)
text(191,1209,'2 m',17,mid,1)
text(601,1209,'北向上 · 尺度示意',17,mid,0,'rm')
seg(706,215,706,1216,line,2)
# Right table
text(760,225,'01   对位基准',26,jade,1)
text(760,280,'厅内西南地面角为原点  O，单位 cm。',20)
text(760,319,'局部坐标加 (200, −810, 0) 进入厅坐标。',20)
rect(760,359,1380,408,'#e3e9e6')
for xx,w in [(776,'位置'),(995,'局部  X，Y'),(1191,'厅内  X，Y')]:text(xx,383,w,17,mid,1)
for i,(key,v,w) in enumerate([('走廊北端','100, 800','300, −10'),('会议室门心','200, 350','400, −460'),('会议室牌心 *','200, 419','400, −391'),('茶水间门心','0, 250','200, −560')]):
 y=434+i*54
 for xx,t in [(776,key),(995,v),(1191,w)]:text(xx,y,t,20,ink,1 if xx==1191 else 0)
 seg(760,y+27,1380,y+27,line)
text(760,660,'*  高 158，朝西。坐标按墙面投影。',17,mid)
text(760,729,'02   通路抽检',26,jade,1)
vals=list(csv.DictReader((R/'Sections.csv').open(encoding='utf-8-sig')))
for i,(num,key) in enumerate([(60,'检查圆直径'),(int(float(vals[1]['MinSampleWidth_cm'])),'南口净宽'),(int(float(vals[0]['MinSampleWidth_cm'])),'走廊最窄样本')]):
 x=760+i*207;rect(x,771,x+196,902,'#e4eeea')
 text(x+18,810,num,33,jade,1);text(x+18,865,key,18,ink,0)
text(760,945,'门槛新增 180 × 10 收口，完成面与两侧齐平。',19)
text(760,985,'两扇侧门闭合，仅检查走廊与到门位置。',19)
text(760,1055,'03   玩家视角',26,jade,1)
for i,(n,t) in enumerate([('S','向南看走廊     (324, 293, 153)'),('N','回望候梯厅     (262, −626, 153)')]):
 y=1112+i*49;label(775,y,n,ink);text(808,y,t,19)
text(760,1210,'当前为 Blender 试拼，正式导航与碰撞待 UE 验证。',17,mid)
im.resize((1440,1280),Image.Resampling.LANCZOS).save(R/'Plan.png')
