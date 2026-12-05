import json,re,sys,unittest
from pathlib import Path
root=Path(__file__).resolve().parents[1];sys.path.insert(0,str(root/'scripts'))
from library_content import prose,recommendations

class LibraryQuality(unittest.TestCase):
 def test_preserves_every_public_body_and_protection(self):
  originals=json.loads((root/'content/library-original-pages.json').read_text())
  rows=json.loads((root/'dist/cases/unified-catalog.json').read_text())
  for item in rows:
   html=(root/'dist'/item['url']).read_text()
   self.assertIn(prose(originals[item['url']]),html,item['url'])
   self.assertIn('article-protection.f3c4f5c3b5cc.js',html,item['url'])
   self.assertIn('return-tools.',html,item['url'])
   self.assertEqual(html.count('id="article-body"'),1)
   self.assertTrue(all(x['url']!=item['url'] for x in recommendations(item,rows)))
 def test_drafts_aliases_and_publication_are_consistent(self):
  rows=json.loads((root/'dist/cases/unified-catalog.json').read_text()); urls={x['url'] for x in rows}
  excluded=json.loads((root/'content/library-excluded.json').read_text())
  self.assertEqual(len(excluded),22)
  self.assertTrue(all(x['url'] not in urls for x in excluded))
  aliases=json.loads((root/'content/library-aliases.json').read_text())
  self.assertEqual(len(aliases),93)
  for old,target in aliases.items():
   self.assertNotIn(old,urls);self.assertIn(target,urls)
   self.assertIn('https://fycun.com/'+target,(root/'dist'/old).read_text())
  for x in rows:
   html=(root/'dist'/x['url']).read_text()
   self.assertEqual('name="robots" content="noindex' in html,x['publication']=='review')
 def test_corrected_categories_and_lightweight_search(self):
  rows=json.loads((root/'dist/cases/unified-catalog.json').read_text())
  byname={x['name']:x for x in rows}
  self.assertEqual(byname['Autto.in']['category'],'本地与体验服务')
  self.assertEqual(byname['Community Coders']['category'],'设计与专业服务')
  self.assertTrue(all('search' not in x for x in rows))
  index=(root/'dist/cases/unified-search.js').read_text()
  self.assertNotIn('给生活，多一个可能',index)
  self.assertLess((root/'dist/cases/unified-catalog.js').stat().st_size,250000)

if __name__=='__main__':unittest.main()
