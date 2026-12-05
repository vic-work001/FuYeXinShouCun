'use strict';
(()=>{
 const root=new URL('index.html',document.currentScript.src),key='village-saved-v1';
 const resolve=href=>new URL(href,root).href;
 function read(){try{const data=JSON.parse(localStorage.getItem(key)||'[]');if(!Array.isArray(data))return [];return data.filter(x=>x&&typeof x.title==='string'&&['article','resource'].includes(x.kind)&&typeof x.href==='string'&&/^(?:articles\/[a-zA-Z0-9_-]+(?:\.html)?$|cases\/(?:authorized|details|stories)\/[a-zA-Z0-9_-]+(?:\.html)?$|resource(?:\.html)?\?)/.test(x.href)&&!/[\\]/.test(x.href)).slice(0,500)}catch{return []}}
 let saved=read();
 function persist(items){try{localStorage.setItem(key,JSON.stringify(items));saved=items;return true}catch{alert('浏览器暂时无法保存收藏，请检查是否允许本地存储。');return false}}
 const el=(tag,text,cls)=>{const n=document.createElement(tag);if(text)n.textContent=text;if(cls)n.className=cls;return n};
 const main=document.querySelector('main');if(!main)return;
 const bar=el('div',null,'return-tools'),collection=el('button','我的收藏','return-button');
 collection.type='button';bar.append(collection);main.prepend(bar);
 const status=el('span',null,'return-status');status.setAttribute('role','status');bar.append(status);
 let saveButton=null,current=null;
 function refresh(){collection.textContent=saved.length?'我的收藏（'+saved.length+'）':'我的收藏';if(saveButton&&current){const active=saved.some(x=>x.href===current.href);saveButton.textContent=active?'已收藏 · 点击取消':current.kind==='resource'?'收藏这个资源':'收藏这篇文章';saveButton.setAttribute('aria-pressed',String(active))}}
 function bind(item,target){current=item;saveButton=el('button',null,'return-button save-button');saveButton.type='button';target.after(saveButton);saveButton.onclick=()=>{const active=saved.some(x=>x.href===item.href);if(!active&&saved.length>=500){status.textContent='收藏已达500条，请先移除暂时不用的内容。';return}if(persist(active?saved.filter(x=>x.href!==item.href):[item,...saved])){refresh();status.textContent=active?'已取消收藏':'已保存，可从“我的收藏”找回。'}};refresh()}
 function show(){
  const dialog=el('dialog',null,'saved-dialog'),heading=el('h2','我的收藏'),intro=el('p','保存在当前浏览器。清除网站数据或更换设备后，收藏不会同步。','saved-note'),close=el('button','关闭','return-button'),list=el('div');
  heading.id='saved-heading';dialog.setAttribute('aria-labelledby',heading.id);close.type='button';close.onclick=()=>dialog.close();dialog.append(heading,intro,close,list);
  function draw(){list.replaceChildren();if(!saved.length){list.append(el('p','还没有收藏。打开资源介绍或文章，点击收藏，下次就能从这里找回。','saved-empty'));return}for(const item of saved){const row=el('div',null,'saved-row'),link=el('a',item.title),kind=el('small',item.kind==='resource'?'资源':'文章'),remove=el('button','移除','saved-remove');link.href=/^articles\/guide-[a-z]+-\d{2}(?:\.html)?$/.test(item.href)?resolve('getting-started.html?article='+item.href.replace(/^articles\/guide-/, '').replace(/\.html$/, '')+'#reader'):resolve(item.href);remove.type='button';remove.setAttribute('aria-label','移除收藏：'+item.title);remove.onclick=()=>{if(persist(saved.filter(x=>x.href!==item.href))){draw();refresh();(list.querySelector('button')||close).focus()}};row.append(kind,link,remove);list.append(row)}}
  draw();document.body.append(dialog);dialog.addEventListener('close',()=>{dialog.remove();collection.focus({preventScroll:true})},{once:true});dialog.showModal();
 }
 collection.onclick=show;
 const path=decodeURIComponent(location.pathname),article=path.includes('/articles/')||((path.includes('/cases/authorized/')||path.includes('/cases/details/')||path.includes('/cases/stories/'))&&!/\/(?:index(?:\.html)?)?$/.test(path));
 if(article){const title=document.querySelector('main h1'),meta=document.querySelector('#article-meta,.project-reading-meta');if(title){const href=path.slice(path.indexOf('/articles/')>=0?path.indexOf('/articles/')+1:path.indexOf('/cases/')+1);bind({kind:'article',title:title.textContent.trim(),href},meta||title)}}
 if(/\/resource(?:\.html)?$/.test(path)){
  const name=document.querySelector('#name'),visit=document.querySelector('#visit');
  const add=()=>{if(!name||!visit||visit.hidden||saveButton)return;const q=new URLSearchParams(location.search),label=q.get('name'),url=q.get('url');if(!label||!url)return;bind({kind:'resource',title:name.textContent.trim(),href:'resource.html?'+new URLSearchParams({name:label,url})},visit)};
  if(name&&visit){const observer=new MutationObserver(()=>{add();if(saveButton)observer.disconnect()});observer.observe(name,{childList:true,subtree:true});observer.observe(visit,{attributes:true,attributeFilter:['hidden']});add()}
 }
 let place=null,tab='method';try{place=Number(localStorage.getItem('village-reading-place'));const t=localStorage.getItem('village-reading-tab');if(['method','example','pitfall'].includes(t))tab=t}catch{}
 if(place&&Number.isInteger(place)&&place>=1&&place<=27&&!/\/learning(?:\.html)?$/.test(path)){const next=el('a','继续上次阅读 · 第'+place+'个问题','return-button');next.href=resolve('learning.html#node='+place+'&tab='+tab);bar.prepend(next)}
 window.addEventListener('village:article-selected',e=>{const item=e.detail,meta=document.getElementById('article-meta');if(!meta||!item||item.kind!=='article'||typeof item.title!=='string'||!/^articles\/guide-[a-z]+-\d{2}\.html$/.test(item.href))return;saveButton?.remove();bind({kind:'article',title:item.title,href:item.href},meta)});
 window.addEventListener('storage',e=>{if(e.key===key){saved=read();refresh()}});
 refresh();
})();
