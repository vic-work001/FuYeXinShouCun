const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const root=path.join(__dirname,'../dist'),html=fs.readFileSync(path.join(root,'index.html'),'utf8'),asset=html.match(/src="(home-footer-count\.[a-f0-9]+\.js)"/)[1],code=fs.readFileSync(path.join(root,asset),'utf8');
async function run({pathname='/',hostname='fycun.com',protocol='https:',search='',disabled=false,response={status:'success',data:{page_pv:12345}},fail=false}={}){
 const el={hidden:true,textContent:'',setAttribute(k,v){this[k]=v}},calls=[];
 const ctx={window:{},document:{getElementById(){return el}},location:{pathname,hostname,protocol,search},localStorage:{getItem(){return disabled?'1':null}},URLSearchParams,AbortController,setTimeout,clearTimeout,fetch:async(url,args)=>{calls.push({url,args});if(fail)throw Error('offline');return {ok:true,json:async()=>response}}};
 vm.runInNewContext(code,ctx);vm.runInNewContext(code,ctx);await new Promise(r=>setImmediate(r));return {el,calls};
}
test('homepage footer shows digits only beside the slogan and counts canonical homepage once',async()=>{
 assert(html.includes('慢慢探索，好好生活。<span id="home-visit-total"'));
 for(const pathname of ['/','/index.html']){const {el,calls}=await run({pathname,hostname:pathname==='/'?'fycun.com':'www.fycun.com',search:'?utm_source=example'});assert.equal(el.textContent,'12345');assert.equal(el.hidden,false);assert.equal(calls.length,1);assert.deepEqual(JSON.parse(calls[0].args.body),{url:'https://www.fycun.com/',isNewUv:false})}
});
test('local previews, other pages, opt-out, failures and invalid counts never display fake totals',async()=>{
 for(const input of [{protocol:'file:'},{pathname:'/learning.html'},{hostname:'example.com'},{disabled:true},{search:'?analytics=off'},{fail:true},{response:{status:'success',data:{page_pv:-1}}}]){const {el}=await run(input);assert.equal(el.hidden,true);assert.equal(el.textContent,'')}
});
