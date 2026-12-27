const paths={
 '全部视图':entries.map(v=>v[0]),
 '首层 → 1206':['闸机','读卡','接待','夜间候梯','十二层','楼层平面','东廊会车','1206 门口','1206 室内','036 交付'],
 '地铁 → 1206':['站台','站厅','地道','商场内街','地下候梯','十二层','楼层平面','东廊','东廊会车','1206 门口','1206 室内','036 交付'],
 '地铁 → 1207':['站台','站厅','地道','商场内街','地下候梯','十二层','楼层平面','南廊会车','1207 门口','状态牌','1207 室内','样品台'],
 '地铁 → 茶水间':['站台','站厅','地道','商场内街','地下候梯','十二层','等候位','楼层平面','南廊会车','茶水间','吧台']
}
let series=[]
const routebar=el('routebar')
function updateStep(){
 const at=series.indexOf(tab)
 el('step').textContent=(at+1)+' / '+series.length
 el('prev').disabled=at<=0
 el('next').disabled=at==series.length-1
}
function navigate(step){
 const j=series.indexOf(tab)+step
 if(j<0||j>=series.length)return
 select(series[j]);el('tabs').children[j].scrollIntoView({behavior:'smooth',block:'nearest',inline:'center'})
}
el('next').onclick=()=>navigate(1)
el('prev').onclick=()=>navigate(-1)
document.addEventListener('keydown',e=>{
 if(e.target.tagName=='INPUT'||e.ctrlKey||e.altKey||e.metaKey)return
 if(e.key=='ArrowLeft'||e.key=='ArrowRight'){e.preventDefault();navigate(e.key=='ArrowRight'?1:-1)}
})
function loadSeries(route){
 series=paths[route].map(n=>entries.findIndex(v=>v[0]===n))
 el('tabs').replaceChildren()
 for(let b of routebar.children)b.setAttribute('aria-pressed',String(b.textContent===route))
 series.forEach((i,j)=>{let btn=document.createElement('button');btn.textContent=entries[i][0];btn.onclick=()=>select(i);el('tabs').appendChild(btn)})
 el('tabs').scrollLeft=0;select(series[0])
}
for(let k of Object.keys(paths)){
 let btn=document.createElement('button');btn.textContent=k;btn.onclick=()=>loadSeries(k);routebar.appendChild(btn)
}
loadSeries('全部视图')
