from pathlib import Path
import json,re,html
r=Path(__file__).resolve().parents[1];docs=r/'docs';dist=r/'dist';esc=html.escape
p=docs/'project-card-details.json';details=json.loads(p.read_text());extras={
'anli-craftmypdf':['流程梳理、文档排版；自动化或开发能力可逐步补','先做样例；工具用量、人工核对与维护分别核算','找反复制作同类文档的团队，展示一个完整流程','敏感数据、异常文件、错误分发与维护范围'],
'anli-clicks-so':['网站检查、数据解释与基础开发','先交付一次诊断；数据接口费用另算','向明确行业的网站所有者展示可执行报告','数据许可、估计值误用和排名保证'],
'anli-bell-and-bone':['商品调研、供应商筛选和售后沟通','开发、样品、检测、库存及售后均需核实','围绕具体购买问题展示真实产品信息','产品安全、标签、宣传与批次追溯'],
'anli-chief-in-the-north':['体育知识、资料核对和分析写作','先写完整样稿；主要投入为研究和写作时间','在允许讨论的社区分享有用分析','素材使用权、持续更新和预测承诺'],
'anli-countryside-amish-furniture':['产品选型、供应链沟通与交付管理','先核对样品、运输、安装与售后费用','围绕一种居住或工作场景展示少量产品','规格差异、延期、运输损坏与现金流'],
'anli-ikrave-vending':['点位调研、设备管理和库存运营','设备、场地、补货、维修分别测算','先了解具体点位的需求和合作条件','低销量、设备停机、损耗与场地限制'],
'anli-teacher-jade':['写作教学、练习设计和反馈能力','先做样课；批改、答疑与材料维护另计','展示学习目标、练习过程和反馈标准','业务适用要求、隐私与过度效果承诺'],
'anli-the-wee-writer':['需求访谈、写作、编辑和事实核对','先做小交付；采访和修改时间也计入成本','面向一种内容需求准备样稿','事实缺失、宣传依据和无限修改'],
'yiren-daixie-huiyilu-yueru-1500':['访谈、事实整理、结构编辑和写作','先做访谈与样章；完整书稿另行估算','用有许可的样章说明服务范围','私人材料、内容确认、修改与出版边界']}
for slug,v in extras.items():details[slug]=dict(zip(['skill','cost','channel','risk'],v))
p.write_text(json.dumps(details,ensure_ascii=False,indent=2)+'\n')
p=docs/'项目文章/新手版改写.json';rewrites=json.loads(p.read_text())
introductions={
'anli-audiopen':'开会后有一段录音，散步时随口说了几个想法，真正要用时却还得从头整理。语音整理工具试图减少的，就是从“说出来”到“变成可用文字”的这段工作。AudioPen 提供语音笔记整理功能；想做类似项目，先选一种稳定输出，不必一开始处理所有文体。',
'anli-labelgurus':'一个新品牌要把商品上架，包装需要看得清、印得出，还要适合实际销售场景。LabelGurus 面向消费品牌提供标签、包装与相关设计服务。想从这类接单开始，可以先选自己理解的一种商品，把设计做到能够交付，而不是只展示一张好看的效果图。',
'yiren-excel-lianxi-tiku-yueru-2wan':'视频看懂了，打开表格却不知道下一步点哪里，这种落差可以成为互动练习的起点。Excel Exercises 把知识放进可动手的练习中。要尝试这类产品，先把一道题做清楚：给什么材料、完成什么任务、做错后怎样知道原因。',
'yiren-jietu-meihua-gongju-yueru-3800':'为了发一张产品截图，先换背景、补边框，再调尺寸，同一套操作可能每天都在做。Pika 把这类截图展示工作做成工具。可以借鉴的是找到一个重复操作并把它做顺，不必从大型设计平台开始。',
'yiren-notion-moban-yueru-17wu-meiyuan':'有人买模板，是因为希望更快安排工作，而不只是收藏一套页面。Thomas Frank 围绕任务、笔记和内容创作提供模板与教程。要做同类产品，先让一条工作流程能被别人独立使用，再考虑装饰和功能数量。',
'yiren-saas-pinpai-guanwang-yueru-1wan3':'客户想要一个官网，背后可能是需要别人看懂产品、愿意留下咨询。品牌与官网服务可以围绕这段过程提供帮助。对新手，先把一页网站的内容、设计、搭建和维护边界说清楚，比笼统接下“全套品牌服务”更容易交付。',
'yiren-shuzhuo-zhaopian-youjian-tongxun-yueru-2000':'一个内容栏目不必讲所有效率话题。Workspaces 围绕工作空间持续发布图片与相关信息，让对这个主题感兴趣的人知道为什么值得关注。要尝试类似内容产品，可以从一种具体兴趣开始，先验证能否稳定找到材料、取得许可并讲出有用的信息。'}
for slug,intro in introductions.items():rewrites[slug]['content']=intro+'\n\n'+rewrites[slug]['content'].split('\n\n',1)[1]
# Remove repeated editorial filler while retaining the project-specific instructions.
filler=['顾客购买的应是一份具体帮助，而不是你使用了什么工具。','先缩小范围，完成一次从开始到结束的交付，再考虑做更多功能或扩大服务。','演示可以由自己完成，验证则需要目标使用者亲自操作或检查。','涉及具体平台或服务的使用条件，应回到当前官方页面核对；尚未确认的事项先列为待解决，不用承诺掩盖。','先完成这个小测试，再决定继续、调整还是暂停。本文的起步建议不是该项目对个人收益的保证。']
for slug in introductions:
 for phrase in filler:rewrites[slug]['content']=rewrites[slug]['content'].replace(phrase,'')
p.write_text(json.dumps(rewrites,ensure_ascii=False,indent=2)+'\n')
meta_path=docs/'授权内容整理/归类与状态.json';records=json.loads(meta_path.read_text())
for a in records:
 if a['slug'] in rewrites:
  a['title']=rewrites[a['slug']]['title'];a['ready']=True;a['status']='新手版 · '+rewrites[a['slug']].get('reviewNote','已核对相关官网资料')+'（'+rewrites[a['slug']]['checked']+'）'
meta_path.write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
def inline(s):
 s=esc(s);s=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',s);return s

def render(md,href):
 out=[];toc=[];num=0
 for block in re.split(r'\n\s*\n',md):
  lines=block.strip().splitlines()
  if not lines:continue
  if lines[0].startswith('## '):
   num+=1;name=lines[0][3:];ident='project-section-'+str(num);out.append('<h2 id="'+ident+'" tabindex="-1">'+inline(name)+'</h2>');toc.append('<a href="'+href+'#'+ident+'">'+esc(name)+'</a>')
  elif re.match(r'^\d+\. ',lines[0]):out.append('<ol>'+''.join('<li>'+inline(re.sub(r'^\d+\. ','',x))+'</li>' for x in lines)+'</ol>')
  elif lines[0].startswith('- '):out.append('<ul>'+''.join('<li>'+inline(x[2:])+'</li>' for x in lines)+'</ul>')
  else:out.append('<p>'+inline(' '.join(lines))+'</p>')
 return ''.join(out),''.join(toc)
project_records=[a for a in records if a['collection']=='learning' and a.get('displayType')=='project']
for a in project_records:
 slug=a['slug'];assert slug in rewrites,slug
 data=rewrites[slug];p=dist/a['href'];s=p.read_text();body,toc=render(data['content'],a['href']);first_heading=body.find('<h2');lead,body=(body[:first_heading],body[first_heading:]) if first_heading>=0 else ('',body);info=details[slug];minutes=max(2,round(len(data['content'])/400))
 related=re.search(r'<section id="project-related".*?</section>',s,re.S);related=related[0] if related else ''
 main='<main class="authorized-main project-reader"><a class="project-back" href="cases/authorized/index.html">← 返回副业项目库</a><div class="project-reader-layout"><article class="project-reading-article"><div class="project-reading-heading"><span>'+esc(a['projectType'])+' · 项目拆解</span><h1>'+esc(data['title'])+'</h1><p class="project-reading-meta">约 '+str(minutes)+' 分钟阅读</p></div><details class="project-mobile-toc"><summary>跳到你关心的问题</summary><nav aria-label="手机文章目录">'+toc+'</nav></details><div class="project-lead">'+lead+'</div><section class="project-fit" aria-label="开始前先判断"><h2>先判断是否适合你</h2><dl>'+''.join('<div><dt>'+label+'</dt><dd>'+esc(info[key])+'</dd></div>' for label,key in [('需要能力','skill'),('启动投入','cost'),('怎样获客','channel'),('主要风险','risk')])+'</dl></section><div id="project-reader-content">'+body+'</div>'+related+'</article><aside class="project-reading-sidebar"><h2>这篇文章</h2><nav aria-label="文章目录">'+toc+'</nav><a class="project-return" href="cases/authorized/index.html">看其他项目 →</a></aside></div></main>'
 if slug == 'anli-craftmypdf':
  example = '<figure class="project-fit"><figcaption><strong>一行数据能生成什么？</strong></figcaption><p>示例输入　青禾工作室 ｜ 版式调整 ｜ 300 元</p><p>输出样例　一份写明客户、服务项目和金额的项目结算单。</p></figure>'
  main = main.replace('<section class="project-fit"', example + '<section class="project-fit"', 1)
  related_questions = '<section id="project-related" class="project-related"><h2>接下来可能用得上</h2><a href="articles/061.html">第一次有人问价，我该怎么报价？ →</a><a href="articles/068.html">怎样提前谈好修改次数和交付范围？ →</a></section>'
  main = re.sub(r'<section id="project-related".*?</section>', related_questions, main, count=1, flags=re.S)
  if 'pagead/js/adsbygoogle.js' not in s:
   s = s.replace('</head>', '<script async crossorigin="anonymous" src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6046057030696136"></script></head>', 1)
 s=re.sub(r'<main\b.*?</main>',lambda _:main,s,count=1,flags=re.S)
 s=re.sub(r'<title>.*?</title>','<title>'+esc(data['title'])+'｜副业新手村</title>',s,count=1)
 description=re.sub(r'\s+',' ',data['content'].split('\n\n')[0])[:145]
 for attr,value in [('name="description"',description),('property="og:title"',data['title']+'｜副业新手村'),('property="og:description"',description)]:
  s=re.sub(r'(<meta '+attr+r' content=")[^"]*(">)',lambda m:m[1]+esc(value)+m[2],s)
 if 'project-reader.css' not in s:s=s.replace('</head>','<link rel="stylesheet" href="project-reader.css"></head>',1)
 if 'comic-preview' not in s:s=s.replace('</head>','<link rel="stylesheet" href="comic-preview.css"></head>',1)
 p.write_text(s)
print('Refreshed project article content and layout:',len(project_records))

# Keep learning-route article summaries consistent with the rewritten pages.
runtime_path=dist/'authorized-reading.js';text=runtime_path.read_text();prefix='const authorizedReading=';split=text.index(';Object.assign');runtime=json.loads(text[len(prefix):split])
for a in records:
 if a['id'] in runtime and a['slug'] in rewrites:
  data=rewrites[a['slug']];runtime[a['id']]['title']=data['title'];runtime[a['id']]['content']=data['content'].split('\n\n')[0]
runtime_path.write_text(prefix+json.dumps(runtime,ensure_ascii=False)+text[split:])
