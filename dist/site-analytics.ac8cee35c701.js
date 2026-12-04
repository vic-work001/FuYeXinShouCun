'use strict';
(()=>{
 const id='G-KZG7NYY42L',key='village-analytics-disabled';
 if(window.villageAnalytics)return;
 const q=new URLSearchParams(location.search);
 try{if(q.get('analytics')==='off')localStorage.setItem(key,'1');if(q.get('analytics')==='on')localStorage.removeItem(key);if(localStorage.getItem(key)==='1'){window['ga-disable-'+id]=true;return}}catch{}
 if(!['www.fycun.com','fycun.com'].includes(location.hostname)||location.protocol!=='https:')return;
 const clean=p=>{p=p.replace(/\/index\.html$|\/index$/,'/').replace(/\.html$/,'');return /^[a-zA-Z0-9/_-]*$/.test(p)?p:'/other'};
 const path=clean(location.pathname),page='https://www.fycun.com'+path;
 const text=s=>String(s||'').replace(/\s+/g,' ').trim().slice(0,100);
 let ref='';try{ref=new URL(document.referrer).origin}catch{}
 window.dataLayer=window.dataLayer||[];window.gtag=window.gtag||function(){window.dataLayer.push(arguments)};
 function send(name,params={}){try{window.gtag('event',name,{send_to:id,page_location:page,page_referrer:ref,page_title:text(document.title),...params})}catch{}}
 window.villageAnalytics={measurementId:id};
 window.gtag('js',new Date());window.gtag('config',id,{send_page_view:false,allow_google_signals:false,allow_ad_personalization_signals:false,page_location:page,page_referrer:ref});
 const script=document.createElement('script');script.async=true;script.src='https://www.googletagmanager.com/gtag/js?id='+id;document.head.append(script);
 send('page_view',{page_path:path});
 let active=null,resource=null,pending='direct';
 function content(href,title,entry){const m=String(href).match(/(?:articles\/|cases\/(?:authorized|details)\/)([a-zA-Z0-9_-]+)(?:\.html)?$/);if(!m)return;const cid=m[1].replace(/\.html$/,'');if(cid===active)return;active=cid;send('content_open',{content_id:cid,content_title:text(title),content_group:cid.startsWith('guide-')?cid.split('-')[1]:'articles',entry_position:entry,page_title:text(title)})}
 window.addEventListener('village:article-selected',e=>{content(e.detail?.href,e.detail?.title,pending);pending='history'});
 function resourceInfo(url,name,category=''){try{const u=new URL(url);if(!/^https?:$/.test(u.protocol))return null;const value=u.hostname.replace(/^www\./,'')+u.pathname.replace(/\/$/,'');let h=2166136261;for(const c of value){h^=c.charCodeAt(0);h=Math.imul(h,16777619)}return {resource_id:'r_'+(h>>>0).toString(16),resource_name:text(name),resource_category:text(category),resource_domain:u.hostname}}catch{return null}}
 function inspect(){const reader=document.getElementById('guide-reader');if(reader?.hidden)active=null;const visit=document.getElementById('visit');if(visit&&!visit.hidden&&!resource){resource=resourceInfo(visit.href,document.getElementById('name')?.textContent,document.getElementById('category')?.textContent);if(resource)send('resource_detail_view',resource)}}
 function start(){if(/\/(articles|cases\/(authorized|details))\//.test(path)&&!path.endsWith('/')){const title=document.querySelector('main h1');if(title)content(location.pathname,title.textContent,'direct')}
 inspect();new MutationObserver(inspect).observe(document.querySelector('main')||document.body,{childList:true,subtree:true,attributes:true,attributeFilter:['hidden']});}
 document.addEventListener('click',e=>{
  if(!e.isTrusted||e.button!==0)return;
  const target=e.target instanceof Element?e.target:null;if(!target)return;
  const button=target.closest('button');if(button?.disabled)return;
  if(button?.matches('.save-button')){const was=button.getAttribute('aria-pressed')==='true';setTimeout(()=>{if(!was&&button.getAttribute('aria-pressed')==='true')send('bookmark_add',resource||{content_id:active||path,content_title:text(document.getElementById('article-title')?.textContent||document.querySelector('main h1')?.textContent)})},0);return}
  if(button?.matches('[data-topic],#filters button[data-id]')){if(button.getAttribute('aria-pressed')==='true')return;send('category_select',{category_id:button.dataset.topic||button.dataset.id,category_name:text(button.textContent)});return}
  if(button?.id==='guide-article-next'||button?.id==='guide-article-prev'){pending='adjacent_article';return}
  const a=target.closest('a[href]');if(!a||a.getAttribute('aria-disabled')==='true')return;
  if(a.dataset.article){pending='question_list';return}
  if(a.id==='visit'&&resource){send('resource_outbound_click',resource);return}
  let u;try{u=new URL(a.href)}catch{return}
  const position=a.closest('header')?'top_navigation':a.closest('.saved-dialog')?'favorites':a.closest('#article-body')?'article_recommendation':a.closest('.home-guide-entry,.hero-resource-entry,.home-practice,.home-questions')?'homepage':a.closest('.resource-section')?'resource_directory':'page_link';
  if(a.matches('.resource')){const r=resourceInfo(u.searchParams.get('url'),a.querySelector('strong')?.textContent,a.closest('.resource-section')?.querySelector('h4')?.textContent);if(r)send('resource_card_click',{...r,entry_position:position});return}
  if(['www.fycun.com','fycun.com'].includes(u.hostname)){send('navigation_click',{navigation_title:text(a.textContent),target_path:clean(u.pathname),entry_position:position,...(active?{content_id:active}:{})})}
 },true);
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start,{once:true});else start();
})();
