import unittest,re,json,subprocess
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin,urlparse
ROOT=Path(__file__).resolve().parents[1];DIST=ROOT/'dist'
class NavParser(HTMLParser):
 def __init__(self):super().__init__();self.inside=False;self.links=[];self.current=None
 def handle_starttag(self,t,a):
  a=dict(a)
  if t=='nav' and a.get('aria-label')=='主导航':self.inside=True
  if t=='a' and self.inside:self.current=[a,'']
 def handle_data(self,d):
  if self.current is not None:self.current[1]+=d
 def handle_endtag(self,t):
  if t=='a' and self.current is not None:self.links.append(self.current);self.current=None
  if t=='nav':self.inside=False
class CareersSection(unittest.TestCase):
 def test_all_existing_main_navigation_links(self):
  seen=0
  for p in DIST.rglob('*.html'):
   parser=NavParser();parser.feed(p.read_text())
   if not parser.links:continue
   seen+=1;careers=[x for x in parser.links if urlparse(x[0].get('href','')).path in ('/careers.html','careers.html')]
   self.assertEqual(len(careers),1,p);self.assertEqual(careers[0][1],'热门方向')
   for i,x in enumerate(parser.links):
    if x[1] in ('副业项目','副业项目库'):self.assertEqual(parser.links[i+1],careers[0],p)
  self.assertGreater(seen,980)
 def test_new_page_metadata_and_active_menu(self):
  s=(DIST/'careers.html').read_text();self.assertIn('<h1>热门方向</h1>',s);self.assertNotIn('岗位探索',s);self.assertNotIn('noindex',s);self.assertIn('https://fycun.com/careers.html',s)
  self.assertIn('行业分类',re.sub('<[^>]+>','',re.search(r'<aside class="career-sidebar".*?<h2>(.*?)</h2>',s,re.S)[1]));self.assertIn('<loc>https://fycun.com/careers.html</loc>',(DIST/'sitemap.xml').read_text())
  p=NavParser();p.feed(s);active=[x for x in p.links if x[0].get('aria-current')=='page'];self.assertEqual([x[1] for x in active],['热门方向'])
  for asset in re.findall(r'(?:src|href)="(career-board[^"?]+)"',s):self.assertTrue((DIST/asset).is_file(),asset)
 def test_homepage_body_preserved(self):
  original=subprocess.check_output(['git','show','HEAD:dist/index.html'],cwd=ROOT).decode();current=(DIST/'index.html').read_text()
  self.assertEqual(re.search(r'<main\b.*?</main>',original,re.S)[0],re.search(r'<main\b.*?</main>',current,re.S)[0])
 def test_return_path_targets_new_page(self):self.assertIn('careers.html#role=',(DIST/'resource-career-return.js').read_text())
if __name__=='__main__':unittest.main()
