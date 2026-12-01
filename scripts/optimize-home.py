"""Optimize existing homepage without rebuilding its authored sections."""
from pathlib import Path
import re,json,hashlib,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1];dist=root/'dist';p=dist/'index.html';s=p.read_text(encoding='utf8')
title='副业新手村｜从0到1打造第二收入·副业实践与资源导航'
desc='从为什么做副业、选择方向、完善产品，到找到客户和复盘优化，按五个阶段学习副业实践方法；查找创业案例、远程兼职、技能课程和政策办事指南。'
s=re.sub(r'<title>.*?</title>','<title>'+title+'</title>',s,count=1)
for key,value in [('name="description"',desc),('property="og:title"',title),('property="og:description"',desc)]:
 s=re.sub(r'(<meta '+key+r' content=")[^"]*(">)',lambda m:m[1]+value+m[2],s,count=1)
s=s.replace('rel="icon" type="image/png"','rel="icon" type="image/webp"')
if 'id="site-structured-data"' not in s:
 schema={'@context':'https://schema.org','@graph':[{'@type':'WebSite','@id':'https://fycun.com/#website','url':'https://fycun.com/','name':'副业新手村','alternateName':'fycun.com','inLanguage':'zh-CN','description':desc},{'@type':'CollectionPage','@id':'https://fycun.com/#webpage','url':'https://fycun.com/','name':title,'description':desc,'inLanguage':'zh-CN','isPartOf':{'@id':'https://fycun.com/#website'},'hasPart':[{'@type':'WebPage','name':'副业实践','url':'https://fycun.com/learning.html'},{'@type':'WebPage','name':'政策图解','url':'https://fycun.com/policy-guides.html'},{'@type':'WebPage','name':'失业办事指南','url':'https://fycun.com/unemployment.html'}]}]}
 s=s.replace('</head>','<script id="site-structured-data" type="application/ld+json">'+json.dumps(schema,ensure_ascii=False,separators=(',',':'))+'</script></head>',1)
scripts=['site-logos.js','channel-data.js','learning-data.js','resource-data.js','media-data.js','hot-data.js','app.js']
bundle='\n;\n'.join((dist/n).read_text(encoding='utf8') for n in scripts)+'\n'
bname='home-bundle.'+hashlib.sha256(bundle.encode()).hexdigest()[:12]+'.js';(dist/bname).write_text(bundle,encoding='utf8')
pattern=r'<script src="(?:'+'|'.join(re.escape(n) for n in scripts)+r')(?:\?[^"]*)?"></script>'
found=re.findall(pattern,s)
if found:
 assert len(found)==len(scripts)
 s=re.sub(pattern,'',s)
 s=s.replace('</body>','<script defer src="'+bname+'"></script></body>',1)
else:s=re.sub(r'home-bundle\.[a-f0-9]+\.js',bname,s)
css=(dist/'style.css').read_text(encoding='utf8');cname='style.'+hashlib.sha256(css.encode()).hexdigest()[:12]+'.css';(dist/cname).write_text(css,encoding='utf8')
s=re.sub(r'href="style(?:\.[a-f0-9]+)?\.css(?:\?[^"]*)?"','href="'+cname+'"',s,count=1)
p.write_text(s,encoding='utf8')
hp=dist/'_headers';headers=hp.read_text(encoding='utf8')
for n in [bname,cname]:
 if '/'+n+'\n' not in headers:headers+='\n/'+n+'\n  Cache-Control: public, max-age=31536000, immutable\n'
hp.write_text(headers,encoding='utf8')
# Add only indexable pages; never add review drafts with noindex.
sp=dist/'sitemap.xml';xml=sp.read_text(encoding='utf8');ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}
for page in ['policy-guides.html','unemployment.html']:
 h=(dist/page).read_text(encoding='utf8');url='https://fycun.com/'+page
 if not re.search(r'<meta[^>]+(?:name="robots"[^>]+content="[^"]*noindex|content="[^"]*noindex[^>]+name="robots")',h) and url not in xml:xml=xml.replace('</urlset>','<url><loc>'+url+'</loc></url>\n</urlset>')
ET.fromstring(xml);sp.write_text(xml,encoding='utf8')
print(json.dumps({'bundle':bname,'stylesheet':cname,'scripts_before':len(scripts),'scripts_after':1,'bundle_bytes':len(bundle.encode())},ensure_ascii=False))
