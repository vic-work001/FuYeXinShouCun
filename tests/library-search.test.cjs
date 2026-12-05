const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
test('full text loads on demand, finds body-only words and degrades safely on network failure',async()=>{
 const root=path.join(__dirname,'../dist');
 class El{constructor(){this.children=[];this.value=''}append(...x){this.children.push(...x)}replaceChildren(){this.children=[]}setAttribute(k,v){this[k]=v}scrollIntoView(){}}
 const els=Object.fromEntries(['catalog-query','catalog-grid','catalog-status','catalog-pages','catalog-kinds','catalog-categories','catalog-reset'].map(x=>['#'+x,new El()]));els['.catalog-controls']=new El();
 const head=new El(),context={window:{fycunCatalog:JSON.parse(fs.readFileSync(path.join(root,'cases/unified-catalog.json'),'utf8'))},document:{baseURI:'https://fycun.com/',head,querySelector:x=>els[x],createElement:()=>new El()},location:{href:'https://fycun.com/cases/authorized/?page=NaN',hash:''},history:{replaceState(){}},URL,Promise};
 vm.createContext(context);vm.runInContext(fs.readFileSync(path.join(root,'cases/unified-library-v2.js'),'utf8'),context);await new Promise(r=>setImmediate(r));
 assert.equal(head.children.length,0);assert.equal(els['#catalog-grid'].children.length,12);
 els['#catalog-query'].value='环形补光灯';els['#catalog-query'].oninput();assert.equal(head.children.length,1);assert.equal(head.children[0].src,'https://fycun.com/cases/unified-search.js');
 head.children[0].onerror();assert(els['#catalog-status'].textContent.includes('全文暂不可用'));
 els['#catalog-query'].oninput();assert.equal(head.children.length,2);
 vm.runInContext(fs.readFileSync(path.join(root,'cases/unified-search.js'),'utf8'),context);head.children[1].onload();
 assert(els['#catalog-grid'].children.some(x=>x.href==='cases/stories/2928.html'));
 els['#catalog-reset'].onclick();assert.equal(els['#catalog-grid'].children.length,12);
});
