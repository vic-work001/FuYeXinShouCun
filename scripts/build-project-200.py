import csv,html,json,re
from pathlib import Path
repo=Path(__file__).resolve().parents[1];dist=repo/'dist'; archive=Path('/Users/vic/Documents/website/output/failory-research');vault=Path('/Users/vic/Documents/HowToLearn/HowToLearn/02-资料/副业网/网站内容');rows=[];seen=set()
for id,a in json.loads(Path('/tmp/fycun-existing-failures.json').read_text()):
 p=vault/a['source'];source=p.read_text(encoding='utf8') if p.exists() else '';m=re.search(r'^project:\s*["\']?(.+?)["\']?\s*$',source,re.M);project=m.group(1).strip('"\' ') if m else ''
 if project:seen.add(re.sub(r'[^a-z0-9]','',project.lower()))
 para=next((x.strip() for x in re.split(r'\n\s*\n',a['content']) if x.strip() and not x.startswith('#')),'')
 rows.append({'name':project or a['title'],'title':a['title'],'kind':'失败复盘','status':'已有中文整理稿，待核实','description':para[:140], 'link':'../articles/'+id+'.html','origin':'Failory 整理稿','evidence':'本地整理稿，原始资料待逐条核实','fields':'收入、成本、客户与团队信息以原文为准；尚未逐项核验'})
for f in sorted(archive.glob('interview--*.html')):
 s=f.read_text(encoding='utf8',errors='replace');u=re.search(r'<link rel="canonical" href="([^"]+)"',s);t=re.search(r'<title[^>]*>(.*?)</title>',s,re.S)
 if not u or not t or '/interview/' not in u.group(1):continue
 slug=f.stem.split('--',1)[1];key=re.sub(r'[^a-z0-9]','',slug.lower())
 if key in seen:continue
 seen.add(key);title=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',t.group(1)))).strip();name=slug.replace('-',' ').title()
 rows.append({'name':name,'title':title,'kind':'创业采访','status':'英文原文，待整理','description':'创始人公开访谈线索；项目模式、获客和投入需阅读原文核实。','link':u.group(1),'origin':u.group(1),'evidence':'采访资料待核实；收入数字不可视为利润或当前收入','fields':'服务、客户、收入、成本、团队及适用人群待整理'})
 if len(rows)==200:break
assert len(rows)==200
out=dist/'cases'/'projects-200.json';out.write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf8')
with (repo/'docs'/'200个项目清单.csv').open('w',encoding='utf-8-sig',newline='') as fh:
 w=csv.DictWriter(fh,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
print(len(rows),'rows:',sum(r['kind']=='失败复盘' for r in rows),'Chinese cases;',sum(r['kind']=='创业采访' for r in rows),'original interviews')
