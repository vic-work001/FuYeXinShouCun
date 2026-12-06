(() => {
  'use strict';
  const data=window.careerBoardData;if(!data)return;
  const $=id=>document.getElementById(id);
  const roles=new Map(data.roles.map(r=>[r.id,r]));
  const groups=new Map(data.groups.map(g=>[g.id,g]));
  const names={job:'求职方向',service:'技能接单',business:'独立经营'};
  const params=new URLSearchParams(location.search);
  const state={query:params.get('q')||'',group:groups.has(params.get('group'))?params.get('group'):'',selected:''};
  const dialog=$('job-detail'),tooltip=$('job-tooltip');let timer,hovered,lastTrigger;
  const canHover=matchMedia('(hover:hover) and (pointer:fine)').matches;
  const reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
  function node(tag,cls,text){const n=document.createElement(tag);if(cls)n.className=cls;if(text!==undefined)n.textContent=text;return n;}
  function button(text,fn,cls){const b=node('button',cls,text);b.type='button';b.addEventListener('click',fn);return b;}
  function syncUrl(){const p=new URLSearchParams();if(state.query)p.set('q',state.query);if(state.group)p.set('group',state.group);history.replaceState(null,'',location.pathname+(p.size?'?'+p:'')+location.hash);}
  function matches(r){const words=state.query.toLocaleLowerCase().trim().split(/\s+/).filter(Boolean);const hay=[r.title,...r.aliases,r.what,...r.skills,r.experience,groups.get(r.group).name].join(' ').toLocaleLowerCase();return (!state.group||r.group===state.group)&&words.every(w=>hay.includes(w));}
  function hideTooltip(){clearTimeout(timer);tooltip.hidden=true;if(hovered)hovered.removeAttribute('aria-describedby');hovered=null;}
  function showTooltip(anchor,r){hideTooltip();hovered=anchor;timer=setTimeout(()=>{if(hovered!==anchor||dialog.open)return;tooltip.replaceChildren(node('strong','',r.title),node('p','',r.what),node('p','','可带入：'+r.experience),node('small','','点击查看门槛与学习资源'));tooltip.hidden=false;anchor.setAttribute('aria-describedby','job-tooltip');const box=anchor.getBoundingClientRect();const width=tooltip.offsetWidth,height=tooltip.offsetHeight;tooltip.style.left=Math.max(10,Math.min(innerWidth-width-10,box.left))+'px';let top=box.bottom+8;if(top+height>innerHeight-10)top=Math.max(10,box.top-height-8);tooltip.style.top=top+'px';},220);}
  function buildRow(r){const a=node('a','job-row');a.href='#role='+encodeURIComponent(r.id);a.dataset.role=r.id;a.append(node('span','job-name',r.title),node('span','job-meta',groups.get(r.group).name+(r.type==='service'?' · 服务':r.type==='business'?' · 经营':'')));if(state.selected===r.id)a.classList.add('is-selected');a.addEventListener('click',()=>{lastTrigger=a;hideTooltip();if(location.hash==='#role='+r.id)openDetail(r);});if(canHover){a.addEventListener('mouseenter',()=>showTooltip(a,r));a.addEventListener('mouseleave',hideTooltip);}return a;}
  function render(animate=false){hideTooltip();const board=$('job-board');const filtered=data.roles.filter(matches);board.replaceChildren(...filtered.map(buildRow));
    $('empty-results').hidden=filtered.length>0;board.hidden=!filtered.length;
    const current=state.group?groups.get(state.group).name:'未来高潜力岗位';
    $('selected-category').textContent=current;
    $('result-status').textContent=filtered.length+' 项 · 点击看详情与学习资源';
    $('total-count').textContent=data.roles.length+' 个岗位与服务方向';
    document.querySelectorAll('[data-group]').forEach(b=>{b.setAttribute('aria-pressed',String(state.group===b.dataset.group));b.querySelector('.category-count').textContent=data.roles.filter(r=>!b.dataset.group||r.group===b.dataset.group).length;b.dataset.empty='false';});
    requestAnimationFrame(updateMarker);if(animate&&!reduce){board.getAnimations().forEach(a=>a.cancel());board.animate([{opacity:.55,transform:'translateY(5px)'},{opacity:1,transform:'translateY(0)'}],{duration:220,easing:'ease-out'});}
    $('mobile-category').value=state.group;
    $('job-search').placeholder=state.group?'在“'+current+'”中搜索岗位或技能':'搜索未来高潜力岗位、技能，如：剪辑、RAG、家电清洗';syncUrl();
  }
  function reset(){state.query='';$('job-search').value='';render();$('job-search').focus();}
  function selectGroup(id){state.group=groups.has(id)?id:'';state.query='';$('job-search').value='';if(!new URLSearchParams(location.hash.slice(1)).has('role'))history.replaceState(null,'',location.pathname+location.search);render(true);const top=Math.max(0,document.querySelector('.board-toolbar').getBoundingClientRect().top+scrollY-15);if(scrollY>top)scrollTo({top,behavior:reduce?'instant':'smooth'});}
  function updateMarker(){const track=document.querySelector('.category-buttons'),selected=track.querySelector('[aria-pressed="true"]');if(!selected)return;const marker=track.querySelector('.category-selection');marker.style.height=Math.max(28,selected.offsetHeight-18)+'px';marker.style.transform='translateY('+(selected.offsetTop+9)+'px)';requestAnimationFrame(()=>track.classList.add('marker-ready'));}
  function section(root,title,text,cls=''){const s=node('section','detail-section '+cls);s.append(node('h3','',title),node('p','',text));root.append(s);return s;}
  function openDetail(r){hideTooltip();state.selected=r.id;document.querySelectorAll('.job-row').forEach(a=>a.classList.toggle('is-selected',a.dataset.role===r.id));const body=$('job-detail-body');body.replaceChildren(node('p','detail-eyebrow',groups.get(r.group).name));const h=node('h2','',r.title);h.id='job-detail-title';h.tabIndex=-1;body.append(h,node('p','detail-summary',r.what));const mode=node('div','entry-modes');r.modes.forEach(m=>mode.append(node('span','',names[m])));body.append(mode);
    section(body,'可以带入哪些经验',r.experience);
    const skills=node('section','detail-section');skills.append(node('h3','','需要补哪些技能'));const ul=node('ul','skill-chips');r.skills.forEach(s=>ul.append(node('li','',s)));skills.append(ul);body.append(skills);
    section(body,'进入前，先看清门槛',r.barrier);
    if(r.topics.includes('async'))section(body,'协作方式需要核对','这类任务可探索文字与异步交付；是否远程、在线时段、会议频率和修改次数，由具体岗位或客户要求决定。');
    const learning=node('section','detail-section learning-section');learning.append(node('h3','','从哪里开始学'),node('p','learning-intro','按上面的技能，从资源导航里选一个入口开始。'));
    r.learning.forEach(res=>{const a=node('a','learning-resource');const destination=new URL(res.href,location.href);destination.searchParams.set('careerRole',r.id);destination.searchParams.set('careerTitle',r.title);a.href=destination.href;a.target='_blank';a.rel='noopener';a.setAttribute('aria-label',res.name+'，'+res.purpose+'，新标签页打开资源介绍');a.append(node('strong','',res.name+' ↗'),node('small','',res.kind),node('p','',res.purpose),node('p','resource-description',res.description));learning.append(a);});
    learning.append(node('p','learning-gap',r.learningGap));const sectionId={'AI学习':'ai','计算机学习':'computing','英语学习':'english','高校公开课':'university','综合平台':'general'}[r.section]||'general';const more=node('a','learning-more','到资源导航 · '+r.section+'继续找 ↗');more.href='index.html#section-side-'+sectionId;more.target='_blank';more.rel='noopener';learning.append(more);body.append(learning);
    section(body,'学完后，先做一次小验证',r.trial,'practice-box');
    const peers=data.roles.filter(x=>x.group===r.group&&x.id!==r.id).slice(0,3);if(peers.length){const related=node('section','detail-section');related.append(node('h3','','也可以看看'));const links=node('div','related-roles');peers.forEach(p=>{const a=node('a','learning-more',p.title+' →');a.href='#role='+p.id;links.append(a);});related.append(links);body.append(related);}
    const copy=button('复制这个岗位的链接',async()=>{try{await navigator.clipboard.writeText(location.href);$('detail-feedback').textContent='链接已复制。';}catch{$('detail-feedback').textContent='复制未完成，可以从浏览器地址栏复制链接。';}},'detail-link-button');body.append(copy);const feedback=node('p','detail-feedback');feedback.id='detail-feedback';feedback.setAttribute('role','status');body.append(feedback,node('p','detail-footnote','这是一份岗位与服务探索目录。名称、进入方式与要求以实际工作为准，学习链接不代表培训背书或录用承诺。'));
    if(!dialog.open)dialog.showModal();dialog.scrollTop=0;document.body.style.overflow='hidden';h.focus({preventScroll:true});
  }
  function restoreFocus(){document.body.style.overflow='';const current=document.querySelector('.job-row[data-role="'+state.selected+'"]');if(lastTrigger&&lastTrigger.isConnected)lastTrigger.focus({preventScroll:true});else if(current)current.focus({preventScroll:true});else $('job-search').focus({preventScroll:true});}
  function closeDetail(){if(dialog.open)dialog.close();if(new URLSearchParams(location.hash.slice(1)).has('role'))history.replaceState(null,'',location.pathname+location.search);restoreFocus();}
  function route(){const p=new URLSearchParams(location.hash.slice(1));const id=p.get('role');if(id&&roles.has(id))openDetail(roles.get(id));else{if(dialog.open){dialog.close();restoreFocus();}if(id)$('result-status').textContent='没有找到这个岗位，请使用搜索重新查找。';}}
  $('job-search').value=state.query;$('job-search').addEventListener('input',e=>{state.query=e.target.value;render();});$('empty-reset').addEventListener('click',reset);
  document.querySelectorAll('[data-group]').forEach(b=>b.addEventListener('click',()=>selectGroup(b.dataset.group)));
  $('mobile-category').addEventListener('change',e=>selectGroup(e.target.value));
  $('close-detail').addEventListener('click',closeDetail);dialog.addEventListener('cancel',e=>{e.preventDefault();closeDetail();});dialog.addEventListener('click',e=>{if(e.target===dialog){const r=dialog.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)closeDetail();}});
  addEventListener('hashchange',route);addEventListener('popstate',()=>{const p=new URLSearchParams(location.search);state.query=p.get('q')||'';state.group=groups.has(p.get('group'))?p.get('group'):'';$('job-search').value=state.query;render();route();});addEventListener('scroll',hideTooltip,{passive:true});addEventListener('resize',()=>{hideTooltip();updateMarker();});new ResizeObserver(updateMarker).observe(document.querySelector('.category-buttons'));
  if(location.hash.startsWith('#group-')){const legacy=location.hash.slice(7);if(groups.has(legacy))state.group=legacy;history.replaceState(null,'',location.pathname+location.search);}render();route();
})();
