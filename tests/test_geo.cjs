// Tests on a caller-supplied official/open educational source; no geometry bundled.
// node tests/test_geo.cjs /path/to/100000_full.json
const fs=require("node:fs"),vm=require("node:vm"),assert=require("node:assert/strict"),path=require("node:path");
const root=path.join(__dirname,".."),src=fs.readFileSync(path.join(root,"web/geo.js"),"utf8"),data=JSON.parse(fs.readFileSync(process.argv[2],"utf8"));
const nodes=new Map(),ctx=vm.createContext({DATA:JSON.parse(fs.readFileSync(path.join(root,"data/provinces.json"),"utf8")),document:{},$:id=>{if(!nodes.has(id))nodes.set(id,{});return nodes.get(id)},console});
vm.runInContext(src,ctx);
ctx.input=data;const result=vm.runInContext("prepareGeography(input)",ctx);
assert.equal(result.provinceCount,34);assert.equal(result.features.length,data.features.length);
const polygons=data.features.flatMap(f=>f.geometry.type==="Polygon"?[f.geometry.coordinates]:f.geometry.type==="MultiPolygon"?f.geometry.coordinates:[]);
if(polygons.length===data.features.reduce((n,f)=>n+(f.geometry.type==="Polygon"?1:f.geometry.type==="MultiPolygon"?f.geometry.coordinates.length:0),0)){
 const coords=polygons.reduce((n,p)=>n+p.reduce((m,r)=>m+r.length,0),0);
 const shapes=result.features.flatMap(f=>f.shapes).filter(s=>s.kind==="polygon");
 const rendered=shapes.reduce((n,s)=>n+(s.d.match(/[ML]/g)||[]).length,0);
 assert.equal(rendered,coords);console.log("Vertices retained:",coords)
}
ctx.invalid={...data,features:data.features.filter(f=>String(f.properties.adcode??f.properties.gb)!=="110000")};
assert.throws(()=>vm.runInContext("prepareGeography(invalid)",ctx));
ctx.bad={...data,features:[{type:"Feature",properties:{},geometry:{type:"Point",coordinates:[999,35]}},...data.features]};
assert.throws(()=>vm.runInContext("prepareGeography(bad)",ctx));
console.log("Geography validation:",result.provinceCount,"divisions,",result.features.length,"original source features; rejected missing province and invalid coordinate.")
