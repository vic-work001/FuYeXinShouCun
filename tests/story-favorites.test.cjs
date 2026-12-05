const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
test('a saved story can be restored, removed and saved again at its canonical URL',()=>{
 const html=fs.readFileSync(path.join(__dirname,'../dist/cases/stories/2928.html'),'utf8');
 const asset=html.match(/src="(return-tools\.[a-f0-9]+\.js)"/)[1];
 class Element{constructor(){this.children=[];this.textContent=''}append(...v){this.children.push(...v)}prepend(...v){this.children.unshift(...v)}after(v){this.afterNode=v}setAttribute(k,v){this[k]=v}}
 const main=new Element(),title=new Element(),meta=new Element();title.textContent='故事课程';
 let value=JSON.stringify([{kind:'article',title:'故事课程',href:'cases/stories/2928.html'}]);
 const document={currentScript:{src:'https://www.fycun.com/'+asset},querySelector(s){return s==='main'?main:s==='main h1'?title:meta},createElement(){return new Element()}};
 vm.runInNewContext(fs.readFileSync(path.join(__dirname,'../dist',asset),'utf8'),{document,location:{pathname:'/cases/stories/2928.html'},localStorage:{getItem(k){return k==='village-saved-v1'?value:null},setItem(k,v){value=v}},URL,window:{addEventListener(){}},alert(){throw Error('unexpected alert')}});
 assert.equal(main.children[0].children[0].textContent,'我的收藏（1）');
 assert.equal(meta.afterNode.textContent,'已收藏 · 点击取消');meta.afterNode.onclick();assert.deepEqual(JSON.parse(value),[]);
 meta.afterNode.onclick();assert.equal(JSON.parse(value)[0].href,'cases/stories/2928.html');
});
