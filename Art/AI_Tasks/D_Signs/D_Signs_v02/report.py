from PIL import Image,ImageDraw,ImageFont
import subprocess,csv
def report(index,bound,proof,save):
 for name,head,items in [('Assets','Asset,W_mm,H_mm,W_px,H_px,Layer,Source,PNG',index),('Binding','Asset,Layer,Key,Sample,CenterX_mm,BaselineY_mm,MaxWidth_mm,Em_mm,NotoCJKSC,Weight',bound)]:
  with open(name+'.csv','w',encoding='utf-8-sig') as f:csv.writer(f,lineterminator='\n').writerows([head.split(',')]+items)
 names=list(dict.fromkeys(k[0] for k in proof))
 font=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',z,index=2)
 for start,stop,title in [(0,4,'Route'),(4,len(names),'Kit')]:
  if stop<=start:continue
  board=Image.new('RGB',(1640,126+(stop-start)*218),'#E8ECE7')
  draw=ImageDraw.Draw(board)
  for x,s in [(42,'D  /  02'),(290,'双语合成   B01'),(800,'关字   N01'),(1290,'灰度   100 px')]:draw.text((x,38),s,font=font(28),fill='#163B40')
  for i,n in enumerate(names[start:stop]):
   y=115+218*i
   draw.line((40,y,1600,y),fill='#ACC1B6',width=2)
   draw.text((42,y+76),n,font=font(24),fill='#163B40')
   for m,x,w in [('Bilingual',530,480),('Blank',1040,480),('Bilingual',1390,100),('Blank',1530,100)]:
    im=proof[n,m].copy()
    if w==100:im=im.convert('L')
    im.thumbnail((w,190),Image.Resampling.LANCZOS)
    board.paste(im,(x-im.width//2,y+109-im.height//2))
  save(board,'Proof/'+title+'.png')
