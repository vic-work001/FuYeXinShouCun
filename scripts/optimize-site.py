"""Version shared assets and optimize all published page families."""
from pathlib import Path
import re,json,hashlib,posixpath
root=Path(__file__).resolve().parents[1];dist=root/'dist';newassets=set()
def emit(stem,content,ext):
 name=stem+'.'+hashlib.sha256(content.encode()).hexdigest()[:12]+'.'+ext
 (dist/name).write_text(content,encoding='utf8');newassets.add(name);return name
# Keep the 454-article payload out of the old redirect entry point.
ids=sorted(p.stem for p in (dist/'articles').glob('*.html'))
redirect="'use strict';(()=>{const q=new URLSearchParams(location.search),id=q.get('id');const ids=new Set("+json.dumps(ids,separators=(',',':'))+");if(ids.has(id)){const target=new URL('articles/'+encodeURIComponent(id)+'.html',location.href);if(q.has('node'))target.searchParams.set('node',q.get('node'));location.replace(target.href);return;}document.querySelector('#article-title').textContent='暂未找到这篇文章';document.querySelector('#article-body').textContent='请返回副业实践选择文章。';const end=document.querySelector('.article-end');if(end)end.hidden=true;})();\n"
legacy=emit('article-redirect',redirect,'js');p=dist/'article.html';s=p.read_text(encoding='utf8')
s=re.sub(r'<script[^>]*src="(?:route-articles|reading-articles|article)\.js(?:\?[^"]*)?"[^>]*></script>','',s)
if 'article-redirect.' not in s:s=s.replace('</body>','<script defer src="'+legacy+'"></script></body>')
else:s=re.sub(r'article-redirect\.[a-f0-9]+\.js',legacy,s)
p.write_text(s,encoding='utf8')
# Preserve source data for tooling; visitors request one combined data file.
datafiles=['reading-summary.js','reading-data.js','authorized-reading.js']
data=emit('reading-summary-bundle','\n;\n'.join((dist/n).read_text(encoding='utf8') for n in datafiles),'js')
p=dist/'learning.html';s=p.read_text(encoding='utf8');pattern=r'<script[^>]*src="(?:reading-summary|reading-data|authorized-reading)\.js(?:\?[^"]*)?"[^>]*></script>'
found=re.findall(pattern,s)
if found:
 assert len(found)==3
 s=re.sub(pattern,'',s);s=s.replace('<script src="reading.js','<script defer src="'+data+'"></script><script src="reading.js',1)
else:s=re.sub(r'reading-summary-bundle\.[a-f0-9]+\.js',data,s)
p.write_text(s,encoding='utf8')
# Every page keeps its existing base URL, styles and scripts' relative locations.
versions={}
for p in [*dist.glob('*'),dist/'cases/projects-200.js']:
 if p.suffix not in {'.css','.js'} or re.search(r'\.[a-f0-9]{10,}\.',p.name):continue
 content=p.read_text(encoding='utf8');versions[str(p.relative_to(dist))]=emit(str(p.relative_to(dist).with_suffix('')),content,p.suffix[1:])
pages=0;refs=0
for p in dist.rglob('*.html'):
 s=p.read_text(encoding='utf8');base=re.search(r'<base[^>]+href="([^"]+)"',s);rel=str(p.parent.relative_to(dist));base_dir=posixpath.normpath(posixpath.join(rel,base[1])) if base else rel
 # Keep reading and saved-resource tools on regenerated pages too.
 if 'return-tools' not in s:
  tool_css=posixpath.relpath('return-tools.css',base_dir or '.');tool_js=posixpath.relpath('return-tools.js',base_dir or '.')
  s=s.replace('</head>','<link rel="stylesheet" href="'+tool_css+'"></head>',1).replace('</body>','<script defer src="'+tool_js+'"></script></body>',1)
 def replace(m):
  global refs
  tag,url=m[1],m[2]
  if re.match(r'(?:https?:|data:|//)',url):return m[0]
  raw=url.split('?')[0];resolved=posixpath.normpath(posixpath.join(base_dir,raw))
  if resolved not in versions:
   source_name=re.sub(r'\.[a-f0-9]{10,}(?=\.(?:css|js)$)','',resolved)
   if source_name not in versions:return m[0]
   resolved=source_name
  refs+=1;target=posixpath.relpath(versions[resolved],base_dir or '.')
  return tag+'"'+target+'"'
 s=re.sub(r'((?:href|src)=)"([^"]+)"',replace,s)
 s=re.sub(r'<script(?![^>]*\b(?:async|defer)\b)([^>]*\bsrc="(?!https?:|//)[^"]+"[^>]*)>',r'<script defer\1>',s)
 # Below-fold footer logos should not compete with page rendering.
 s=re.sub(r'<img\b[^>]*>',lambda m:m[0].replace('<img','<img loading="lazy" decoding="async"',1) if 'footer-logo' in m[0] and 'loading=' not in m[0] else m[0],s)
 p.write_text(s,encoding='utf8');pages+=1
# Content hashes make long-lived caching safe, including shared CSS and page scripts.
hp=dist/'_headers';h=hp.read_text(encoding='utf8')
for name in sorted(newassets):
 if '/'+name+'\n' not in h:h+='\n/'+name+'\n  Cache-Control: public, max-age=31536000, immutable\n'
assert h.count('  Cache-Control:')<100
hp.write_text(h,encoding='utf8')
report={'pages_checked':pages,'versioned_references':sum(len(re.findall(r'(?:href|src)="[^"]*\.[a-f0-9]{10,}\.(?:css|js)"',p.read_text(encoding='utf8'))) for p in dist.rglob('*.html')),'legacy_bytes_before':(dist/'route-articles.js').stat().st_size+(dist/'reading-articles.js').stat().st_size+(dist/'article.js').stat().st_size,'legacy_bytes_after':len(redirect.encode()),'learning_data_requests_before':3,'learning_data_requests_after':1,'hashed_assets':sorted(newassets)}
(root/'docs').mkdir(exist_ok=True);(root/'docs/site-performance-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps({k:v for k,v in report.items() if k!='hashed_assets'}))
