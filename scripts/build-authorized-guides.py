"""Build a local, review-labelled authorized adaptation collection. Never uploads."""
from pathlib import Path
import re,json,html
root=Path(__file__).resolve().parents[1];dist=root/'dist';source=root/'research/yirengongsi';dest=dist/'cases/authorized';dest.mkdir(parents=True,exist_ok=True)
rows=list({r['url']:r for r in json.loads((source/'articles.json').read_text(encoding='utf8'))}.values());manual={r['slug']:r for r in json.loads((source/'rewritten-first-batch.json').read_text(encoding='utf8'))}
newbiePath=root/'docs/项目文章/新手版改写.json'
newbie=json.loads(newbiePath.read_text(encoding='utf8')) if newbiePath.exists() else {}
stages=['为什么要做副业','选择副业','完善产品','找到客户','产品复盘优化']
rules=[(1,1,'辞职|单干前|离职|上班|现金流|失业|主业|家庭'),(2,6,'适合|选什么|怎么选|副业方向|做什么|生意|市场|需求'),(3,9,'模板|产品|交付|套餐|课程|开发|最小|上线|工具|建站|AI'),(3,12,'定价|报价|收费|价格|费率|收款|订阅'),(3,14,'合同|法律|法定|注册|公司|税|社保|医保|侵权|标识|许可|政策|劳动|证据|罚|备案|发票|补贴|贷款'),(4,17,'获客|客户|推广|流量|搜索|SEO|名单|内容|社交|邮件|私域|转介绍'),(4,18,'私信|开口|沟通|联系|冷邮件'),(4,21,'免费|试做|换案例'),(5,24,'复盘|失败|成本|亏|停止|放弃|退款|退费|现金|风险'),(5,26,'自动化|协作|帮手|雇|效率|流程|外包|重复')]
def clean(s):return re.sub(r'\s+',' ',re.sub(r'[*`#]','',re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',s))).strip()
def title_for(raw):
 t=raw.split(' — ')[0].strip();t=re.sub(r'，月(?:收入|入)[^：:]+','',t);t=t.replace('：看点是','：');t=re.sub(r'^一个人','',t);return t

def classify(title):
 scores=[(len(re.findall(pattern,title,re.I)),stage,node) for stage,node,pattern in rules];best=max(scores,key=lambda v:v[0]);return (best[1],best[2]) if best[0] else (2,6)
projectTypes=['软件与AI工具','电商与实物','内容与数字产品','设计与专业服务','本地生活服务','经营方法与工具']
def project_type(title,slug):
 if re.search('上门|洗车|收纳|家具|售货机|本地服务',title):return '本地生活服务' if not re.search('家具|售货机',title) else '电商与实物'
 if re.search('狗狗|宠物|洁齿|家具|电商|网店|卖货|小店|Shop|Shopify|亚马逊|闲鱼|实物',title,re.I):return '电商与实物'
 if re.search('通讯|写作课|模板|题库|课程|播客|书桌|录像分析|内容|自媒体|公众号|Notion',title,re.I):return '内容与数字产品'
 if re.search('设计|代写|写作服务|代运营|文案|咨询|中介|自由职业|接单|品牌官网',title):return '设计与专业服务'
 if re.search('AI|API|SaaS|软件|截图|转写|PDF|SEO|模型|建站|云服务|Claude|Wix|WordPress',title,re.I):return '软件与AI工具'
 return '经营方法与工具'
e=html.escape

def inline(s):
 escaped=e(s);escaped=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',escaped)
 def link(m):
  url=html.unescape(m[2]);return '<a href="'+e(url,quote=True)+'" target="_blank" rel="noopener noreferrer">'+m[1]+'</a>' if url.startswith(('http://','https://')) else m[1]
 return re.sub(r'\[([^\]]+)\]\(([^\s)]+)\)',link,escaped)
def render(md):
 out=[]
 for block in re.split(r'\n\s*\n',md):
  if not block.strip():continue
  if re.match(r'^#{1,3} ',block):out.append('<h2>'+inline(re.sub(r'^#+ ','',block))+'</h2>')
  elif block.startswith('> '):out.append('<blockquote>'+inline(re.sub(r'^> ?','',block,flags=re.M))+'</blockquote>')
  elif re.match(r'^(?:\d+\.|-) ',block):out.append('<ul>'+''.join('<li>'+inline(re.sub(r'^(?:\d+\.|-) ','',l))+'</li>' for l in block.splitlines() if l.strip())+'</ul>')
  else:out.append('<p>'+inline(block)+'</p>')
 return ''.join(out)
headsource=(dist/'library.html').read_text(encoding='utf8');header=re.search(r'<header>.*?</header>',headsource,re.S)[0];header=re.sub(r'<nav.*?</nav>','<nav aria-label="主导航"><a href="index.html">资源导航</a><a href="learning.html">副业实践</a><a href="cases/authorized/index.html" class="active">副业项目库</a></nav>',header,flags=re.S)
basehead='<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><base href="../../"><meta name="robots" content="noindex,follow"><link rel="stylesheet" href="style.css?v=42"><link rel="stylesheet" href="authorized-guides.css?v=1">'
records=[];runtime={};mapped=[]
for index,row in enumerate(rows,1):
 d=json.loads((source/row['file']).read_text(encoding='utf8'));content=d['content'];slug=row['slug'];title=title_for(d['title']);stage,node=classify(title);case=slug.startswith(('yiren-','anli-'));sensitive=bool(re.search('合同|法律|税|医保|社保|罚|备案|贷款|价格|收费|定价|费率|补贴',title));date=d.get('published') or '原文未提供可确认的发布日期';status='初步精编 · 待人工校对'
 facts=[]
 for line in content.splitlines():
  if line.startswith('|'):
   cells=[clean(x) for x in line.strip('|').split('|')]
   if len(cells)>=2 and cells[0] in ['卖什么','卖给谁','怎么收费','起量方式','团队']:facts.append(cells[0]+'：'+cells[1])
 paragraphs=[b for b in re.split(r'\n\s*\n',content) if b.strip() and not b.startswith(('#','|','- ','```'))]
 sourcepoint=clean(paragraphs[0])[:600] if paragraphs else clean(d.get('description',''))
 headings=[clean(h) for h in re.findall(r'^## (.+)',content,re.M)][1:]
 risks=[]
 sections=re.split(r'(^## .+$)',content,flags=re.M)
 for i in range(1,len(sections)-1,2):
  if re.search('坑|风险|限制|注意|差异|不一致',sections[i]):risks.append(clean(sections[i+1])[:450])
 focus={'1':'先说明目前为什么要尝试副业、希望改善什么，再列出自己能投入的时间、现金与已有能力。','2':'先把客户、需求与交付物各写成一句话，再找真实目标用户核实问题是否存在，不把他人的收入当作自己的预期。','3':'列清当前交付范围、需要确认的条件和承担不起的成本。涉及价格、政策、法律与平台规则时，先回到当前官方页面核对。','4':'先挑一个目标用户聚集的渠道，准备具体样例或问题，记录对方的反馈；不批量骚扰，也不把曝光等同于成交。','5':'把这次尝试的时间、支出、客户反馈与实际结果分开记录，再决定保留、调整或停止哪一部分。'}[str(stage)]
 kind='案例拆解' if case else ('规则与风险' if sensitive else '实操指南')
 body='这篇围绕“'+title+'”整理，从项目内容与适用条件开始阅读。先辨认原文讨论的对象与前提，再把可尝试的动作缩小到自己能验证的一步。\n\n## 项目或问题是什么\n\n'
 if facts:body+='\n'.join('- '+v for v in facts)+'\n\n以上为授权来源中的历史描述；费用和团队状态等不代表当前情况。'
 else:body+='原文关注的是“'+title.split('：')[0]+'”。下面保留一段授权事实摘录用于对照，不把它写成本站已独立核验的结论。'
 body+='\n\n## 授权资料中的关键事实\n\n> '+sourcepoint+'\n\n## 推进前先核对什么\n\n'
 if headings:body+='\n'.join('- '+h for h in headings[:4])+'\n\n这些是来源文章覆盖的关键环节。优先核对与自己有关的部分，不要求照搬原项目的顺序、团队或预算。'
 else:body+='核对自己是否处于相同地区、业务阶段与平台环境。不同条件下，同一做法未必适用。'
 body+='\n\n## 风险和不确定性\n\n'+('原文提醒（授权摘录）：\n\n> '+risks[0] if risks else '成功案例不能证明照做也会成功。用户需求、投入成本和交付能力需要分别验证；不能从一篇文章推算个人收益。')
 body+='\n\n## 你可以先做的一步\n\n'+focus+'\n\n这一部分是本站的行动建议，与原文事实分开呈现。'
 if sensitive:body+='\n\n## 时效与适用范围\n\n本文涉及规则、价格或政策。原文中的核实日期不等于本站核验日期；本轮未重新核对所有官方条文和现价，请先用原始出处检查当前版本、地域、对象、有效期与例外条件。'
 if slug in manual:
  m=manual[slug];title=m['title'];node=m['node'];stage=1 if node<=5 else 2 if node<=10 else 3 if node<=16 else 4 if node<=22 else 5;body=m['content'];status='人工改写稿 · 原稿事实待独立核验';kind='案例拆解'
 urls=[]
 for label,url in re.findall(r'\[([^\]]+)\]\((https?://[^\s)]+)\)',content):
  if 'yirengongsi.co' not in url and (label,url) not in urls:urls.append((label,url))
 if slug in newbie:
  title=newbie[slug]['title'];body=newbie[slug]['content'];status='新手版 · '+newbie[slug].get('reviewNote','已核对相关官网资料')+'（'+newbie[slug]['checked']+'）';kind='项目入门'
 policy=not case and bool(re.search(r'法律|法规|法条|规定|监督|合规|标识|公约|红线|罚款|清缴|记账|会计|收款码|扶持|资助|词元券|设立登记|注册地址|法定|广告法|保护法|公司法|办法|规矩|税|社保|医保|失业|离职|辞职|劳动|竞业|合同|债务|债权|诉讼|仲裁|侵权|版权|著作权|商标|专利|注册资本|法定代表|营业执照|注销|经营者|个体户|有限责任|出资|股东|经营所得|发票|备案|许可|补贴|担保贷款|公积金|工商|注册地址|OPC|一人公司.*(?:申请|政策|扶持|入驻)',title))
 policyTopic='税务与发票' if re.search('税|发票',title) else '失业与社保' if re.search('失业|社保|医保|养老|退休|公积金',title) else '劳动与离职' if re.search('劳动|辞职|离职|竞业|工资|补偿',title) else '经营与登记' if re.search('注册|登记|注销|执照|个体户|出资|股东|经营者|有限责任|OPC|入驻',title) else '合同与合规'
 entry={'projectType':project_type(title,slug),'collection':'policy' if policy else 'learning','policyTopic':policyTopic if policy else '', 'id':'YA'+str(index).zfill(3),'slug':slug,'title':title,'stage':stage,'node':node,'kind':kind,'status':status,'source':row['url'],'published':date,'href':'cases/authorized/'+slug+'.html','content':body,'sourceRefs':urls};records.append(entry)
 htmlpage=basehead+'<title>'+e(title)+'｜副业新手村</title></head><body>'+header+'<main class="authorized-main"><a href="cases/authorized/index.html">← 副业项目库</a><a class="back-node" href="cases/authorized/index.html#type-'+str(projectTypes.index(project_type(title,slug)))+'">返回项目类型 →</a><div class="draft-banner">本地内容审阅稿 · '+e(status)+' · 未加入搜索收录</div><span class="authorized-kicker">'+e(project_type(title,slug)+' · '+kind)+'</span><h1>'+e(title)+'</h1><div class="authorized-body">'+render(body)+'</div></main></body></html>'
 if policy:
  htmlpage=htmlpage.replace('href="cases/authorized/index.html">← 副业项目库','href="policy-guides.html#authorized-policy">← 政务图解').replace('返回项目类型 →','查看相关政策专题 →').replace('href="cases/authorized/index.html#type-'+str(projectTypes.index(project_type(title,slug)))+'"','href="policy-guides.html#authorized-policy"').replace(e(project_type(title,slug)+' · '+kind),e('政务图解 · '+policyTopic))
 (dest/(slug+'.html')).write_text(htmlpage,encoding='utf8')
 if slug in manual:
  runtime[entry['id']]={'title':title,'kind':'项目案例','content':body.split('\n\n')[0],'href':entry['href'],'exampleText':'','warningText':''};mapped.append([node,entry['id']])
(source/'adapted-records.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf8')
(root/'docs/授权内容整理/归类与状态.json').write_text(json.dumps([{k:v for k,v in a.items() if k not in ['content','sourceRefs']} for a in records],ensure_ascii=False,indent=2),encoding='utf8')
(dist/'authorized-reading.js').write_text('const authorizedReading='+json.dumps(runtime,ensure_ascii=False)+';Object.assign(routeArticles,authorizedReading);'+''.join('readingNodes.find(n=>n.id==='+str(n)+').methods.push('+json.dumps(id)+');' for n,id in mapped),encoding='utf8')
projects=[r for r in records if r['collection']=='learning']
body='<main class="authorized-main"><a href="index.html">← 返回首页</a><h1>副业项目库</h1><p>按项目类型找方向，查看具体做法、适合的客户和需要留意的风险。<a href="policy-guides.html#authorized-policy">政策与权益问题 →</a></p><p><a href="cases/projects-200.html">浏览 200 个创业与副业案例 →</a>　<span>查看项目做法、获客方式与来源</span></p><div class="draft-banner">'+str(len(projects))+' 篇项目与实操资料 · 部分内容仍待改写校对，历史价格与收入不代表当前情况。</div><div class="authorized-stages">'+''.join('<a href="cases/authorized/index.html#type-'+str(i)+'">'+e(name)+' <small>'+str(sum(a['projectType']==name for a in projects))+'</small></a>' for i,name in enumerate(projectTypes) if any(a['projectType']==name for a in projects))+'</div>'
for i,name in enumerate(projectTypes):
 group=[r for r in projects if r['projectType']==name]
 if not group:continue
 body+='<section id="type-'+str(i)+'"><h2>'+e(name)+' <small>'+str(len(group))+' 篇</small></h2><div class="authorized-grid">'
 for a in sorted(group,key=lambda r:(r['kind']!='案例拆解',not r['status'].startswith('人工'),r['title'])):body+='<a class="authorized-card" href="'+e(a['href'])+'"><small>'+e(a['kind']+' · '+('人工改写' if a['status'].startswith('人工') else '待校对'))+'</small><strong>'+e(a['title'])+'</strong><span>查看项目与做法 →</span></a>'
 body+='</div></section>'
(dest/'index.html').write_text(basehead+'<title>副业项目库｜按项目类型查找 - 副业新手村</title></head><body>'+header+body+'</main></body></html>',encoding='utf8')
(dist/'authorized-policy.json').write_text(json.dumps([{k:r[k] for k in ['id','title','href','policyTopic','status','source']} for r in records if r['collection']=='policy'],ensure_ascii=False,indent=2),encoding='utf8')
print('Policy articles:',sum(r['collection']=='policy' for r in records))
print('Built',len(records),'adaptation drafts; manual rewrites',len(manual));print({name:sum(r['stage']==i+1 for r in records) for i,name in enumerate(stages)})

# Preserve the approved project/method/tools/policy presentation after regeneration.
import subprocess,sys
subprocess.run([sys.executable,str(root/'scripts/improve-experience.py')],check=True)

subprocess.run([sys.executable,str(root/'scripts/build-project-readers.py')],check=True)
subprocess.run([sys.executable,str(root/'scripts/improve-experience.py')],check=True)
