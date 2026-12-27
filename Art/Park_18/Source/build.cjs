// Rebuild from this folder using Node.js 20+. No external libraries.
const fs=require('node:fs'),path=require('node:path'),root=path.resolve(__dirname,'..')
const outdir=path.resolve(root,process.env.KOD_OUT||'Rebuilt')
function emit(name,bytes){
 const target=path.join(outdir,name)
 fs.mkdirSync(path.dirname(target),{recursive:true})
 fs.writeFileSync(target,bytes)
}
const sceneCode=fs.readFileSync(path.join(__dirname,'scene.js'),'utf8')
const ui=fs.readFileSync(path.join(__dirname,'view.template.html'),'utf8')
const labels=JSON.parse(fs.readFileSync(path.join(root,'Data','Type.json'),'utf8'))
const code=sceneCode.replace(/const typeRows=\[[\s\S]*?\]\nconst copy=/,()=> 'const typeRows='+JSON.stringify(Object.entries(labels).map(([k,[cn,en]])=>[k,cn,en])).replaceAll('<','\\u003c')+'\nconst copy=')

// Pack a small offline review board separately from the live viewport.
let panels=[
 ['Views/Light_A01_0.png','01　入口与电梯厅','首层 22 × 16 m　·　挑空 8.60 m'],
 ['Plans/A01.svg','02　大堂平面','登记靠西侧，门禁后为电梯厅'],
 ['Views/Light_A12_0.png','03　1206 开放办公','六组工作台　·　36 席'],
 ['Views/Light_A12_3.png','04　1207 会议室','长桌两侧各五席，两端各一席'],
 ['Plans/A12.svg','05　东侧租区平面','楼板 36 × 36 m　·　试排东侧 15 × 28 m'],
 ['Views/Light_Concourse_0.png','06　商场接驳站厅','通往宽闸的指定中线净宽约 1.03 m'],
 ['Views/Light_Concourse_3.png','07　闸机近景','读卡器、红外感应带、转轴和检修板'],
 ['Views/Store.png','08　西侧便利店','闸外公共区　·　货架组成三种补货状态'],
 ['Views/Light_Concourse_2.png','09　咖啡烘焙档','落在闸外东侧，取餐面朝向站厅'],
 ['Plans/Concourse.svg','10　站厅平面','橙线仅表示几何测量位置'],
 ['Views/Line.png','11　站台门和线路图','每块线路图一张贴图　·　两个三角形']
].filter(([p])=>fs.existsSync(path.join(root,p))).map(([p,t,c])=>[t,c,'data:image/'+(p.endsWith('svg')?'svg+xml':'png')+';base64,'+fs.readFileSync(path.join(root,p)).toString('base64')])
emit('Review.html',ui.replace('/*SCENE*/',()=>code).replace('/*PANELS*/[]',()=>JSON.stringify(panels)))

const helperCode=['checks.js','plans.js','stills.js'].map(f=>fs.readFileSync(path.join(__dirname,f),'utf8')).join('\n')
const run=Function('emit','stills',code+'\n'+helperCode+'\n'+fs.readFileSync(path.join(__dirname,'emit.js'),'utf8'))
run(emit,process.argv.includes('--stills'))
console.log('P18 written to '+outdir)
