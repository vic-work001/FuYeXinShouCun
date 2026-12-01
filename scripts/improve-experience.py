"""Apply the approved UX improvements to the current static site."""
from pathlib import Path
import re,json,html,posixpath
root=Path(__file__).resolve().parents[1];dist=root/'dist';esc=html.escape
meta_path=root/'docs/授权内容整理/归类与状态.json';records=json.loads(meta_path.read_text());rewrites=json.loads((root/'docs/项目文章/新手版改写.json').read_text())
card_data_path=root/'docs/project-card-details.json';card_data=json.loads(card_data_path.read_text())
policy_re=re.compile('法律|法规|法条|价格欺诈|标价|年报|私人账户|雇第一个|雇兼职|账本|会计|养老|社保|医保|反洗钱|资金来源|证据|合同|注册公司|登记|注册要|注册地址|注册、|在.*开公司|在.*做AI公司|在.*开AI公司|行动方案|政策钱|代扣代缴|补贴|职工名册|创业社区')
case_slugs={x['slug'] for x in records if x['slug'].startswith('anli-')}|set(card_data)
tool_re=re.compile('价格|定价页|套餐价|计价|费率|促销|技术服务费|退款|退费|收费口径|服务器|收款渠道|官网写了|有上限|微信个人号|微信外链|微信小程序认证|Gmail|直播间规则|域名|用什么工具|模型成本|API.*计价')
for a in records:
 if a['collection']=='policy' or policy_re.search(a['title']):
  a['collection']='policy';a['policyTopic']='税务与发票' if re.search('税|发票|会计|账本|凭证|设账|账簿',a['title']) else '失业与社保' if re.search('失业|社保|医保|养老|退休|公积金',a['title']) else '劳动与离职' if re.search('劳动|辞职|离职|竞业|工资|补偿|雇|试用期|职工',a['title']) else '经营与登记' if re.search('注册|登记|注销|执照|个体户|出资|股东|经营者|有限责任|OPC|入驻|政策钱|补贴|行动方案|创业社区',a['title']) else '合同与合规'
 elif tool_re.search(a['title']) or a['slug'] in ['canva-aozhou-taocan-jiage','notion-dingjia-yigeren-xianzhi','shopify-aozhou-taocan-jiamu','shopify-shuaka-feilv-disanfang-jiaoyifei']:
  a['collection']='tools';a['policyTopic']=''
 else:a['collection']='learning';a['policyTopic']='';a['displayType']='project' if a['slug'] in case_slugs else 'method'
 # Explicit correction of project types that changed when titles were rewritten.
 if a['slug']=='anli-audiopen':a['projectType']='软件与AI工具'
 if a['slug']=='yiren-excel-lianxi-tiku-yueru-2wan':a['projectType']='内容与数字产品'
 a['ready']=a['slug'] in rewrites
meta_path.write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
base=(dist/'cases/authorized/index.html').read_text();header=re.search(r'<header>.*?</header>',base,re.S)[0]
feature='<a class="case-library-feature" href="cases/projects-200.html"><span class="case-library-number" aria-hidden="true">200<span>个案例</span></span><span class="case-library-copy"><strong>创业与副业案例库</strong><span>看看别人做什么、怎么起步、如何找到客户</span></span><span class="case-library-button">浏览案例 →</span></a>'
projects=[a for a in records if a['collection']=='learning'];tools=[a for a in records if a['collection']=='tools'];policies=[a for a in records if a['collection']=='policy']
body='<main class="authorized-main"><a href="index.html">← 返回首页</a><h1>副业项目库</h1><p>按类型看项目，了解需要的能力、怎样找到客户，以及开始前要留意什么。</p>'+feature+'<div class="project-utility-links"><a href="cases/tools.html">工具与平台资料 '+str(len(tools))+' 篇 →</a><a href="policy-guides.html#authorized-policy">政策与权益专题 →</a></div><p class="project-review-note">已改写内容优先展示；其余资料仍待校对。历史价格和收入不代表当前情况。</p><div class="project-filters" hidden><div role="group" aria-label="内容类型"><button type="button" data-project-kind="all" aria-pressed="true">全部</button><button type="button" data-project-kind="project" aria-pressed="false">项目案例</button><button type="button" data-project-kind="method" aria-pressed="false">实操方法</button></div><label><input type="checkbox" id="project-ready-only">只看已改写</label><span id="project-result-count" aria-live="polite"></span></div>'
types=['软件与AI工具','电商与实物','内容与数字产品','设计与专业服务','本地生活服务','经营方法与工具']
body+='<div class="authorized-stages">'+''.join('<a href="cases/authorized/index.html#type-'+str(i)+'">'+name+'</a>' for i,name in enumerate(types) if any(a['projectType']==name for a in projects))+'</div>'
ordered=sorted(projects,key=lambda a:(not a['ready'],a.get('displayType')!='project',a['title']))
for i,name in enumerate(types):
 group=[a for a in ordered if a['projectType']==name]
 if not group:continue
 body+='<section class="project-type-section" id="type-'+str(i)+'"><h2>'+name+' <small>'+str(len(group))+' 篇</small></h2><div class="authorized-grid">'
 for a in group:
  d=card_data.get(a['slug']);kind='项目案例' if a['displayType']=='project' else '实操方法'
  body+='<a class="authorized-card project-info-card" data-kind="'+a['displayType']+'" data-ready="'+str(a['ready']).lower()+'" href="'+esc(a['href'])+'"><small>'+kind+' · '+('已改写' if a['ready'] else '待校对')+'</small><strong>'+esc(a['title'])+'</strong>'
  if a['displayType']=='project':
   d=d or {'skill':'相关能力要求待核实','cost':'金额与交付成本未确认','channel':'获客渠道待核实','risk':'先核实适用条件，再判断是否尝试'}
   body+='<dl>'+''.join('<div><dt>'+label+'</dt><dd>'+esc(d[key])+'</dd></div>' for label,key in [('需要能力','skill'),('启动投入','cost'),('怎样获客','channel'),('主要风险','risk')])+'</dl>'
  body+='<span class="project-read">'+('查看项目与做法' if a['displayType']=='project' else '阅读实操方法')+' →</span></a>'
 body+='</div></section>'
body+='<p class="project-empty" hidden>暂无符合条件的内容，试试切换类型或取消“只看已改写”。</p></main>'
base=re.sub(r'<main\b.*?</main>',lambda _:body,base,count=1,flags=re.S);(dist/'cases/authorized/index.html').write_text(base)
# Separate tool and platform reference material without deleting existing URLs.
tools_main='<main class="authorized-main"><a href="cases/authorized/index.html">← 返回副业项目库</a><h1>工具与平台资料</h1><p>按用途查看工具、费用和平台规则。这里是待校对的参考资料，历史价格不代表现价；具体条件请核对当前官网。</p><div class="authorized-grid">'+''.join('<a class="authorized-card" href="'+esc(a['href'])+'"><small>'+('已改写' if a['ready'] else '待校对')+'</small><strong>'+esc(a['title'])+'</strong><span>查看工具资料 →</span></a>' for a in sorted(tools,key=lambda a:(not a['ready'],a['title'])))+'</div></main>'
tool_page=re.sub(r'<main\b.*?</main>',lambda _:tools_main,base,count=1,flags=re.S).replace('<base href="../../">','<base href="../">')
tool_page=re.sub(r'<title>.*?</title>','<title>工具与平台资料｜副业新手村</title>',tool_page,count=1)
# Reset duplicated metadata when creating a new page; SEO pass adds its own self canonical.
tool_page=re.sub(r'<(?:meta\b[^>]*(?:name="description"|property="og:[^"]+"|name="twitter:card")[^>]*|link\b[^>]*rel="canonical"[^>]*)>','',tool_page)
(dist/'cases/tools.html').write_text(tool_page)
# Append reclassified subjects to the existing policy collection, preserving official entries.
pol_path=dist/'policy-guides.html';pol=pol_path.read_text();items=[]
for topic in ['失业与社保','劳动与离职','税务与发票','经营与登记','合同与合规']:
 group=[a for a in policies if a['policyTopic']==topic]
 items.append('<details class="library-question"><summary>'+topic+'<small>'+str(len(group))+' 篇</small></summary><div class="library-question-content"><ul>'+''.join('<li><a href="'+esc(a['href'])+'" target="_blank" rel="noopener noreferrer"><span class="library-kind">专题资料 · 待校对</span><strong>'+esc(a['title'])+'</strong><span class="library-read">站内阅读 →</span></a></li>' for a in group)+'</ul></div></details>')
policy_section='<section class="library-group" id="authorized-policy"><div class="library-group-heading"><h2>政策与权益专题</h2><small>'+str(len(policies))+' 篇资料</small></div><p>以下为本站整理资料，并非政府官方发布；金额、时限与适用条件仍需核对现行依据。</p>'+''.join(items)+'</section>'
pol=re.sub(r'<section class="library-group" id="authorized-policy">.*?</section>',lambda _:policy_section,pol,flags=re.S);pol=re.sub(r'政策与权益专题 · \d+','政策与权益专题 · '+str(len(policies)),pol);pol_path.write_text(pol)
(dist/'authorized-policy.json').write_text(json.dumps([{k:a[k] for k in ['id','title','href','policyTopic','status','source']} for a in policies],ensure_ascii=False,indent=2))
# Route article back links and related reading according to the actual collection.
for a in records:
 p=dist/a['href'];s=p.read_text()
 if a['collection']=='policy':
  s=s.replace('href="cases/authorized/index.html">← 副业项目库','href="policy-guides.html#authorized-policy">← 政务图解');s=re.sub(r'href="cases/authorized/index.html#type-\d+"','href="policy-guides.html#authorized-policy"',s);s=s.replace('返回项目类型 →','查看相关政策专题 →')
 elif a['collection']=='tools':
  s=s.replace('href="cases/authorized/index.html">← 副业项目库','href="cases/tools.html">← 工具与平台资料');s=re.sub(r'href="cases/authorized/index.html#type-\d+"','href="cases/tools.html"',s);s=s.replace('返回项目类型 →','查看其他工具资料 →')
 elif 'id="project-related"' not in s:
  related=[x for x in ordered if x['slug']!=a['slug'] and x['projectType']==a['projectType']][:3]
  s=s.replace('</main>','<section id="project-related" class="project-related"><h2>接下来可以看</h2>'+''.join('<a href="'+esc(x['href'])+'">'+esc(x['title'])+' →</a>' for x in related)+'<a class="back-to-projects" href="cases/authorized/index.html">← 返回项目库</a></section></main>',1)
 p.write_text(s)
# Number consecutive list items together rather than restarting at 1 for each paragraph.
merged=0
for p in (dist/'articles').glob('*.html'):
 s=p.read_text();s,n=re.subn(r'</ol>\s*<ol>', '',s);merged+=n
 p.write_text(s)
# Add useful neighbouring questions where the older article renderer left related reading empty.
article_paths=sorted((dist/'articles').glob('*.html'))
for p in article_paths:
 text=p.read_text()
 if 'id="related"></div>' not in text or not p.stem.isdigit():continue
 number=int(p.stem);candidates=sorted([q for q in article_paths if q.stem.isdigit() and q!=p],key=lambda q:abs(int(q.stem)-number))[:3]
 links=[]
 for q in candidates:
  heading=re.search(r'<h1[^>]*>(.*?)</h1>',q.read_text(),re.S)[1]
  links.append('<a href="articles/'+q.name+'">'+heading+' →</a>')
 text=text.replace('<div id="related"></div>','<div id="related"><h2>继续读：相关问题</h2>'+''.join(links)+'<a href="learning.html">← 返回副业实践</a></div>')
 p.write_text(text)
# Make the homepage's three purposes explicit while retaining one main action.
p=dist/'index.html';text=p.read_text()
if 'class="home-entry-actions"' not in text:
 text=re.sub(r'(<a class="home-practice-cta".*?</a>)',lambda m:'<div class="home-entry-actions">'+m[1]+'<div class="home-entry-secondary"><a href="cases/authorized/index.html">挑项目 →</a><a href="#resources">找资源 →</a></div></div>',text,count=1,flags=re.S)
 p.write_text(text)

# About page is a working destination, not an alert placeholder.
home=(dist/'index.html').read_text();about='<main class="about-main"><a href="index.html">← 返回首页</a><h1>关于副业新手村</h1><p>从0到1，打造第二收入。这里把副业起步时常见的问题、可参考的项目和实用资源整理在一起。</p><h2>你可以从哪里开始？</h2><ul><li><a href="learning.html">副业实践</a>：按五个阶段查看27个问题，阅读方法、假设示例和避坑提醒。</li><li><a href="cases/authorized/index.html">副业项目</a>：按类型了解项目和实操方法，再判断是否适合自己。</li><li><a href="index.html#resources">资源导航</a>：找远程平台、技能课程、素材和进货渠道。</li><li><a href="policy-guides.html">政务图解</a>：查看政策专题和官方办理入口。</li></ul><h2>怎样使用这些内容？</h2><p>先选一个与你有关的问题，再结合自己的时间、预算和能力做小范围验证。案例中的历史收入不代表个人预期；涉及政策、价格和平台规则时，以当前适用的官方信息为准。</p><h2>正在准备的功能</h2><p>“相互鼓励”交流功能仍在筹备中，目前尚未开放。</p></main>'
about_page=home[:home.index('<main>')]+about+home[home.rfind('<footer>'):];about_page=re.sub(r'<script[^>]+src="[^\"]+"[^>]*></script>','',about_page);about_page=re.sub(r'<title>.*?</title>','<title>关于副业新手村｜从0到1，打造第二收入</title>',about_page,count=1);about_page=re.sub(r'<script[^>]+type="application/ld\+json"[^>]*>.*?</script>','',about_page,flags=re.S);about_page=re.sub(r'<(?:meta\b[^>]*(?:name="description"|property="og:[^"]+"|name="twitter:card")[^>]*|link\b[^>]*rel="canonical"[^>]*)>','',about_page);(dist/'about.html').write_text(about_page)
# Uniform navigation uses each page's actual base URL, including nested pages.
for p in dist.rglob('*.html'):
 s=p.read_text();base_url=re.search(r'<base[^>]+href="([^"]+)"',s);directory=str(p.parent.relative_to(dist));effective=posixpath.normpath(posixpath.join(directory,base_url[1])) if base_url else directory;prefix=posixpath.relpath('.',effective or '.');prefix='' if prefix=='.' else prefix+'/'
 path=p.relative_to(dist).as_posix();active='practice' if path in ['learning.html','library.html','article.html'] or path.startswith('articles/') else 'projects' if path.startswith('cases/') else 'home' if path=='index.html' else 'about' if path=='about.html' else ''
 links=[('home','index.html#resources','资源导航'),('practice','learning.html','副业实践'),('projects','cases/authorized/index.html','副业项目')]
 nav='<nav aria-label="主导航">'+''.join('<a href="'+prefix+href+'"'+(' class="active" aria-current="page"' if key==active else '')+'>'+label+'</a>' for key,href,label in links)+'<span class="nav-pending" aria-label="相互鼓励功能筹备中">相互鼓励<small>筹备中</small></span><a href="'+prefix+'about.html"'+(' class="active" aria-current="page"' if active=='about' else '')+'>关于本站</a></nav>'
 def replace_header(m):return re.sub(r'<nav\b.*?</nav>',lambda _:nav,m[0],count=1,flags=re.S)
 s=re.sub(r'<header\b.*?</header>',replace_header,s,count=1,flags=re.S)
 # Retire footer placeholders too, preserving real legal/ads disclosures where available.
 s=re.sub(r'<button data-dialog="contact">联系邮箱</button>','<a href="'+prefix+'about.html">关于本站</a>',s)
 if p.name in ['about.html']:
  s=re.sub(r'<button data-dialog="(?:ads|legal)">.*?</button>','',s)
 s=re.sub(r'<script[^>]+src="[^"]*experience(?:\.[a-f0-9]+)?\.js(?:\?[^"]*)?"[^>]*></script>','',s)
 s=re.sub(r'<link[^>]+href="[^"]*experience(?:\.[a-f0-9]+)?\.css(?:\?[^"]*)?"[^>]*>','',s)
 s=s.replace('</head>','<link rel="stylesheet" href="'+prefix+'experience.css"></head>',1)
 s=s.replace('</body>','<script defer src="'+prefix+'experience.js"></script></body>',1)
 p.write_text(s)
report={'project_library_articles':len(projects),'project_cases':sum(a.get('displayType')=='project' for a in projects),'methods':sum(a.get('displayType')=='method' for a in projects),'tools':len(tools),'policies':len(policies),'merged_list_boundaries':merged}
(root/'docs/experience-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps(report))
