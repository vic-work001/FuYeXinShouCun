(()=>{
const cats=['内容与知识产品','设计与专业服务','商品与电商','本地与体验服务','软件与数字工具','经营与起步方法'],kinds=['项目案例','失败与调整','实操方法'];
const query=document.querySelector('#catalog-query'),grid=document.querySelector('#catalog-grid'),status=document.querySelector('#catalog-status'),pages=document.querySelector('#catalog-pages');
let data=[],kind='',category='',page=1,indexLoading=false,indexFailed=false;
const make=(tag,text,cls)=>{const e=document.createElement(tag);e.textContent=text;if(cls)e.className=cls;return e};
function controls(id,values,selected,onChange){const host=document.querySelector(id);host.replaceChildren();for(const value of ['',...values]){const b=make('button',value||'全部');b.type='button';b.setAttribute('aria-pressed',String(selected===value));b.onclick=()=>{onChange(value);page=1;draw()};host.append(b)}}
function loadIndex(){if(window.fycunSearchIndex||indexLoading)return;indexLoading=true;indexFailed=false;const script=document.createElement('script');script.src=new URL('unified-search.js',new URL('cases/',document.baseURI)).href;script.onload=()=>{indexLoading=false;indexFailed=!window.fycunSearchIndex;draw()};script.onerror=()=>{indexLoading=false;indexFailed=true;draw()};document.head.append(script)}
function draw(){
 const terms=query.value.trim().toLocaleLowerCase().split(/\s+/).filter(Boolean);
 const matches=data.filter(x=>(!kind||x.kind===kind)&&(!category||x.category===category)&&terms.every(t=>(x.title+' '+x.name+' '+x.summary+' '+x.tags.join(' ')+' '+(window.fycunSearchIndex?.[x.url]||'')).toLocaleLowerCase().includes(t)));
 const count=Math.max(1,Math.ceil(matches.length/12));page=Math.min(page,count);
 controls('#catalog-kinds',kinds,kind,v=>kind=v);controls('#catalog-categories',cats,category,v=>category=v);grid.replaceChildren();
 for(const x of matches.slice((page-1)*12,page*12)){const a=make('a','','catalog-card');a.href=x.url;a.append(make('small',(x.format||x.kind)+' · '+x.category),make('h2',x.title),make('p',x.summary));if(x.tags.length)a.append(make('span',x.tags.join(' · '),'catalog-tags'));grid.append(a)}
 if(!matches.length)grid.append(make('p','暂时没有找到相关内容，试试其他关键词或清除筛选。','catalog-empty'));
 status.textContent=matches.length+' 篇文章'+(matches.length?' · 第 '+page+' / '+count+' 页':'')+(terms.length&&indexLoading?' · 正在搜索全文…':terms.length&&indexFailed?' · 全文暂不可用，当前按标题、摘要和标签查找':'');
 pages.replaceChildren();if(count>1){const prev=make('button','上一页'),next=make('button','下一页');prev.disabled=page===1;next.disabled=page===count;prev.onclick=()=>{page--;draw();grid.scrollIntoView({block:'start'})};next.onclick=()=>{page++;draw();grid.scrollIntoView({block:'start'})};pages.append(prev,make('span',page+' / '+count),next)}
 const u=new URL(location.href);for(const [key,value]of Object.entries({q:query.value,type:kind,category,page:page>1?String(page):''})){if(value)u.searchParams.set(key,value);else u.searchParams.delete(key)}history.replaceState(null,'',u)
}
Promise.resolve(window.fycunCatalog).then(rows=>{data=rows;const params=new URL(location.href).searchParams;query.value=params.get('q')||'';kind=kinds.includes(params.get('type'))?params.get('type'):'';category=cats.includes(params.get('category'))?params.get('category'):'';const n=Number(params.get('page'));page=Number.isSafeInteger(n)&&n>0?n:1;const hash=location.hash.match(/^#type-(\d)$/);if(hash)category=cats[[4,2,0,1,3,5][Number(hash[1])]]||'';document.querySelector('.catalog-controls').hidden=false;query.oninput=()=>{page=1;if(query.value.trim())loadIndex();draw()};document.querySelector('#catalog-reset').onclick=()=>{query.value='';kind='';category='';page=1;draw()};if(query.value.trim())loadIndex();draw()}).catch(()=>{query.disabled=true;status.textContent+=' · 搜索暂不可用，可继续浏览下方文章。'})
})();
