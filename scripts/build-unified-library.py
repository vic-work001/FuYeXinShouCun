#!/usr/bin/env python3
from pathlib import Path
from html.parser import HTMLParser
from html import escape, unescape
import json, re, subprocess
from library_content import prose, tags

root=Path(__file__).resolve().parents[1]; dist=root/'dist'
cats=['内容与知识产品','设计与专业服务','商品与电商','本地与体验服务','软件与数字工具','经营与起步方法']
oldmap={0:4,1:2,2:0,3:1,4:3,5:5}
plain=lambda s:re.sub(r'\s+',' ',unescape(re.sub('<[^>]+>',' ',s))).strip()
seed=root/'content/project-library-seed.html'
if not seed.exists():
    seed.parent.mkdir(parents=True,exist_ok=True)
    seed.write_text(subprocess.check_output(['git','show','HEAD:dist/cases/authorized/index.html'],cwd=root,text=True),encoding='utf-8')
original=seed.read_text(encoding='utf-8')
items=[]
originals=json.loads((root/'content/library-original-pages.json').read_text())
classifications=json.loads((root/'content/library-categories.json').read_text())
excluded=[]
aliases={}
def add(title,url,kind,category,summary='',name=''):
    path=dist/url
    if not path.is_file(): raise RuntimeError('Missing '+url)
    source=originals.setdefault(url,path.read_text())
    if 'draft-banner' in source:
        excluded.append(dict(url=url,title=title,reason='待审稿不进入公开项目库'));return
    body=plain(prose(source))
    # The first paragraph is an editorial introduction, never navigation or a source footer.
    intro=re.search(r'<p\b[^>]*>(.*?)</p>',prose(source),re.S)
    summary=plain(intro[1])[:110] if intro else body[:110]
    items.append(dict(title=title,url=url,kind=kind,category=cats[category],summary=summary,name=name,search=body,
        publication='review' if re.search(r'<meta name="robots"[^>]*noindex',source) else 'published',
        format='案例简读' if '/interview-' in url else '',tags=tags(title,body)))

for match in re.finditer(r'<section class="project-type-section" id="type-(\d+)".*?</section>',original,re.S):
    category=oldmap[int(match[1])]
    for card in re.finditer(r'<a class="authorized-card project-info-card"(.*?)</a>',match[0],re.S):
        href=re.search(r'href="([^"]+)"',card[0]); title=re.search(r'<strong>(.*?)</strong>',card[0],re.S)
        if href and title:
            add(plain(title[1]),href[1],'实操方法' if 'data-kind="method"' in card[0] else '项目案例',category,'')

for entry in json.loads((dist/'cases/projects-200.json').read_text()):
    url='cases/'+entry['link']; kind='失败与调整' if entry['kind']=='失败复盘' or re.search('关闭|为何没|没能|资金耗尽|失败|破产',entry['title']) else '项目案例'
    source=originals[url]
    full=re.search(r'href="(?:\.\./)*articles/(F\d+)\.html"',source)
    if full:
        target='articles/'+full[1]+'.html'
        aliases[url]=target
        url=target
    text=entry['title']+' '+entry['description']
    if entry['name'] not in classifications:raise RuntimeError('需要明确分类：'+entry['name'])
    add(entry['title'],url,kind,cats.index(classifications[entry['name']]),name=entry['name'])

methods={2925,2926,2927,2929,2932,2933,2934,2936,2939,2940,2941,2943,2946,2947,2948,2950,2953,2954,2955,2957,2960,2961,2962,2964,2967,2968,2969,2971,2974,2975,2976,2978,2981}
mapping={2924:2,2928:0,2930:2,2931:3,2935:2,2937:0,2938:1,2942:3,2944:2,2945:2,2949:0,2951:0,2952:3,2956:1,2958:3,2959:3,2963:3,2965:2,2966:1,2970:2,2972:2,2973:1,2977:1,2979:0,2980:1}
for ident in range(2924,2982):
    page=originals[f'cases/stories/{ident}.html']
    title=plain(re.search(r'<h1\b[^>]*>(.*?)</h1>',page,re.S)[1])
    body=re.search(r'<div id="article-body">(.*?)</div>',page,re.S)
    paragraphs=re.findall('<p>(.*?)</p>',body[1] if body else page,re.S)
    add(title,f'cases/stories/{ident}.html','实操方法' if ident in methods else '项目案例',5 if ident in methods else mapping[ident],plain(paragraphs[0])[:100])

interviews={x['slug']:x['date'] for x in json.loads((root/'scripts/case-first-batch.json').read_text())}
for item in items:
    if item['format']=='案例简读':item['period']=interviews.get(Path(item['url']).stem.removeprefix('interview-'),'')
seen=set(); unique=[]
for item in items:
    key=re.sub(r'[\W_]+','',item['title']).lower()
    if item['url'] in seen or key in seen: continue
    seen.update((item['url'],key)); unique.append(item)
items=unique
preferred=['cases/stories/2928.html','cases/stories/2965.html','cases/stories/2973.html','cases/stories/2931.html','cases/stories/2979.html','cases/stories/2927.html','cases/stories/2962.html','cases/stories/2948.html']
items.sort(key=lambda x:preferred.index(x['url']) if x['url'] in preferred else len(preferred))
(root/'content/library-original-pages.json').write_text(json.dumps(originals,ensure_ascii=False))
(root/'content/library-excluded.json').write_text(json.dumps(excluded,ensure_ascii=False,indent=2))
(root/'content/library-aliases.json').write_text(json.dumps(aliases,ensure_ascii=False,indent=2))
# Full search material is loaded only after someone searches.
index={x['url']:x.pop('search') for x in items}
(dist/'cases/unified-search.js').write_text('window.fycunSearchIndex='+json.dumps(index,ensure_ascii=False).replace('</','<\\/')+';')
(dist/'cases/unified-catalog.json').write_text(json.dumps(items,ensure_ascii=False),encoding='utf-8')
(dist/'cases/unified-catalog.js').write_text('window.fycunCatalog='+json.dumps(items,ensure_ascii=False).replace('</','<\\/')+';',encoding='utf-8')
header=re.search(r'<header>.*?</header>',original,re.S)[0]
cards=''.join(f'<a class="catalog-card" href="{escape(x["url"],quote=True)}"><small>{x["format"] or x["kind"]} · {x["category"]}</small><h2>{escape(x["title"])}</h2><p>{escape(x["summary"])}</p></a>' for x in items)
page='<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><base href="../../"><title>副业项目库｜案例、复盘与实操方法 - 副业新手村</title><meta name="description" content="按生意方向查找副业案例、失败与调整经历及实操方法，了解如何起步、找到客户和交付。"><link rel="canonical" href="https://fycun.com/cases/authorized/index.html"><link rel="stylesheet" href="style.a02a88ae583f.css"><link rel="stylesheet" href="cases/unified-library.css"><script defer src="cases/unified-library-v2.js"></script></head><body>'+header+'<main class="catalog"><p class="eyebrow">从一个具体的尝试开始</p><h1>副业项目库</h1><p class="catalog-intro">看看别人怎么开始，也找到自己下一步的做法。</p><label class="catalog-search">搜索文章、人物或项目<input id="catalog-query" type="search" placeholder="试试：课程、第一批客户、定价"></label><div class="catalog-controls" hidden><div id="catalog-kinds" role="group" aria-label="内容类型"></div><div id="catalog-categories" role="group" aria-label="生意方向"></div><button id="catalog-reset" type="button">清除筛选</button></div><p id="catalog-status" aria-live="polite">'+str(len(items))+' 篇文章</p><div id="catalog-grid" class="catalog-grid">'+cards+'</div><nav id="catalog-pages" class="catalog-pages" aria-label="文章分页"></nav><p class="catalog-foot">历史经历供探索思路；价格、收入及经营条件应结合当前情况判断。<a href="cases/tools.html">工具与平台资料</a> · <a href="policy-guides.html">政策与权益</a></p></main></body></html>'
page=page.replace('<script defer src="cases/unified-library-v2.js">','<script defer src="cases/unified-catalog.js"></script><script defer src="cases/unified-library-v2.js">')
page=page.replace('<link rel="stylesheet" href="cases/unified-library.css">','<link rel="stylesheet" href="experience.27a49532bbde.css"><link rel="stylesheet" href="comic-preview.dbaf85e6e41a.css"><link rel="stylesheet" href="cases/unified-library.css">')
page=page.replace('</body>',re.search(r'<footer>.*?</footer>',(dist/'articles/009.html').read_text(),re.S)[0]+'</body>')
(dist/'cases/authorized/index.html').write_text(page,encoding='utf-8')
for filename,query in [('projects-200.html',''),('failures.html','?type=%E5%A4%B1%E8%B4%A5%E4%B8%8E%E8%B0%83%E6%95%B4')]:
    target='authorized/index.html'+query
    (dist/'cases'/filename).write_text('<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>副业项目库</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url='+target+'"></head><body><p><a href="'+target+'">前往统一副业项目库</a></p></body></html>',encoding='utf-8')
print('统一目录条目：',len(items),'；主分类：', {c:sum(x['category']==c for x in items) for c in cats})
subprocess.run(['python3',str(root/'scripts/optimize-library-readers.py')],check=True)
for old,target in aliases.items():
    relative='../../'+target
    (dist/old).write_text('<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="robots" content="noindex,follow"><meta http-equiv="refresh" content="0;url='+relative+'"><link rel="canonical" href="https://fycun.com/'+target+'"><title>阅读完整案例</title></head><body><p><a href="'+relative+'">阅读完整案例 →</a></p></body></html>')
# Keep existing independently published URLs indexed; do not release unverified drafts.
site=dist/'sitemap.xml';xml=site.read_text()
for item in items:
    loc='https://fycun.com/'+item['url']
    if item['publication']=='published' and '<loc>'+loc+'</loc>' not in xml:
        xml=xml.replace('</urlset>','<url><loc>'+loc+'</loc></url>\n</urlset>')
site.write_text(xml)
# Reapply topic links, canonical metadata and sitemap after readers are regenerated.
subprocess.run(['python3',str(root/'scripts/optimize-search.py')],check=True)
