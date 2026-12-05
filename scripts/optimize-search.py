"""Optimize invisible SEO metadata only. Never edit bodies, styles or executable scripts."""
from pathlib import Path
from html import escape,unescape
import json,re,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1];dist=root/'dist';origin='https://fycun.com'
keywords=json.loads((root/'content/seo-keywords.json').read_text())
meta={x['page']:(x['title'],x['description']) for x in keywords}
meta.update({
 'index.html':('副业新手村｜副业兼职、远程工作与转行求职指南','从0到1探索副业与兼职，查找远程工作渠道、转行准备和找工作方法；失业后了解登记、保障衔接与求职安排。按问题阅读实践文章、案例和资源介绍。'),
 'getting-started.html':('转行、找工作与居家远程问题指南 - 副业新手村','转行没方向、找工作受阻、想学技能或尝试居家远程？按转行、技能、求职、居家、毕业和心态六类阅读120个具体问题。'),
})
groups={'change':('转行','转行准备'),'home':('远程','居家远程工作'),'experience':('找工作','找工作与求职准备'),'graduate':('找工作','毕业生找工作'),'skills':('技能','技能学习')}
for p in (dist/'articles').glob('guide-*.html'):
 rel=p.relative_to(dist).as_posix()
 if rel in meta:continue
 match=re.match(r'guide-([a-z]+)-',p.stem)
 if not match or match[1] not in groups:continue
 word,label=groups[match[1]];s=p.read_text()
 title=unescape(re.search('<title>(.*?)</title>',s,re.S)[1])
 title=re.sub(r'(?:｜|\s*-\s*)副业新手村$','',title).strip()
 if word not in title:title+='｜'+label
 desc=unescape(re.search(r'<meta name="description" content="([^"]*)"',s)[1])
 if word not in desc:desc=label+'：'+desc
 meta[rel]=(title+' - 副业新手村',desc)

def set_meta(s,key,value,prop=False):
 attr='property' if prop else 'name';pattern=r'<meta\b[^>]*\b'+attr+'="'+re.escape(key)+r'"[^>]*>'
 s=re.sub(pattern,'',s,flags=re.I)
 return s.replace('</head>','<meta '+attr+'="'+key+'" content="'+escape(value,quote=True)+'"></head>',1)

urls=set();updated=0;drafts=0
for p in sorted(dist.rglob('*.html')):
 s=p.read_text();rel=p.relative_to(dist).as_posix()
 if re.search(r'<meta\b[^>]*name="robots"[^>]*noindex',s,re.I):drafts+=1;continue
 if re.search(r'http-equiv="refresh"',s,re.I) or p.name in ['resource.html','article.html']:continue
 title=unescape(re.search('<title>(.*?)</title>',s,re.S)[1])
 d=re.search(r'<meta name="description" content="([^"]*)"',s);desc=unescape(d[1]) if d else title
 if rel in meta:title,desc=meta[rel]
 heading=re.search(r'<h1\b[^>]*>(.*?)</h1>',s,re.S)
 actual_heading=unescape(re.sub('<[^>]+>','',heading[1])).strip() if heading else title
 s=re.sub('<title>.*?</title>','<title>'+escape(title)+'</title>',s,count=1,flags=re.S)
 s=set_meta(s,'description',desc)
 canonical=re.search(r'<link\b[^>]*rel="canonical"[^>]*href="([^"]+)"',s)
 url=unescape(canonical[1]) if canonical else origin+('/' if rel=='index.html' else '/'+rel)
 if not canonical:s=s.replace('</head>','<link rel="canonical" href="'+url+'"></head>',1)
 for key,value in [('og:title',title),('og:description',desc),('og:url',url),('og:site_name','副业新手村'),('og:locale','zh_CN'),('og:type','article' if rel.startswith('articles/') else 'website'),('og:image',origin+'/assets/side-hustle-shop-logo-selected.png')]:s=set_meta(s,key,value,True)
 s=set_meta(s,'twitter:card','summary')
 # Keep existing structured data; align metadata on changed landing pages only.
 def align(m):
  data=json.loads(m[1])
  def visit(obj):
   if isinstance(obj,list):
    for x in obj:visit(x)
   elif isinstance(obj,dict):
    if rel in meta and obj.get('@type') in ['WebPage','CollectionPage','Article']:
     if 'name' in obj:obj['name']=title
     if 'headline' in obj:obj['headline']=actual_heading
     obj['description']=desc
    for v in obj.values():
     if isinstance(v,(dict,list)):visit(v)
  visit(data)
  return '<script type="application/ld+json">'+json.dumps(data,ensure_ascii=False).replace('<','\\u003c')+'</script>'
 if 'application/ld+json' in s:s=re.sub(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>',align,s,flags=re.S)
 else:
  schema={'@context':'https://schema.org','@type':'Article' if rel.startswith('articles/') else 'CollectionPage' if rel.startswith('topics/') else 'WebPage','name':title,'description':desc,'url':url,'inLanguage':'zh-CN','isPartOf':{'@type':'WebSite','name':'副业新手村','url':origin+'/'}}
  if schema['@type']=='Article':schema.update(headline=actual_heading,mainEntityOfPage=url,publisher={'@type':'Organization','name':'副业新手村','url':origin+'/'})
  s=s.replace('</head>','<script type="application/ld+json">'+json.dumps(schema,ensure_ascii=False).replace('<','\\u003c')+'</script></head>',1)
 p.write_text(s);urls.add(url);updated+=1

xml='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>'+escape(u)+'</loc></url>\n' for u in sorted(urls))+'</urlset>\n'
ET.fromstring(xml);(dist/'sitemap.xml').write_text(xml)
(dist/'robots.txt').write_text('User-agent: *\nAllow: /\n\nSitemap: '+origin+'/sitemap.xml\n')
report={'indexable_pages':updated,'sitemap_urls':len(urls),'noindex_preserved':drafts,'keywords':[{'keyword':x['keyword'],'url':origin+'/'+x['page']} for x in keywords],'display_changes':False,'not_done':['搜索平台账号验证与提交','实时抓取及收录排名核验']}
(root/'docs/search-topics-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps(report,ensure_ascii=False))
