from pathlib import Path
import json,re,html
root=Path(__file__).resolve().parents[1]/'dist'
data=json.loads((root/'policy-guides.json').read_text());items=data['items'];e=html.escape
categories=[('就业与创业','就业|创业|招聘|毕业|失业|稳岗|扩岗'),('社会保险与养老','社保|保险|养老|退休|养老金|社保卡|生育|医保'),('劳动权益与用工','劳动|合同|工资|工伤|加班|休假|辞职|试用|离职|职伤|维权|解聘|仲裁'),('技能培训与资格','培训|技能|职业|资格|职称|考试|证书|继续教育'),('其他服务','.*')]
groups={name:[] for name,_ in categories}
for item in items:
 for name,pattern in categories:
  if re.search(pattern,item['title']):groups[name].append(item);break
source=(root/'library.html').read_text();head=source.split('</head>')[0]+'</head>';head=re.sub(r'<title>.*?</title>','<title>一图知晓｜就业、社保与劳动权益图解目录 - 副业新手村</title>',head);head=re.sub(r'<meta name="description"[^>]*>','<meta name="description" content="整理中国就业网一图知晓栏目200条官方图解和视频入口，按就业创业、社会保险、劳动权益与技能培训分类。">',head);head=head.replace('https://fycun.com/library.html','https://fycun.com/policy-guides.html');head=re.sub(r'<meta property="og:(?:title|description)"[^>]*>','',head)
header=re.search(r'<header>.*?</header>',source,re.S)[0];header=re.sub(r'<nav.*?</nav>','<nav aria-label="主导航"><a href="index.html#resources">资源导航</a><a href="learning.html">副业实践</a><a href="policy-guides.html" class="active" aria-current="page">政务图解</a></nav>',header,flags=re.S)
body='<main class="library-main"><a class="library-back" href="index.html?category=gov#resources">← 返回政务信息</a><section class="library-intro"><span class="reading-kicker">来源：中国就业网 · 一图知晓</span><h1>政策看不懂？先看一张图</h1><p>按你关心的主题查找官方图解和视频，具体内容与办理条件请以官方原文为准。</p><span class="library-total">'+str(len(items))+' 条内容 · 2026年12月1日整理</span><p>本站整理栏目标题与官方入口，不提供全文或原图转载。部分原文位于人社部门网站或微信公众号。</p><a href="https://chinajob.mohrss.gov.cn/bmfw/ytzx/" target="_blank" rel="noopener noreferrer">查看官方栏目 ↗</a></section><div class="library-layout"><aside class="library-stage-list" aria-label="图解主题">'
for i,(name,rows) in enumerate(groups.items()):body+='<a href="#policy-'+str(i)+'">'+e(name)+' · '+str(len(rows))+'</a>'
body+='</aside><div class="library-groups">'
for i,(name,rows) in enumerate(groups.items()):
 body+='<section class="library-group" id="policy-'+str(i)+'"><div class="library-group-heading"><h2>'+e(name)+'</h2><small>'+str(len(rows))+' 条</small></div><div class="library-question-content"><ul>'
 for item in rows:
  title=item['title'];kind='视频' if '视频' in title else '官方图解';clean=re.sub(r'^【[^】]+】\s*','',title)
  body+='<li><a href="'+e(item['url'],quote=True)+'" target="_blank" rel="noopener noreferrer"><span class="library-kind">'+kind+' · 中国就业网栏目收录</span><strong>'+e(clean)+'</strong><span class="library-read">查看官方原文 ↗</span></a></li>'
 body+='</ul></div></section>'
authorized=json.loads((root/'authorized-policy.json').read_text()) if (root/'authorized-policy.json').exists() else []
if authorized:
 body=body.replace('</aside>','<a href="#authorized-policy">政策与权益专题 · '+str(len(authorized))+'</a></aside>')
 body+='<section class="library-group" id="authorized-policy"><div class="library-group-heading"><h2>政策与权益专题</h2><small>'+str(len(authorized))+' 篇整理稿</small></div><p>以下为授权资料整理，并非政府官方发布。正文仍待逐篇改写校对，金额、时限和适用条件应核对现行官方依据。</p>'
 for topic in ['失业与社保','劳动与离职','税务与发票','经营与登记','合同与合规']:
  entries=[a for a in authorized if a['policyTopic']==topic]
  if not entries:continue
  body+='<details class="library-question"><summary>'+e(topic)+'<small>'+str(len(entries))+' 篇</small></summary><div class="library-question-content"><ul>'+''.join('<li><a href="'+e(a['href'],quote=True)+'" target="_blank" rel="noopener noreferrer"><span class="library-kind">授权资料 · 待校对</span><strong>'+e(a['title'])+'</strong><span class="library-read">站内阅读 →</span></a></li>' for a in entries)+'</ul></div></details>'
 body+='</section>'
body+='</div></div></main><footer><a href="index.html">副业新手村 · fycun.com</a><span>内容与图片版权归原作者或发布单位所有。</span></footer>'
(root/'policy-guides.html').write_text(head+'<body class="reading-page library-page">'+header+body+'</body></html>')
print('Built',len(items),'entries:',{k:len(v) for k,v in groups.items()})
