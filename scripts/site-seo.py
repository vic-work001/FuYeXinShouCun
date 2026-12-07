"""Audit and fill metadata without making review drafts indexable."""
from pathlib import Path
from html.parser import HTMLParser
import re,json,html,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1];dist=root/'dist';origin='https://fycun.com'
class Text(HTMLParser):
 def __init__(self):super().__init__();self.skip=0;self.parts=[]
 def handle_starttag(self,t,a):
  if t in ['script','style']:self.skip+=1
 def handle_endtag(self,t):
  if t in ['script','style']:self.skip=max(0,self.skip-1)
 def handle_data(self,d):
  if not self.skip:self.parts.append(d)
def plain(s):
 p=Text();p.feed(s);return re.sub(r'\s+',' ',' '.join(p.parts)).strip()
def esc(s):return html.escape(s,quote=True)
def canonical(p):return origin+('/' if p.relative_to(dist).as_posix()=='index.html' else '/'+p.relative_to(dist).as_posix())
# Render existing case data on the first response; JS keeps filtering it afterwards.
p=dist/'cases/projects-200.html';s=p.read_text(encoding='utf8');rows=json.loads((dist/'cases/projects-200.json').read_text())
if '<h1' not in s:s=s.replace('<div class="controls">','<h1>200 个创业与副业案例</h1><p class="lead">按项目名称或类型浏览，了解项目做法、获客方式与失败原因。案例数据包含历史自述，具体信息仍需结合当前情况核实。</p><div class="controls">',1)
cards=[]
for row in rows:
 link=row['link'];assert not link.lower().startswith(('javascript:','data:'))
 attrs=' target="_blank" rel="noopener noreferrer"' if link.startswith('https://') else ''
 cards.append('<a class="item" href="'+esc(link)+'"'+attrs+'><small>'+esc(row['kind']+' · '+row['status'])+'</small><strong>'+esc(row['name'])+'</strong><p>'+esc(row['title'])+'</p><span>'+esc(row['description'])+'</span><em>'+('查看英文原始采访 ↗' if attrs else '阅读中文案例 →')+'</em></a>')
s=re.sub(r'(<div[^>]+id="list"[^>]*>).*?(</div>)',lambda m:m[1]+''.join(cards)+m[2],s,count=1,flags=re.S)
s=re.sub(r'(<[^>]+id="count"[^>]*>).*?(</(?:p|div)>)',lambda m:m[1]+str(len(rows))+' 个项目线索'+m[2],s,count=1,flags=re.S)
p.write_text(s,encoding='utf8')
# Preserve the existing 27 learning nodes as crawlable links without JS.
p=dist/'learning.html';s=p.read_text(encoding='utf8')
nodes=json.loads((root/'docs/seo-learning-nodes.json').read_text())
fallback='<noscript id="learning-nojs"><section><h2>按问题阅读副业实践</h2><p>当前浏览器未运行脚本，你仍可直接阅读下列文章。</p>'+''.join('<h3>'+esc(n['title'])+'</h3><ul>'+''.join('<li><a href="'+esc(a['href'])+'">'+esc(a['title'])+'</a></li>' for a in n['articles'])+'</ul>' for n in nodes)+'</section></noscript>'
if 'id="learning-nojs"' not in s:s=s.replace('</main>',fallback+'</main>',1)
p.write_text(s,encoding='utf8')
report={'pages':0,'descriptions_added':0,'canonicals_added':0,'social_meta_added':0,'noindex_preserved':0};indexable=[]
for p in sorted(dist.rglob('*.html')):
 if p.name.startswith('baidu_verify_'):continue
 s=p.read_text(encoding='utf8');report['pages']+=1
 noindex=bool(re.search(r'<meta[^>]+name="robots"[^>]+content="[^"]*noindex',s,re.I));report['noindex_preserved']+=noindex
 title=plain(re.search(r'<title>(.*?)</title>',s,re.S)[1]);url=canonical(p)
 m=re.search(r'<meta[^>]+name="description"[^>]+content="([^"]*)"',s)
 if m:desc=html.unescape(m[1])
 else:
  body=s.split('</header>',1)[-1];body=body.split('<h1',1)[-1].split('</h1>',1)[-1]
  paras=[plain(x) for x in re.findall(r'<p\b[^>]*>(.*?)</p>',body,re.S)]
  paras=[x for x in paras if len(x)>25 and not re.search('来源与口径|待独立核验|原稿事实|未经许可',x)]
  lead=re.split(r'[｜·]',title)[0].strip();desc=(lead+'。'+(paras[0] if paras else '了解相关项目、做法和使用条件，结合自己的能力与实际需求阅读。'))[:155]
  s=s.replace('</head>','<meta name="description" content="'+esc(desc)+'"></head>',1);report['descriptions_added']+=1
 if 'rel="canonical"' not in s:s=s.replace('</head>','<link rel="canonical" href="'+url+'"></head>',1);report['canonicals_added']+=1
 for key,value in [('og:title',title),('og:description',desc),('og:url',url),('og:site_name','副业新手村'),('og:locale','zh_CN'),('og:type','article' if '/articles/' in url else 'website'),('og:image',origin+'/assets/side-hustle-shop-logo-selected.png')]:
  if 'property="'+key+'"' not in s:s=s.replace('</head>','<meta property="'+key+'" content="'+esc(value)+'"></head>',1);report['social_meta_added']+=1
 if 'name="twitter:card"' not in s:s=s.replace('</head>','<meta name="twitter:card" content="summary"></head>',1)
 if 'application/ld+json' not in s and not noindex:
  schema={'@context':'https://schema.org','@type':'CollectionPage' if '/cases/' in url else 'WebPage','name':title,'description':desc,'url':url,'inLanguage':'zh-CN','isPartOf':{'@type':'WebSite','name':'副业新手村','url':origin+'/'}}
  s=s.replace('</head>','<script type="application/ld+json">'+json.dumps(schema,ensure_ascii=False,separators=(',',':'))+'</script></head>',1)
 p.write_text(s,encoding='utf8')
 # Query-based utilities should not enter the sitemap.
 if not noindex and p.name not in ['article.html','resource.html']:indexable.append(url)
xml='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>'+esc(url)+'</loc></url>\n' for url in sorted(indexable))+'</urlset>\n'
ET.fromstring(xml);(dist/'sitemap.xml').write_text(xml,encoding='utf8');report['sitemap_urls']=len(indexable)
(root/'docs/site-seo-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(report))
