#!/usr/bin/env python3
from pathlib import Path
from html.parser import HTMLParser
from html import escape, unescape
import json, re, subprocess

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
def add(title,url,kind,category,summary='',name=''):
    path=dist/url
    if not path.is_file(): raise RuntimeError('Missing '+url)
    body=plain(path.read_text())
    items.append(dict(title=title,url=url,kind=kind,category=cats[category],summary=summary or body[body.find(title)+len(title):][:100],name=name,search=body))

for match in re.finditer(r'<section class="project-type-section" id="type-(\d+)".*?</section>',original,re.S):
    category=oldmap[int(match[1])]
    for card in re.finditer(r'<a class="authorized-card project-info-card"(.*?)</a>',match[0],re.S):
        href=re.search(r'href="([^"]+)"',card[0]); title=re.search(r'<strong>(.*?)</strong>',card[0],re.S)
        if href and title:
            add(plain(title[1]),href[1],'实操方法' if 'data-kind="method"' in card[0] else '项目案例',category,'')

def classify(text,name):
    overrides={
      '140 Canvas':2,'Waterproof Digital Camera Blog':0,'The Blogging Manifesto':0,'Onepagetrip':0,'Refolo':0,'newCo':0,'DotaHaven':0,'40 Aprons':0,'Career Sidekick':0,'EdLatimore.com':0,'Financer.com':0,'FinMasters':0,'IMPOSSIBLE':0,'Let’s Reach Success':0,'Location Rebel':0,'GoRails':0,'CSS for JavaScript Developers':0,'Blogging for Devs':0,'BaseTemplates':0,'Henry':0,'Frontend Mentor':0,
      'Hawthorne Strategies':1,'PubLoft':1,'BizzBee Solutions':1,'Cold Email Studio':1,'Design In DC':1,'Dream Client Academy':1,'Embarque':1,'Flexiple':1,'Flexiple（早期访谈）':1,'Flexy Global':1,'Growth Cave':1,'GrowthMentor':1,'Headway':1,'Hyperstarter':1,'Imaginovation':1,'Inked Sports':1,'Kimp':1,'MentorCruise':1,
      'NE Lounge':2,'Juice Startup':2,'Zor Technology':2,'Howell Market':2,'The Punjab Kitchen':2,'KOLOS':2,'MotoBox':2,'Okami Pack':2,'Vivalatina':2,'VO2 Sportswear':2,'Ropero':2,'Beardbrand':2,'Branch':2,'Buttercloth':2,'Combat Flip Flops':2,'CROSSNET':2,'Dick At Your Door':2,'Hawkers':2,'Joker Greeting':2,'Leilo':2,'LifeWave':2,'Matboard and More':2,
      'Hot Barber':3,'Teacher Finder':3,'Melon':3,'The Nerd Cave':3,'WedMap':3,'Bounce':3,'Campertunity':3,'Chowdy':3,'ClaimCompass':1,'Colorado Mobile Drug Testing':3,'DeluxeMaid':3,'Endeavorun':3,'Festivilia':1,'Freshconnect':3,'MealSurfers':3,
    }
    return overrides.get(name,4)

for entry in json.loads((dist/'cases/projects-200.json').read_text()):
    url='cases/'+entry['link']; kind='失败与调整' if entry['kind']=='失败复盘' or re.search('关闭|为何没|没能|资金耗尽|失败|破产',entry['title']) else '项目案例'
    text=entry['title']+' '+entry['description']
    add(entry['title'],url,kind,classify(text,entry['name']),re.sub(r'^副业项目.*?# ','',entry['description'])[:120],entry['name'])

methods={2925,2926,2927,2929,2932,2933,2934,2936,2939,2940,2941,2943,2946,2947,2948,2950,2953,2954,2955,2957,2960,2961,2962,2964,2967,2968,2969,2971,2974,2975,2976,2978,2981}
mapping={2924:2,2928:0,2930:2,2931:3,2935:2,2937:0,2938:1,2942:3,2944:2,2945:2,2949:0,2951:0,2952:3,2956:1,2958:3,2959:3,2963:3,2965:2,2966:1,2970:2,2972:2,2973:1,2977:1,2979:0,2980:1}
for ident in range(2924,2982):
    page=(dist/f'cases/stories/{ident}.html').read_text()
    title=plain(re.search(r'<h1\b[^>]*>(.*?)</h1>',page,re.S)[1])
    body=re.search(r'<div id="article-body">(.*?)</div>',page,re.S)
    paragraphs=re.findall('<p>(.*?)</p>',body[1] if body else page,re.S)
    add(title,f'cases/stories/{ident}.html','实操方法' if ident in methods else '项目案例',5 if ident in methods else mapping[ident],plain(paragraphs[0])[:100])

seen=set(); unique=[]
for item in items:
    key=re.sub(r'[\W_]+','',item['title']).lower()
    if item['url'] in seen or key in seen: continue
    seen.update((item['url'],key)); unique.append(item)
items=unique
preferred=['cases/stories/2928.html','cases/stories/2965.html','cases/stories/2973.html','cases/stories/2931.html','cases/stories/2979.html','cases/stories/2927.html','cases/stories/2962.html','cases/stories/2948.html']
items.sort(key=lambda x:preferred.index(x['url']) if x['url'] in preferred else len(preferred))
for item in items:
    text=item['title']
    item['tags']=[label for label,words in [('定价收款',['价格','定价','报价','退款','收款']),('验证需求',['验证','需求','点子','客户','付费']),('获客推广',['营销','推广','获客','广告','社交']),('交付协作',['交付','协作','团队','剪辑']),('复盘调整',['关闭','失败','转向','调整'])] if any(w in text for w in words)][:2]
for item in items:
    if not item['url'].startswith('cases/stories/'):
        continue
    related=[x for x in items if x['url']!=item['url'] and x['category']==item['category']][:2]
    methods=[x for x in items if x['kind']=='实操方法' and x['url']!=item['url'] and x not in related]
    methods.sort(key=lambda x:-len(set(x['tags'])&set(item['tags'])))
    selected=related+methods[:1]
    links=''.join('<p><a href="'+escape(x['url'],quote=True)+'">'+escape(x['title'])+'</a></p>' for x in selected)
    file=dist/item['url']; html=file.read_text()
    html=re.sub(r'<aside><h2>(?:继续探索|接着看看)</h2>.*?</aside>','<aside><h2>接着看看</h2>'+links+'<p><a href="learning.html">进入副业实践</a></p></aside>',html,flags=re.S)
    file.write_text(html,encoding='utf-8')
(dist/'cases/unified-catalog.json').write_text(json.dumps(items,ensure_ascii=False),encoding='utf-8')
(dist/'cases/unified-catalog.js').write_text('window.fycunCatalog='+json.dumps(items,ensure_ascii=False).replace('</','<\\/')+';',encoding='utf-8')
header=re.search(r'<header>.*?</header>',original,re.S)[0]
cards=''.join(f'<a class="catalog-card" href="{escape(x["url"],quote=True)}"><small>{x["kind"]} · {x["category"]}</small><h2>{escape(x["title"])}</h2><p>{escape(x["summary"])}</p></a>' for x in items)
page='<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><base href="../../"><title>副业项目库｜案例、复盘与实操方法 - 副业新手村</title><meta name="description" content="按生意方向查找副业案例、失败与调整经历及实操方法，了解如何起步、找到客户和交付。"><link rel="canonical" href="https://fycun.com/cases/authorized/index.html"><link rel="stylesheet" href="style.a02a88ae583f.css"><link rel="stylesheet" href="cases/unified-library.css"><script defer src="cases/unified-library.js"></script></head><body>'+header+'<main class="catalog"><p class="eyebrow">从一个具体的尝试开始</p><h1>副业项目库</h1><p class="catalog-intro">看看别人怎么开始，也找到自己下一步的做法。</p><label class="catalog-search">搜索文章、人物或项目<input id="catalog-query" type="search" placeholder="试试：课程、第一批客户、定价"></label><div class="catalog-controls" hidden><div id="catalog-kinds" role="group" aria-label="内容类型"></div><div id="catalog-categories" role="group" aria-label="生意方向"></div><button id="catalog-reset" type="button">清除筛选</button></div><p id="catalog-status" aria-live="polite">'+str(len(items))+' 篇文章</p><div id="catalog-grid" class="catalog-grid">'+cards+'</div><nav id="catalog-pages" class="catalog-pages" aria-label="文章分页"></nav><p class="catalog-foot">历史经历供探索思路；价格、收入及经营条件应结合当前情况判断。<a href="cases/tools.html">工具与平台资料</a> · <a href="policy-guides.html">政策与权益</a></p></main></body></html>'
page=page.replace('<script defer src="cases/unified-library.js">','<script defer src="cases/unified-catalog.js"></script><script defer src="cases/unified-library.js">')
page=page.replace('<link rel="stylesheet" href="cases/unified-library.css">','<link rel="stylesheet" href="experience.27a49532bbde.css"><link rel="stylesheet" href="comic-preview.dbaf85e6e41a.css"><link rel="stylesheet" href="cases/unified-library.css">')
(dist/'cases/authorized/index.html').write_text(page,encoding='utf-8')
for filename,query in [('projects-200.html',''),('failures.html','?type=%E5%A4%B1%E8%B4%A5%E4%B8%8E%E8%B0%83%E6%95%B4')]:
    target='authorized/index.html'+query
    (dist/'cases'/filename).write_text('<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>副业项目库</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url='+target+'"></head><body><p><a href="'+target+'">前往统一副业项目库</a></p></body></html>',encoding='utf-8')
print('统一目录条目：',len(items),'；主分类：', {c:sum(x['category']==c for x in items) for c in cats})
subprocess.run(['python3',str(root/'scripts/style-story-readers.py')],check=True)
