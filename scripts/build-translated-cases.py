import json,html
from pathlib import Path
repo=Path(__file__).resolve().parents[1];d=repo/'dist/cases';p=d/'projects-200.json';rows=json.loads(p.read_text());cases=json.loads((repo/'scripts/case-first-batch.json').read_text());esc=html.escape
for c in cases:
 sections=[('项目是做什么的',c['what']),('是怎么开始的',c['start']),('关键做法与客户从哪里来',c['customers']),('数据与来源',c['money']),('适合谁借鉴',c['audience']),('普通人可以怎么试',c['step'])]
 body=''.join('<section><h2>'+esc(h)+'</h2><p>'+esc(t)+'</p></section>' for h,t in sections)
 page='''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>'''+esc(c['title'])+''' · 副业新手村</title><link rel="stylesheet" href="../../style.css?v=38"><style>main{max-width:920px;margin:auto;padding:25px 24px 80px}section{margin:20px 0;padding:25px 30px;background:#faf8eb;border:2px solid #9caf8a;box-shadow:4px 4px #d9e0ca}p{line-height:1.95;color:#5e6e55}h2{font-size:22px}a{color:#4b6e38}.muted{font-size:14px}</style></head><body><header><a class="brand" href="../../index.html"><img class="shop-logo" src="../../assets/side-hustle-shop-logo-selected.4472720fc9.webp" alt="" width="44" height="44"><span>副业新手村<small class="brand-domain">www.fycun.com</small></span></a><nav><a href="../../index.html">资源导航</a><a href="../../learning.html">副业实践</a></nav></header><main><a href="../projects-200.html">← 返回项目清单</a><p class="muted">创业采访 · '''+esc(c['type'])+'''</p><h1>'''+esc(c['title'])+'''</h1><p>'''+esc(c['name'])+'''</p>'''+body+'''<section><h2>资料出处</h2><p>资料来自 '''+esc(c['date'])+''' 的创始人采访；内容和数字为当时自述，未经独立审计。中文内容为整理与分析，示例步骤为假设。</p><a target="_blank" rel="noopener noreferrer" href="'''+esc(c['url'],quote=True)+'''">阅读 Failory 原始采访 ↗</a></section></main></body></html>'''
 (d/'details'/('interview-'+c['slug']+'.html')).write_text(page)
 for r in rows:
  if r.get('origin')==c['url']:r.update(name=c['name'],title=c['title'],description=c['what'],link='details/interview-'+c['slug']+'.html',status='中文详情可阅读 · 创始人自述',evidence='创始人公开采访，未经独立审计')
p.write_text(json.dumps(rows,ensure_ascii=False,indent=2))
print('已整理',len(cases),'篇')
