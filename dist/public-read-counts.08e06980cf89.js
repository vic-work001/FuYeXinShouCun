'use strict';
(()=>{
 if(window.villageReadCounts)return;
 window.villageReadCounts=true;
 const endpoint='https://events.vercount.one/api/v2/log',origin='https://www.fycun.com',requests=new Map();
 const normalize=p=>p.replace(/\/index(?:\.html)?$/,'/').replace(/\.html$/,'').replace(/\/$/,'')||'/';
 const canonical=href=>origin+normalize(new URL(href,location.href).pathname);
 const resourceKey=href=>{const u=new URL(href);if(!/^https?:$/.test(u.protocol))return null;const value=u.hostname.replace(/^www\./,'')+u.pathname.replace(/\/$/,'');let h=2166136261;for(const c of value){h^=c.charCodeAt(0);h=Math.imul(h,16777619)}return origin+'/resources/r_'+(h>>>0).toString(16)};
 const duration=/\s*(?:[·|｜]\s*)?约?\s*\d+\s*分钟(?:阅读|读完)?/g;
 function removeDuration(){for(const meta of document.querySelectorAll('#article-meta,.project-reading-meta'))for(const node of [...meta.childNodes])if(node.nodeType===3){const next=node.textContent.replace(duration,'').trim();if(next!==node.textContent)node.textContent=next}}
 function enabled(){if(location.protocol!=='https:'||!['www.fycun.com','fycun.com'].includes(location.hostname))return false;try{return new URLSearchParams(location.search).get('analytics')!=='off'&&localStorage.getItem('village-analytics-disabled')!=='1'}catch{return true}}
 function getCount(url){if(!requests.has(url)){const controller=new AbortController(),timer=setTimeout(()=>controller.abort(),6500);const request=fetch(endpoint,{method:'POST',headers:{'Content-Type':'application/json'},credentials:'omit',referrerPolicy:'no-referrer',body:JSON.stringify({url,isNewUv:false}),signal:controller.signal}).then(r=>{if(!r.ok)throw Error('count unavailable');return r.json()}).then(json=>{const n=json?.data?.page_pv;if(json.status!=='success'||!Number.isSafeInteger(n)||n<0)throw Error('invalid count');return n}).catch(()=>null).finally(()=>clearTimeout(timer));requests.set(url,request)}return requests.get(url)}
 function mount(anchor,key,label){let el=anchor.querySelector(':scope > .village-read-count');if(!el){el=document.createElement('span');el.className='village-read-count';el.hidden=true;anchor.append(el)}if(el.dataset.counterKey===key)return;el.dataset.counterKey=key;el.hidden=true;el.textContent='';if(!enabled())return;getCount(key).then(n=>{if(n===null||el.dataset.counterKey!==key||!el.isConnected)return;el.textContent=label+' '+n.toLocaleString('zh-CN')+' 次';el.hidden=false})}
 function afterContent(content){let anchor=content.nextElementSibling;if(!anchor?.classList.contains('village-count-footer')){anchor=document.createElement('div');anchor.className='village-count-anchor village-count-footer';content.after(anchor)}return anchor}
 function afterTitle(title){let anchor=title.nextElementSibling;if(!anchor?.classList.contains('village-count-anchor')){anchor=document.createElement('div');anchor.className='village-count-anchor';title.after(anchor)}return anchor}
 let guideKey=null;
 function inspect(){removeDuration();const title=document.querySelector('main h1');if(!title)return;
 const path=normalize(location.pathname),visit=document.getElementById('visit');
 if(path==='/resource'){if(visit&&!visit.hidden&&visit.hasAttribute('href')){try{const key=resourceKey(visit.href);if(key)mount(afterContent(document.querySelector('.detail-body')||document.querySelector('.detail-hero')),key,'浏览')}catch{}}return}
 if(path==='/getting-started'){mount(afterTitle(title),canonical(location.href),'浏览');if(guideKey){const body=document.getElementById('article-body');if(body)mount(afterContent(body),guideKey,'阅读')}return}
 const article=document.querySelector('#article-body,.project-reading-body,#project-reader-content')||/\/(?:articles|cases\/(?:authorized|details))\/[^/]+$/.test(path)&&!path.endsWith('/index');
 const body=document.querySelector('#article-body,.project-reading-body,#project-reader-content');const container=body||document.querySelector('main article');mount(article&&container?afterContent(container):afterTitle(title),canonical(location.href),article?'阅读':'浏览');
 }
 window.addEventListener('village:article-selected',e=>{if(e.detail?.kind==='article'&&/^articles\/guide-[a-z]+-\d{2}\.html$/.test(e.detail.href||'')){guideKey=canonical(new URL('/'+e.detail.href,origin));inspect()}});
 window.addEventListener('village:article-closed',()=>{guideKey=null});
 let queued=false;function schedule(){if(queued)return;queued=true;queueMicrotask(()=>{queued=false;inspect()})}
 function start(){inspect();new MutationObserver(schedule).observe(document.querySelector('main')||document.body,{childList:true,subtree:true,characterData:true,attributes:true,attributeFilter:['hidden','href']})}
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start,{once:true});else start();
})();
