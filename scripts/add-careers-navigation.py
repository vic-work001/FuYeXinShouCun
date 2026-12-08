"""Idempotently add the careers section after Projects in every shared header."""
from pathlib import Path
import re
from adsense import ensure_adsense
root=Path(__file__).resolve().parents[1];dist=root/'dist'
nav_pattern=re.compile(r'(<nav\b[^>]*aria-label="主导航"[^>]*>)(.*?)(</nav>)',re.S)
def update(s,active=False):
 def replace(m):
  body=re.sub(r'<a\b[^>]*href="/?careers\.html"[^>]*>.*?</a>','',m[2],flags=re.S)
  link='<a href="/careers.html"'+(' class="active" aria-current="page"' if active else '')+'>热门方向</a>'
  project=re.search(r'<a\b[^>]*>\s*副业项目(?:库)?\s*</a>',body)
  if project:body=body[:project.end()]+link+body[project.end():]
  else:body+=link
  if '>免费课程</a>' not in body:
   course_link='<a href="/free-courses.html">免费课程</a>'
   body=body.replace(link,link+course_link,1)
  return m[1]+body+m[3]
 return ensure_adsense(nav_pattern.sub(replace,s))
if __name__=='__main__':
 count=0
 for p in dist.rglob('*.html'):
  before=p.read_text();after=update(before,p.name=='careers.html')
  if before!=after:p.write_text(after);count+=1
 print('更新顶部导航:',count,'页')
