import json,unittest
from pathlib import Path
from urllib.parse import urlparse,parse_qs
ROOT=Path(__file__).resolve().parents[1]
class CareerBoardData(unittest.TestCase):
 def setUp(self):
  self.data=json.loads((ROOT/'content/career-board.json').read_text());self.roles=self.data['roles']
 def test_every_source_survives(self):
  self.assertEqual({int(s.split(':')[1]) for r in self.roles for s in r['sources'] if s.startswith('user:')},set(range(1,273)))
  old=json.loads((ROOT/'content/career-explorer.json').read_text())
  self.assertEqual({s[7:] for r in self.roles for s in r['sources'] if s.startswith('legacy:')},{r['id'] for d in old['directions'] for r in d['roles']})
 def test_identity_and_categories(self):
  self.assertEqual(len(self.roles),len({r['id'] for r in self.roles}))
  self.assertEqual(len(self.roles),len({r['title'] for r in self.roles}))
  groups={g['id'] for g in self.data['groups']};self.assertEqual(len(groups),15)
  for r in self.roles:
   self.assertIn(r['group'],groups)
   for field in ('what','experience','skills','barrier','trial','sources'):self.assertTrue(r[field],(r['id'],field))
 def test_compounds_split_and_strict_duplicates_merge(self):
  for source,expected in [('user:75',{'月嫂','育婴师'}),('user:116',{'法务助理','企业合规专员'}),('user:177',{'图片修图师','AI绘图师'})]:
   self.assertEqual({r['title'] for r in self.roles if source in r['sources']},expected)
  cloud=[r for r in self.roles if r['title']=='云运维工程师'];self.assertEqual(len(cloud),1);self.assertIn('legacy:r06-1',cloud[0]['sources'])
 def test_learning_links_are_existing_catalog_entries(self):
  catalog=json.loads((ROOT/'dist/resource-catalog.json').read_text());known={(r['name'],r['url']) for r in catalog if r['category']=='技能学习'}
  for r in self.roles:
   for link in r['learning']:
    self.assertIn((link['name'],link['url']),known)
    p=urlparse(link['href']);q=parse_qs(p.query);self.assertEqual(p.path,'resource.html');self.assertEqual(q['name'],[link['name']]);self.assertEqual(q['url'],[link['url']])
   if r['group']=='pets':self.assertFalse(r['learning']);self.assertIn('尚无',r['learningGap'])
 def test_sources_and_input_counts(self):
  self.assertEqual(len((ROOT/'content/career-board-input.txt').read_text().splitlines()),190)
  self.assertEqual(self.data['sourceCounts'],{'userEntries':272,'legacyRoles':122,'macroAdditions':19})
 def test_expansion_details_and_frontier(self):
  self.assertEqual(len(self.roles),390)
  self.assertEqual(len(self.data['frontier']),5)
  self.assertEqual(len({s for r in self.roles for s in r['sources'] if s.startswith('macro:')}),19)
  ids={r['id']:r for r in self.roles}
  self.assertIn('user:203',ids['n104']['sources']);self.assertIn('user:205',ids['n109']['sources'])
  for r in self.roles:
   for field in ('experience','barrier','trial','learningGap'):self.assertNotIn('undefined',r[field])
  self.assertIn('不作为新手独立接单入口',ids['n253']['barrier'])
  self.assertEqual(ids['n259']['title'],'艺术表达活动引导')
  self.assertEqual({r['group'] for r in self.roles if r['id'] in ('n017','m19')},{'security'})
 def test_conditions_are_explicit_and_explainable(self):
  expected={'remote','flexible','entry','budget','freelance','local','specialist'}
  self.assertEqual({x['id'] for x in self.data['conditions']},expected)
  ids={r['id']:r for r in self.roles}
  for r in self.roles:
   self.assertEqual(len(r['conditions']),len(set(r['conditions'])))
   self.assertTrue(set(r['conditions'])<=expected)
   self.assertEqual(set(r['conditionNotes']),set(r['conditions']))
   self.assertEqual(set(r['conditionStatus']),expected)
   self.assertTrue(set(r['conditionStatus'].values())<={'matched','excluded','unreviewed'})
   self.assertEqual({k for k,v in r['conditionStatus'].items() if v=='matched'},set(r['conditions']))
   self.assertEqual({k for k,v in r['conditionStatus'].items() if v=='excluded'},set(r['conditionExclusions']))
   self.assertTrue(all(r['conditionNotes'].values()))
  self.assertIn('entry',ids['n180']['conditions'])
  self.assertIn('remote',ids['n176']['conditions'])
  self.assertNotIn('remote',ids['n005']['conditions'])
  self.assertNotIn('remote',ids['r07-1']['conditions'])
  self.assertNotIn('entry',ids['n246']['conditions'])
  self.assertNotIn('budget',ids['n027']['conditions'])
  self.assertEqual(ids['n027']['conditionStatus']['budget'],'unreviewed')
  self.assertEqual(ids['n246']['conditionStatus']['entry'],'excluded')
  self.assertIn('budget',ids['n074']['conditions'])
  self.assertIn('单次服务',ids['n074']['conditionNotes']['budget'])
if __name__=='__main__'  :unittest.main()
