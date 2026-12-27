"""Synced, stacked edit for mobile circulation review. No text over scene geometry."""
import json,subprocess as sub,sys
from pathlib import Path
r=Path(__file__).resolve().parents[1]
font=sub.check_output(['fc-match','-f','%{file}','Noto Sans CJK SC']).decode()
sections=json.loads((r/'Data/Chapters.json').read_text())
film=json.loads((r/'Data/Film.json').read_text())
g='[0:v]pad=768:472:0:40:color=0x173835[d];[1:v]pad=768:472:0:40:color=0x192834[n];[d][n]vstack=inputs=2'
def label(x,y,text,color,size,condition=''):
 global g
 g+=f",drawtext=fontfile='{font}':text='{text}':fontsize={size}:fontcolor=0x{color}:x={x}:y={y}:expansion=none"+condition
for off,period,tint in ((0,'白天    DAY','ffdea4'),(472,'夜间    NIGHT','bee3ff')):
 label(16,off+10,period,tint,18)
 label('w-text_w-16',off+12,'KOD     /     21     •     A  1206','a9c8bd',14)
 for i,(start,name) in enumerate(sections):
  end=sections[i+1][0] if i+1<len(sections)else film['duration']+.25
  label('(w-text_w)/2',off+10,name,'fff5e4',19,f":enable='gte(t,{start})*lt(t,{end})'")
sub.run(['ffmpeg','-loglevel','error','-y','-filter_complex_threads','1','-threads','1','-i',str(r/'Day.mp4'),'-threads','1','-i',str(r/'Night.mp4'),'-filter_complex',g,'-an','-c:v','libx264','-threads','2','-crf','21','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[1]],check=True)
