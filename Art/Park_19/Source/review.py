"""Build a self-contained player review with the measured path profile and optical proofs."""
from pathlib import Path
import base64,json,sys
R=Path(__file__).resolve().parents[1]
linked='--standalone' not in sys.argv
def data(file,mime):
 if linked:return file.relative_to(R).as_posix()
 return 'data:'+mime+';base64,'+base64.b64encode(file.read_bytes()).decode('ascii')
def read(k):return json.loads((R/'Data'/(k+'.json')).read_text())
track=read('Walks')['P15 Walk Metro']; film=read('Film')
labels=[
 ('站台与闸外商业','Train 站台门与灯箱|Stair 西楼梯|Exit 出站方向|Reader 读卡器与传感器|Mart 便利店入口|Cold 冷柜与价签|Cafe 咖啡与烘焙|Buns 双层展示柜'),
 ('商场负一层','Joint 站厅接缝|Spine 商业内街|Bank 转入 A 座|Lift B1 西梯'),
 ('首层与挑空','Ground 街道入口|Gallery 侧面看挑空|Core 两侧候梯|Void 二层回看'),
 ('十二层','Landing 梯厅出口|Entry 1206 入口|Studio 共享办公区|Desk 个人桌面|Workshop 评图墙|Proofing 样品与校稿|Order 外送交接台|Meeting 1207 会议室')]
comments=[
 '出闸时能同时看到两家店和中间的商场入口。进店看货架缺位、价签和面包托盘。站表与菜单使用贴图。',
 '地铁站厅与商场 B1 同标高。穿过短廊进入内街，开放轿厢与十二层落点对齐。',
 '地面入口是另一条进楼路线。登记台退到左侧，入口前场留空，三对电梯沿内侧通道相对布置。二层开洞约 225 ㎡。',
 '从梯厅出来，1206 在走廊左侧。五组六人桌之外留有样品台与评图墙，交接点靠门。会议室保留原有的长桌与玻璃界面。']
photos={}
for k,*_ in read('Shots'):
 for ext,typ in [('jpg','jpeg'),('png','png')]:
  f=R/'Views'/(k+'.'+ext)
  if f.exists():photos[k+ext]=data(f,'image/'+typ)
groups=[(g,[p.split(' ',1) for p in r.split('|')],comments[j]) for j,(g,r) in enumerate(labels)]
assert set(photos)=={k+ext for _,entries,_ in groups for k,_ in entries for ext in ('jpg','png') if (R/'Views'/(k+'.'+ext)).exists()}
chapters=[[0,'地铁站台'],[11.25,'西楼梯'],[23.6,'站厅出闸'],[27.5,'闸外店铺'],[32,'商场内街'],[44.3,'B1 梯厅'],[55,'A 座十二层'],[60,'1206 入口'],[65,'交接台']]
page="""<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>云庭园 · 站台到 1206</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f3f3ee;color:#203433;font:15px/1.6 system-ui,"Microsoft YaHei",sans-serif}main{max-width:1200px;margin:auto;padding:30px 4vw 44px}header,nav,.flex{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}header{padding:0 0 16px;border-bottom:1px solid #a8b1ac;font:600 12px monospace;letter-spacing:1.3px}.label{display:inline-block;background:#00685d;color:white;padding:5px 10px}h1{font-size:clamp(27px,4vw,48px);line-height:1.25;margin:24px 0 14px;letter-spacing:-1.5px}h2{font-size:24px;margin:26px 0 12px}p{margin:8px 0 16px;max-width:820px}button,.link{cursor:pointer;border:1px solid #b0bcb8;background:none;color:inherit;font:inherit;padding:7px 11px;border-radius:3px;text-decoration:none}button:hover,.link:hover{background:#dce3df}button[aria-pressed=true]{background:#00685d;color:white;border-color:#00685d}button:focus-visible,a:focus-visible{outline:3px solid #dc9238}video,img{width:100%;aspect-ratio:16/9;display:block;background:#19292c;object-fit:contain}nav{justify-content:flex-start;gap:6px}#track{position:relative;height:3px;background:#bac5be;margin:17px 0}#line{position:absolute;top:0;width:0;height:100%;background:#00685d}#line:after{content:'';position:absolute;right:-5px;top:-4px;width:11px;height:11px;border-radius:50%;background:#00685d}#progress{font:600 15px monospace;color:#00685d}small,.note{color:#536663;font-size:13px}.summary{background:#e4e8e1;padding:13px 18px;margin:12px 0 0}.summary b{font-variant-numeric:tabular-nums}figure{margin:0}figcaption{margin-top:9px;display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}.feature{display:grid;grid-template-columns:minmax(0,1fr) 192px;gap:18px}.rail{display:flex;flex-direction:column;gap:5px}.rail button{display:flex;align-items:center;gap:8px;border:0;padding:5px 8px;text-align:left;font-size:14px}.rail button span{font:12px monospace;opacity:.75}#navs{border-top:1px solid #bbc4bf;margin-top:30px}.summary .note{margin:5px 0 0}footer{border-top:1px solid #c8ceca;margin-top:28px;padding-top:12px}.link{font-size:13px}#chap button{font-size:13px;padding:6px 8px}#chap small{font:11px monospace;margin-right:6px;color:inherit;opacity:.8}#image{cursor:zoom-in}a{color:inherit}dialog{max-width:98vw;max-height:98vh;width:1400px;background:#132123;color:white;border:none;padding:8px}dialog img{max-height:80vh}dialog::backdrop{background:#000c}dialog form{text-align:right}dialog button{margin-top:7px}#chap{margin-bottom:14px}#status{color:#a54020}#movie{max-height:64vh}#title{font-size:17px}.flex strong{font-size:14px}
@media(max-width:760px){main{padding:18px 4vw}.feature{display:flex;flex-direction:column;gap:12px}.rail{flex-direction:row;flex-wrap:wrap}.rail button{border:1px solid #afbdb6;padding:5px 8px}.rail button span{display:none}.summary{padding:12px}nav button{font-size:14px}.flex{gap:4px}#chap small{display:none}#movie{max-height:none}.feature figure{order:-1}}
</style>
<main><header><span>KINGOFDELIVERY &nbsp; / &nbsp; 云庭园</span><span class="label">P19 &nbsp; 场景走查</span></header>
<div class="flex"><h1>地铁站台 → A 座 1206</h1><a href="#navs" class="link">查看大堂和近景 ↓</a></div>
<nav id="chap" aria-label="视频章节"></nav>
<video controls playsinline preload="metadata" id="movie"></video><div id="status"></div>
<section class="summary"><div class="flex"><b id="place">地铁站台</b><span id="progress"></span></div><div id="track"><div id="line"></div></div>
<div class="note">眼高 1.53 m　·　沿线网格简化光照　·　无声　·　53.44–54.95 秒在轿厢内切层。地铁主线从 B1 直达十二层，首层大堂另见下方。</div></section>
<div id="navs"><h2>分区看细节</h2><nav id="tabs"></nav><p id="intro"></p></div>
<div class="feature"><figure><img id="image" tabindex="0" role="button" title="放大图片"><figcaption><b id="title"></b><nav id="mode"></nav></figcaption></figure><aside class="rail" id="picks"></aside></div>
<section class="flex" style="margin-top:24px"><details style="width:100%" open><summary style="cursor:pointer;padding:10px 0;font-weight:600">街道支线　/　从首层入口走到轿厢</summary>
<video id="entrance" controls playsinline preload="metadata" style="max-height:52vh" src="__ENTRY__"></video></details>
<details open style="width:100%"><summary style="cursor:pointer;padding:10px 0;font-weight:600">平面图　/　同尺度比较三个楼层</summary>
<div style="overflow:auto"><img src="__PLAN__" alt="B1、首层、十二层平面走线" style="min-width:765px;aspect-ratio:1560/922;background:#f1f1ec"></div></details></section>
<footer class="note">用 ← → 切换机位，点击画面放大。灯光图用 Blender Cycles 渲染，周边城市与窗外景物有裁减。走查图取自大地图沿线的静态网格。本次未进行 UE 角色碰撞、动态门禁或运行帧率测试。</footer>
</main><dialog id="box"><img id="large" alt=""><form method="dialog"><button>关闭</button></form></dialog>
<script>
const $=id=>document.getElementById(id),chap=__CHAPTERS__,groups=__GROUPS__,times=__TIMES__,photos=__PHOTOS__;
let g=2,k=0,lit=true,mark=-1;
function make(id,label,run,on=false){let b=document.createElement('button');b.textContent=label;b.onclick=run;b.setAttribute('aria-pressed',on);$(id).append(b);return b}
function pic(){
 let [name,text]=groups[g][1][k],has=!!photos[name+'png'],mode=has&&lit?'png':'jpg';
 $('image').src=photos[name+mode];$('image').alt=text+'，点击放大';$('title').textContent=text;
 $('mode').replaceChildren();if(has)make('mode','灯光图',()=>{lit=true;pic()},mode=='png');
 make('mode','走查图',()=>{lit=false;pic()},mode=='jpg');
 [...$('picks').children].forEach((b,j)=>b.setAttribute('aria-pressed',j===k));
}
function group(i,index=0){
 g=i;k=index;$('intro').textContent=groups[g][2];$('picks').replaceChildren();
 [...$('tabs').children].forEach((b,j)=>b.setAttribute('aria-pressed',j===g));
 groups[g][1].forEach(([name,label],j)=>{let b=make('picks',label,()=>{k=j;pic()});let a=document.createElement('span');a.textContent=String(j+1).padStart(2,'0');b.prepend(a)});pic()
}
groups.forEach(([label],i)=>make('tabs',label,()=>group(i)));group(2);
function zoom(){$('large').src=$('image').src;$('large').alt=$('title').textContent;$('box').showModal()}
$('image').onclick=zoom;$('image').onkeydown=e=>{if(e.key==='Enter')zoom()};
$('box').onclick=e=>{if(e.target===$('box'))$('box').close()};
document.addEventListener('keydown',e=>{if(e.target.tagName==='VIDEO'||$('box').open||!['ArrowLeft','ArrowRight'].includes(e.key))return;
 let n=groups[g][1].length;k=(k+n+(e.key==='ArrowLeft'?-1:1))%n;pic()});
const movie=$('movie');
function update(){
 const t=movie.currentTime||0;
 let idx=0;while(idx<times.length-2&&times[idx+1][0]<t)idx++;
 let [a,m]=times[idx],[b,n]=times[idx+1],x=m+(n-m)*(t-a)/(b-a);
 let j=0;while(j<chap.length-1&&chap[j+1][0]<=t+.01)j++;
 if(j!==mark){mark=j;[...$('chap').children].forEach((el,i)=>el.setAttribute('aria-pressed',j===i))}
 $('place').textContent=(t>53.44&&t<54.95)?'轿厢内切层':chap[j][1];
 $('progress').textContent=x.toFixed(1)+' / 95.3 m';$('line').style.width=Math.min(100,x/95.27379*100)+'%'
}
chap.forEach(([t,label],j)=>{let b=make('chap',label,()=>{movie.currentTime=t;update();movie.play().catch(()=>{})});let a=document.createElement('small');a.textContent=String(Math.floor(t/60))+':'+String(Math.floor(t%60)).padStart(2,'0');b.prepend(a)});
$('entrance').poster=photos['Groundjpg'];
$('entrance').onplay=()=>movie.pause();movie.onplay=()=>$('entrance').pause();
movie.poster=photos['Exitjpg'];movie.onerror=()=>{$('status').textContent='当前浏览器无法播放 H.264，仍可用下方分区查看全部机位。'};
movie.ontimeupdate=movie.onseeked=update;update();
movie.src="__MOVIE__";
</script></html>"""
for k,v in [('CHAPTERS',chapters),('GROUPS',groups),('TIMES',film['metres']),('PHOTOS',photos)]:page=page.replace('__'+k+'__',json.dumps(v,ensure_ascii=False))
page=page.replace('__PLAN__',data(R/'Plan.svg','image/svg+xml')).replace('__ENTRY__',data(R/'Entrance.mp4','video/mp4'))
page=page.replace('__MOVIE__',data(R/'Walk.mp4','video/mp4'))
output=R/'Review.html' if linked else Path(sys.argv[sys.argv.index('--standalone')+1])
output.write_text(page,encoding='utf-8')
print(len(photos),len(page))
