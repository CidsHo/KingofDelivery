let report=[],results={},paths=[],registry=['mesh,scene,instances,triangles,material_slots'],links=['mesh,scene,x_m,y_m,z_world_m,yaw_rad,kind']
for(let s of Object.values(scenes)){
 let b=exportGLB(s),r=check(s,b);report.push(r)
 let q=clearance(s);if(q.some(v=>v.clearWidth<v.goal))throw Error(s.name+' route')
 results[s.name]=q
 emit('Scenes/'+s.name+'.glb',b)
 for(let id of new Set(s.nodes.map(a=>a[0]))){
 let pr=Object.values(kit[id].pr)
 registry.push([id,s.name,s.nodes.filter(n=>n[0]==id).length,pr.reduce((n,g)=>n+g.f.length/3,0),pr.length].join(','))
 }
 for(let [id,x,y,z,a,k]of s.nodes)links.push([id,s.name,x,y,z+s.z,a,k].join(','))
}
for(let [k,img] of Object.entries(images))if(!['stone','timber','alloy','gypsum','carpet'].includes(k))emit('Graphics/'+k+'.png',png(img))
function json(o){return JSON.stringify(o,null,2)+'\n'}
let docs={'Checks/GLB.json':json(report),'Checks/Widths.json':json(results),'Data/Type.json':json(copy),'Data/Instances.csv':links.join('\n')+'\n','Data/Registry.csv':registry.join('\n')+'\n','Data/Cameras.json':json(Object.fromEntries(Object.entries(scenes).map(([id,s])=>[id,{z:s.z,local:s.cams}])))}
let test=library(),kitData=exportGLB(test)
emit('Parts/Kit.glb',kitData)
docs['Checks/Kit.json']=json(check(test,kitData))
Object.assign(docs,plans())
for(let [n,b]of Object.entries(docs))emit(n,b)
if(stills)for(let [s,i,n]of [['A01',0,'Lobby'],['A01',1,'CheckIn'],['A12',0,'1206'],['A12',3,'1207'],['Concourse',0,'Hall'],['Concourse',3,'Reader'],['Concourse',1,'Store'],['Concourse',2,'Bakery'],['Platform',1,'Line'],['A12',2,'Window']])emit('Views/'+n+'.png',shot(scenes[s],i,864))
