'use strict';
const id=new URLSearchParams(location.search).get('id'),article=routeArticles[id];
if(article)location.replace('articles/'+encodeURIComponent(id)+'.html'+(new URLSearchParams(location.search).has('node')?'?node='+encodeURIComponent(new URLSearchParams(location.search).get('node')):''));
const body=document.querySelector('#article-body'),toc=document.querySelector('#article-toc');
function inline(element,text){const pieces=text.split(/(\*\*[^*]+\*\*)/g);for(const piece of pieces){const n=piece.startsWith('**')?document.createElement('strong'):document.createTextNode(piece);if(n.nodeType===1)n.textContent=piece.slice(2,-2);element.append(n)}}
if(!article){document.querySelector('#article-title').textContent='暂未找到这篇文章';body.textContent='请返回知识库选择文章。';document.querySelector('.article-end').hidden=true}else{
 document.title=article.title+' · 副业新手村';document.querySelector('#article-title').textContent=article.title;
 document.querySelector('#article-meta').textContent='';let heading=0;
 for(const part of article.content.split(/(```[\s\S]*?```)/g)){
  if(part.startsWith('```')){if(part.startsWith('```mermaid')){const labels=[...part.matchAll(/\["([^"\]]+)"\]/g)].map(m=>m[1]);if(labels.length){const list=document.createElement('ol');list.className='action-path';for(const text of labels){const li=document.createElement('li');li.textContent=text;list.append(li)}body.append(list)}}else{const pre=document.createElement('pre');pre.textContent=part.replace(/^```[^\n]*\n/,'').replace(/```$/,'');body.append(pre)}continue}
  for(const block of part.split(/\n\s*\n/)){if(!block.trim())continue;if(/^#{1,4}\s/.test(block)){const h=document.createElement('h2');h.id='section-'+(++heading);h.textContent=block.replace(/^#{1,4}\s+/,'');body.append(h);const a=document.createElement('a');a.href='#'+h.id;a.textContent=h.textContent;toc.append(a)}else if(/^\d+\.\s/.test(block)||/^[-*]\s/.test(block)){const list=document.createElement(/^\d/.test(block)?'ol':'ul');for(const line of block.split('\n').filter(l=>l.trim())){const li=document.createElement('li');inline(li,line.replace(/^(?:\d+\.|[-*])\s+/,''));list.append(li)}body.append(list)}else{const p=document.createElement('p');inline(p,block.replace(/^>\s?/gm,''));if(block.startsWith('>'))p.className='article-quote';body.append(p)}}
 }
 const related=document.querySelector('#related');const group=article.source?.split('/')[0];const entries=Object.entries(routeArticles).filter(([key,a])=>key!==id&&a.source?.split('/')[0]===group).slice(0,3);if(entries.length){const h=document.createElement('h2');h.textContent='继续读';related.append(h);for(const [key,a] of entries){const link=document.createElement('a');link.href='article.html?id='+key;link.textContent=a.title+' →';related.append(link)}}
}

const fromNode=Number(new URLSearchParams(location.search).get('node'));if(Number.isInteger(fromNode)&&fromNode>=1&&fromNode<=27){const back=document.querySelector('.article-breadcrumb a');back.href='learning.html#node='+fromNode+'&tab=method';back.textContent='← 回到刚才的问题';document.querySelectorAll('#related a').forEach(a=>a.href+='&node='+fromNode)}
