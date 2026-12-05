from pathlib import Path
import json,re,subprocess,unittest,xml.etree.ElementTree as ET
from html import unescape
from urllib.parse import urljoin,urlsplit,unquote
from html.parser import HTMLParser
root=Path(__file__).resolve().parents[1];dist=root/'dist'

class Links(HTMLParser):
 def __init__(self):super().__init__();self.base='';self.links=[]
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if t=='base':self.base=a.get('href','')
  if t in ['a','script','link']:
   href=a.get('src' if t=='script' else 'href')
   if href:self.links.append(href)

class SearchTopics(unittest.TestCase):
 def test_six_intents_are_mapped_to_existing_pages(self):
  report=json.loads((root/'docs/search-topics-report.json').read_text())
  self.assertEqual({x['keyword'] for x in report['keywords']},{'副业','失业','转行','远程','兼职','找工作'})
  self.assertFalse((dist/'topics').exists())
  for x in report['keywords']:
   html=(dist/urlsplit(x['url']).path.lstrip('/')).read_text()
   self.assertIn(x['keyword'],unescape(re.search('<title>(.*?)</title>',html,re.S)[1]))
   self.assertIn(x['keyword'],unescape(re.search(r'<meta name="description" content="([^"]*)"',html)[1]))
   self.assertNotRegex(html,r'name="robots"[^>]*noindex')
 def test_sitemap_only_lists_indexable_canonical_destinations(self):
  sitemap={x.text for x in ET.parse(dist/'sitemap.xml').findall('.//{*}loc')};expected=set()
  for p in dist.rglob('*.html'):
   s=p.read_text();blocked=bool(re.search(r'<meta\b[^>]*name="robots"[^>]*noindex',s,re.I))
   redirected='http-equiv="refresh"' in s
   c=re.search(r'<link\b[^>]*rel="canonical"[^>]*href="([^"]+)"',s)
   if blocked or redirected:
    # A redirect may deliberately point at an indexed target; only its own URL is excluded.
    self.assertNotIn('https://fycun.com/'+p.relative_to(dist).as_posix(),sitemap)
    continue
   if p.name in ['article.html','resource.html']:continue
   self.assertIsNotNone(c,p);expected.add(unescape(c[1]))
   self.assertEqual(len(re.findall('<title>',s)),1,p)
   for key in ['description','og:title','og:description','og:url']:
    self.assertEqual(len(re.findall(r'(?:name|property)="'+key+'"',s)),1,(p,key))
   self.assertEqual(unescape(re.search(r'property="og:url" content="([^"]*)"',s)[1]),unescape(c[1]),p)
   for raw in re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>',s,re.S):json.loads(raw)
  self.assertEqual(sitemap,expected)
 def test_all_visible_bodies_styles_and_scripts_remain_identical(self):
  import tarfile,io
  archive=tarfile.open(fileobj=io.BytesIO(subprocess.check_output(['git','archive','HEAD','dist'],cwd=root)))
  checked=0
  for member in archive:
   if not member.isfile() or not member.name.endswith('.html'):continue
   old=archive.extractfile(member).read().decode();current=(root/member.name).read_text()
   body=re.search(r'<body\b.*?</body>',old,re.S)
   if body:self.assertEqual(re.search(r'<body\b.*?</body>',current,re.S)[0],body[0],member.name)
   for pattern in [r'<link[^>]*rel="stylesheet"[^>]*>',r'<script[^>]*src="[^"]+"[^>]*>',r'<style>.*?</style>']:
    self.assertEqual(re.findall(pattern,current,re.S),re.findall(pattern,old,re.S),member.name)
   checked+=1
  self.assertGreater(checked,1000)
  home=(dist/'index.html').read_text();self.assertIn('home-visit-total',home)
  for x in json.loads((root/'content/library-review-queue.json').read_text()):
   self.assertRegex((dist/x['url']).read_text(),r'name="robots"[^>]*noindex')

if __name__=='__main__':unittest.main()
