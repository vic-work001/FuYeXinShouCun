const groups=[
{id:'gov',name:'政务信息',desc:'先照顾好生活的基本盘',icon:'♧',items:[['失业登记','官方入口 · 按参保地与常住地要求办理','https://www.12333.gov.cn/','官方'],['灵活就业社保','查询参保服务 · 缴费标准以当地为准','https://si.12333.gov.cn/','官方'],['职业能力探索','国家大学生就业服务 · 适合毕业生','https://www.ncss.cn/','官方'],['劳动维权渠道','12333 咨询 · 保留合同与工资记录','https://www.12333.gov.cn/','官方']]},
{id:'jobs',name:'求职渠道',desc:'找一份工作，也找一种生活方式',icon:'⌑',items:[['BOSS 直聘','国内全职 · 入职前核实公司与合同','https://www.zhipin.com/'],['电鸭社区','远程与外包 · 适合有作品或经验的人','https://eleduck.com/'],['Remote OK','海外远程 · 留意英语和时区要求','https://remoteok.com/'],['Upwork','国际自由职业 · 注意平台费用与收款','https://www.upwork.com/']]},
{id:'side',name:'技能学习',desc:'学会一项技能，积累自己的作品',icon:'⌂',items:[['编程入门','按项目练习，逐步积累作品','https://www.freecodecamp.org/chinese/'],['设计基础','从设计基础与练习开始','https://www.canva.cn/learn/'],['开放课程','探索适合自己的学习方向','https://www.icourse163.org/'],['技能练习计划','把目标拆成小练习，定期复盘','#practice','练习']]},
{id:'tools',name:'工具推荐',desc:'让重复的事省一点力',icon:'⚒',items:[['超级简历','简历编辑 · 导出前确认付费规则','https://www.wondercv.com/'],['Kimi','AI 阅读与整理 · 重要信息自行核实','https://www.kimi.com/'],['k6 压测工具','面向开发者 · 仅测试获授权的系统','https://grafana.com/oss/k6/'],['飞书文档','写作与协作 · 留意文档分享权限','https://www.feishu.cn/product/docs']]},
{id:'books',name:'技能书籍',desc:'把眼前的路，走得更踏实一点',icon:'▤',items:[['《原子习惯》','适合想建立日常习惯的人 · 购书检索','https://search.jd.com/Search?keyword=原子习惯'],['《金字塔原理》','适合练习表达与梳理思路的人 · 购书检索','https://search.jd.com/Search?keyword=金字塔原理'],['《精益创业》','适合先验证项目再投入的人 · 购书检索','https://search.jd.com/Search?keyword=精益创业'],['免费学习路线','freeCodeCamp · 编程入门，按项目练习','https://www.freecodecamp.org/chinese/']]}];
// Display categories in the requested order.
const jobsGroup=groups.find(g=>g.id==='jobs');jobsGroup.name='副业渠道';jobsGroup.desc='接单、远程与自由职业的起点';
groups.splice(groups.findIndex(g=>g.id==='books'),1);
const sitesGroup={id:'sites',name:'资源网站',desc:'收藏值得反复打开的资源入口',items:[['免费编程学习','课程与项目练习','https://www.freecodecamp.org/chinese/'],['开放课程平台','查找感兴趣的学习内容','https://www.icourse163.org/'],['远程工作社区','了解远程与自由职业机会','https://eleduck.com/'],['协作文档工具','整理与分享自己的资料','https://www.feishu.cn/product/docs']]};
groups.push(sitesGroup);const categoryOrder=['jobs','side','sites','tools','books','gov'];groups.sort((a,b)=>categoryOrder.indexOf(a.id)-categoryOrder.indexOf(b.id));
groups.find(g=>g.id==='tools').items.push(['稿定设计','海报、封面和模板设计工具；创作者合作另按官方要求申请','https://www.gaoding.com/']);
// Layout preview: preserve original resources and append clearly labeled samples.
for(const g of groups){if(['jobs','side','sites','tools'].includes(g.id))continue;const originals=[...g.items];g.items=Array.from({length:['books','gov'].includes(g.id)?8:16},(_,i)=>{const item=[...originals[i%originals.length]];if(i>=originals.length){item[0]+=' · 示例 '+(i-originals.length+1);item[1]='重复数据，仅供布局预览 · '+item[1]}return item})}
jobsGroup.sections=channelSections;jobsGroup.items=channelSections.flatMap(section=>section.items.map(item=>[...item,'',section.name]));
const learningGroup=groups.find(g=>g.id==='side');learningGroup.sections=learningSections;learningGroup.items=learningSections.flatMap(section=>section.items.map(item=>[...item,'',section.name]));
sitesGroup.sections=resourceSections;sitesGroup.items=resourceSections.flatMap(section=>section.items.map(item=>[...item,'',section.name]));
// Keep a shuffled order per browser; filtering does not reshuffle.
function browserMediaOrder(items){const key='village-order-v2-'+items.map(i=>i[0]).sort().join('|');let names;try{names=JSON.parse(localStorage.getItem(key))}catch{}if(!Array.isArray(names))names=[];const valid=new Set(items.map(i=>i[0]));names=names.filter((n,i)=>valid.has(n)&&names.indexOf(n)===i);const added=items.map(i=>i[0]).filter(n=>!names.includes(n));for(let i=added.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[added[i],added[j]]=[added[j],added[i]]}names.push(...added);try{localStorage.setItem(key,JSON.stringify(names))}catch{}return names.map(n=>items.find(i=>i[0]===n))}
const hotGroup=groups.find(g=>g.id==='tools');hotGroup.name='全网热榜';hotGroup.desc='各平台热点、榜单与趋势查询入口';hotGroup.sections=hotSections.map(section=>({...section,items:browserMediaOrder(section.items)}));hotGroup.items=hotGroup.sections.flatMap(section=>section.items);
// Promote media resources to their own top-level category.
const mediaSection=resourceSections.find(section=>section.id==='media');
if(mediaSection){sitesGroup.sections=sitesGroup.sections.filter(section=>section.id!=='media');sitesGroup.items=sitesGroup.sections.flatMap(section=>section.items);const mediaGroup={id:'media',name:'自媒体运营',desc:'运营方法、营销案例与科技商业资讯',items:mediaSection.items};const hotIndex=groups.findIndex(group=>group.id==='tools');groups.splice(hotIndex,0,mediaGroup)}
// Sourcing has its own top-level menu directly below resources.
const sourcingSection=resourceSections.find(section=>section.id==='sourcing');
if(sourcingSection){sitesGroup.sections=sitesGroup.sections.filter(section=>section.id!=='sourcing');sitesGroup.items=sitesGroup.sections.flatMap(section=>section.items);groups.splice(groups.findIndex(group=>group.id==='sites')+1,0,{id:'sourcing',name:'进货摆摊',desc:'批发货源、选品与厂家询价入口',items:sourcingSection.items})}
const pixelPaths={sourcing:'M2 2h12v3H2zM1 5h14v2H1zM3 8h2v5h6V8h2v7H3zM6 8h4v2H6z',media:'M2 2h12v12H2zM4 4v3h3V4zM9 4h3v2H9zM9 8h3v2H9zM4 9h3v3H4zM9 11h3v1H9z',gov:'M4 2h8v2H4zM2 4h12v2H2zM3 7h2v6H3zM7 7h2v6H7zM11 7h2v6h-2zM1 14h14v2H1z',sites:'M2 2h12v12H2zM4 4v8h8V4zM5 5h6v2H5zM5 9h6v2H5z',jobs:'M5 2h6v2H5zM3 4h10v2H3zM1 6h14v8H1zM3 8v4h10V8zM7 7h2v3H7z',side:'M1 3h6v2H3v8h4v2H1zM9 3h6v12H9v-2h4V5H9zM7 4h2v12H7z',tools:'M2 1h3v2H4v3h3V5h2v3L5 12H3v2H1v-3l5-5H2zM10 9h2v2h2v2h1v2h-3v-2h-2z',books:'M2 1h11v2H4v10h9v2H2zM5 4h7v2H5zM5 8h7v2H5z'};function pixelIcon(id){return '<svg class="pixel-icon" viewBox="0 0 16 16" aria-hidden="true"><path fill-rule="evenodd" d="'+pixelPaths[id]+'"/></svg>'}
groups.find(group=>group.id==='gov').items.unshift(['一图知晓 · 政务图解','200条官方图解与视频入口，按就业、社保、权益及培训分类','policy-guides.html']);
const expandedGroups=new Set();
const $=s=>document.querySelector(s);const requestedCategory=new URLSearchParams(location.search).get('category');let selected=groups.some(group=>group.id===requestedCategory)?requestedCategory:'all';const search=$('#search');
function render(){
 const q=search.value.trim().toLowerCase();let count=0;$('#cards').replaceChildren();
 for(const g of groups){
  if(selected!=='all'&&selected!==g.id)continue;
  const sections=g.sections||[{id:g.id,name:'',items:g.items}];
  const visible=sections.map(section=>({...section,items:section.items.filter(i=>[g.name,section.name,...i.slice(0,2)].join(' ').toLowerCase().includes(q))})).filter(section=>section.items.length);
  if(!visible.length)continue;
  const total=visible.reduce((n,section)=>n+section.items.length,0);count+=total;
  const card=document.createElement('article');card.className='card';card.id='category-'+g.id;
  card.innerHTML=`<div class="card-head"><span class="card-icon" aria-hidden="true">${pixelIcon(g.id)}</span><div><h3>${g.name}</h3><p>${g.desc}</p></div><small>${total} 个入口</small></div>`;
  if(g.id==='jobs'){const note=document.createElement('p');note.className='channel-note';note.textContent='按使用场景整理，不作流量排名。部分入口需登录；未验证注册、接单与提现流程。';card.append(note)}
  for(const section of visible){
   const key=g.id+'-'+section.id,wrap=document.createElement('section');wrap.className='resource-section';wrap.id='section-'+key;
   if(expandedGroups.has(key)||q)wrap.classList.add('expanded');
   if(section.name){const h=document.createElement('h4');h.textContent=section.name+' · '+section.items.length;wrap.append(h)}
   const links=document.createElement('div');links.className='links';
   for(const [name,note,url,tag] of section.items){const a=document.createElement('a');a.className='resource';a.href=url;
    if(/^https?:\/\//i.test(url)){a.href='resource.html?name='+encodeURIComponent(name)+'&url='+encodeURIComponent(url);a.target='_blank';a.rel='noopener noreferrer';a.setAttribute('aria-label',name+'（新窗口查看介绍）')}
    else if(url==='policy-guides.html'){a.target='_blank';a.rel='noopener noreferrer'}
    else if(url==='#practice'||url==='#risk')a.addEventListener('click',e=>{e.preventDefault();openDialog(url==='#practice'?'practice':'risk')});else{a.removeAttribute('href');a.setAttribute('aria-disabled','true')}
    const strong=document.createElement('strong');strong.textContent=name;if(typeof siteLogos!=='undefined'&&siteLogos[name]){const logo=document.createElement('img');logo.className='site-logo';logo.src=siteLogos[name];logo.alt='';logo.width=22;logo.height=22;logo.loading='lazy';logo.onerror=()=>logo.remove();strong.prepend(logo)}if(tag){const t=document.createElement('span');t.className='tag';t.textContent=tag;strong.append(t)}const small=document.createElement('small');small.textContent=note;a.append(strong,small);links.append(a)
   }wrap.append(links);
   if(section.items.length>4){const toggle=document.createElement('button');toggle.type='button';toggle.className='mobile-expand';const expanded=expandedGroups.has(key)||!!q;toggle.textContent=expanded?'收起资源':'展开全部 · 共 '+section.items.length+' 个';toggle.hidden=!!q;toggle.setAttribute('aria-expanded',String(expanded));toggle.setAttribute('aria-controls',wrap.id);toggle.onclick=()=>{if(expandedGroups.has(key))expandedGroups.delete(key);else expandedGroups.add(key);render();if(expanded)document.getElementById('section-'+key)?.scrollIntoView({block:'nearest'})};wrap.append(toggle)}card.append(wrap)
  }$('#cards').append(card)
 }
 $('#count').textContent=`${count} 个摊位 · 其他类目含示例数据`;$('#empty').hidden=count>0;$('#clear').hidden=!search.value;document.querySelectorAll('#filters button').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.id===selected)))
}
for(const g of [{id:'all',name:'全部资源'},...groups]){const b=document.createElement('button');b.textContent=g.name;b.dataset.id=g.id;b.onclick=()=>{selected=g.id;render();requestAnimationFrame(()=>{const target=selected==='all'?$('#cards'):document.getElementById('category-'+selected);if(!target)return;const menuHeight=0;const top=target.getBoundingClientRect().top+window.scrollY-menuHeight-16;window.scrollTo({top:Math.max(0,top),behavior:window.matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'});target.setAttribute('tabindex','-1');target.focus({preventScroll:true})})};$('#filters').append(b)}search.addEventListener('input',render);$('#clear').onclick=()=>{search.value='';render();search.focus()};$('#reset').onclick=()=>{selected='all';search.value='';render()};document.addEventListener('keydown',e=>{if(e.key==='/'&&!['INPUT','TEXTAREA'].includes(document.activeElement.tagName)&&!$('#dialog').open){e.preventDefault();search.focus()}});
$('#search-submit').onclick=()=>{render();$('#resources').scrollIntoView({behavior:'smooth',block:'start'})};search.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();$('#search-submit').click()}});
const dialogs={learning:['副业学习','学习内容正在整理中，先从资源导航里的技能学习开始。'],projects:['副业项目','项目内容正在整理中，后续会在这里展示。'],encourage:['相互鼓励','今天走一小步，也值得给自己一点鼓励。','交流功能正在准备中。'],practice:['技能练习计划','选定一项技能，每周做一个小作品，记录遇到的问题并复盘。'],rest:['晚憩台','今天不用急着解决所有事情。放下手机，喝口水，看看窗外。','晚憩台的独立页面正在准备中。这里会留给休息、随笔和一些不必追赶的时刻。'],about:['关于副业新手村','这里是一份面向求职者与副业新手的资源导航。先保障生活，再探索新的可能。','我们整理入口与使用提醒，不承诺收入，不提供岗位担保。愿你找到适合自己的节奏。'],contact:['联系村子','联系邮箱尚未设置。站主补充真实邮箱后，此处将提供邮件入口。','如果某个外部链接暂时打不开，可直接访问对应平台官网。'],ads:['广告说明','当前页面未设置付费排名，尚未接入 CPS 佣金链接。','今后如含广告或 CPS 佣金链接，会在对应位置明确标注。'],legal:['免责声明','本网站提供资源索引与一般信息，不构成就业、投资或法律意见，也不保证外部平台的服务与交易结果。','政策、费用与平台规则可能变化，请以官方最新信息为准。涉及付款、合同与个人资料时，请自行核实。备案信息须由站主完成真实备案后填写。'],risk:['新手避坑清单','① 不为获得岗位支付押金、培训贷或解冻费。② 不参与刷单、返利或出租账号。③ 不相信保收益、稳赚不赔的承诺。','④ 接单前写清范围、交付与验收，按阶段结算。⑤ 不把身份证、验证码交给陌生人。⑥ 先用小项目验证需求，再决定是否投入。']};
let dialogOrigin=null,dialogScroll={x:0,y:0};
function restoreDialogScroll(){window.scrollTo({left:dialogScroll.x,top:dialogScroll.y,behavior:'instant'})}
function openDialog(key){if(!dialogs[key])return;dialogOrigin=document.activeElement;dialogScroll={x:window.scrollX,y:window.scrollY};const [title,...paras]=dialogs[key];$('#dialog-title').textContent=title;$('#dialog-body').replaceChildren(...paras.map(t=>{const p=document.createElement('p');p.textContent=t;return p}));$('#dialog').showModal();$('#close').focus({preventScroll:true});restoreDialogScroll();requestAnimationFrame(restoreDialogScroll)}
$('#dialog').addEventListener('close',()=>{dialogOrigin?.focus({preventScroll:true});restoreDialogScroll()});document.querySelectorAll('[data-dialog]').forEach(b=>b.onclick=()=>openDialog(b.dataset.dialog));$('#close').onclick=()=>$('#dialog').close();$('#dialog').addEventListener('click',e=>{if(e.target===$('#dialog')){const r=e.target.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)e.target.close()}});render();
