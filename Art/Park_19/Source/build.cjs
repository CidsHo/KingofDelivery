const fs=require('node:fs'),path=require('node:path')
process.chdir(path.resolve(__dirname,'..'))
const scripts=['base','details','core','lobby','work','lived','rail'].map(f=>fs.readFileSync('Source/'+f+'.js','utf8'))
Function('fs',scripts.join('\n')+`
let report={}
for(let [k,s] of Object.entries(scenes)){
 for(let [m,j] of Object.entries(kit))for(let [n,{v,f}]of Object.entries(j.pr)){
 if(!v.every(Number.isFinite)||f.some(i=>i>=v.length/8))throw Error(m+n)
 }
 fs.writeFileSync('Parts/'+k+'.glb',exportGLB(s))
 report[k]={z:s.z,instances:s.nodes.length,unique:[...new Set(s.nodes.map(i=>i[0]))],positions:s.nodes}
}
fs.writeFileSync('Data/Parts.json',JSON.stringify(report,null,1))
fs.writeFileSync('Data/Type.json',JSON.stringify(copy,null,1))
for(let [k,v] of Object.entries(images))if(!palette[k])fs.writeFileSync('Graphics/'+k+'.png',png(v))
`)(fs)
