// Browser-independent regression harness: exercises actual application functions,
// event handlers, search state, export bytes, and generated DOM tree.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');
const root=path.join(__dirname,'..'),html=fs.readFileSync(path.join(root,'index.html'),'utf8');
const dataset=html.match(/<script id="dataset" type="application\/json">(.*?)<\/script>/s)[1];
const js=html.match(/<script>\s*([\s\S]*?)<\/script>/)[1];
class El{
 constructor(tag='div'){this.tag=tag;this.children=[];this.dataset={};this.style={};this.attributes={};this.classList={add:()=>{}};this.listeners={};this.value='';this.textContent='';}
 replaceChildren(...c){this.children=c}
 append(...n){this.children.push(...n)}
 setAttribute(k,v){this.attributes[k]=v}
 addEventListener(k,v){this.listeners[k]=v}
 removeAttribute(k){delete this[k]}
 click(){}
 remove(){}
}
const ids=new Map(),get=id=>{if(!ids.has(id))ids.set(id,new El());return ids.get(id)};
get('dataset').textContent=dataset;
const tabs=['origin','timeline','sources'].map(tab=>{let e=new El('button');e.dataset.tab=tab;return e});
let downloaded=null,printed=0;
const ctx=vm.createContext({document:{getElementById:get,createElement:t=>new El(t),querySelectorAll:()=>tabs,documentElement:{},body:new El()},window:{print:()=>printed++},Blob,TextEncoder,URL:{createObjectURL:b=>{downloaded=b;return'blob:test'},revokeObjectURL:()=>{}},setTimeout:()=>{}});
vm.runInContext(js,ctx);
const read=s=>vm.runInContext(s,ctx);
assert.equal(get('grid').children.length,34);
assert.equal(get('list').children.length,34);
assert.equal(get('province').textContent,'北京');
get('q').listeners.input({target:{value:'Jiangsu'}});
assert.equal(get('count').textContent,'显示 1 / 34 条');
assert.equal(get('province').textContent,'江苏');
get('region').listeners.change({target:{value:'华北'}});
assert.equal(get('list').children.length,0);
assert.equal(get('detail').hidden,true);
assert.equal(get('word').disabled,true);
get('q').listeners.input({target:{value:''}});
assert.equal(get('list').children.length,5);
get('region').listeners.change({target:{value:''}});
get('kind').listeners.change({target:{value:'山水'}});
assert.ok(get('list').children.length>=3);
assert.ok(read('DATA.filter(matches).every(p=>p.kind==="山水")'));
get('kind').listeners.change({target:{value:''}});
get('grid').children.find(b=>b.dataset.name==='山东').listeners.click();
assert.equal(get('province').textContent,'山东');
tabs[1].onclick();
assert.equal(get('panel').children[0].className,'timeline');
tabs[2].onclick();
assert.equal(get('panel').children[0].tag,'ol');
get('lang').onclick();
assert.equal(get('province').textContent,'Shandong');
get('print').onclick();assert.equal(printed,1);
(async()=>{get('word').onclick();assert.ok(downloaded);fs.writeFileSync(path.join(process.argv[2]||'/tmp','china-history-test.docx'),Buffer.from(await downloaded.arrayBuffer()));get('json').onclick();assert.equal(JSON.parse(await downloaded.text()).length,34);console.log('UI regression: 34 tiles, filters, empty state, selection, timeline, sources, locale, print dispatch, DOCX and JSON passed')})().catch(e=>{console.error(e);process.exitCode=1});
