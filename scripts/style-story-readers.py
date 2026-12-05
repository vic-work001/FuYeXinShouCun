#!/usr/bin/env python3
"""Use the current site's article shell without changing article prose."""
from pathlib import Path
from html import escape
import json,re
root=Path(__file__).resolve().parents[1]; dist=root/'dist'
template=(dist/'articles/009.html').read_text()
header=re.search(r'<header>.*?</header>',template,re.S)[0]
header=header.replace('href="learning.html" class="active" aria-current="page"','href="learning.html"').replace('href="cases/authorized/index.html"','href="cases/authorized/index.html" class="active" aria-current="page"')
footer=re.search(r'<footer>.*?</footer>',template,re.S)[0]
styles=''.join(re.findall(r'<link rel="stylesheet"[^>]+>',template))
data=json.loads((dist/'cases/unified-catalog.json').read_text()); byurl={x['url']:x for x in data}
for file in sorted((dist/'cases/stories').glob('*.html')):
 if file.stem=='index':continue
 html=file.read_text();url='cases/stories/'+file.name
 if 'id="article-body"' in html:
  title=re.search(r'<h1 id="article-title">(.*?)</h1>',html,re.S)[1]
  body=re.search(r'<div id="article-body">(.*?)</div>',html,re.S)[1]
 else:
  match=re.search(r'<h1>(.*?)</h1>(.*?)(?:<aside>|</main>)',html,re.S)
  if not match:raise RuntimeError(str(file))
  title,body=match.groups()
 entry=byurl.get(url,{'category':'节目归档','kind':'说明','summary':title})
 related=[x for x in data if x['url']!=url and x['category']==entry['category']][:2]
 methods=[x for x in data if x['kind']=='实操方法' and x['url']!=url and x not in related]
 related+=methods[:1]
 links=''.join('<a href="'+escape(x['url'],quote=True)+'">'+escape(x['title'])+'</a>' for x in related)
 meta='<meta name="description" content="'+escape(entry['summary'],quote=True)+'"><link rel="canonical" href="https://fycun.com/'+url+'"><meta name="robots" content="noindex,follow">'
 page='<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><base href="../../"><title>'+title+'｜副业新手村</title>'+meta+styles+'</head><body class="article-page">'+header+'<main><div class="article-breadcrumb"><a href="cases/authorized/index.html">返回副业项目库</a><a href="learning.html">继续副业实践</a></div><div class="article-layout"><article id="article"><div class="article-label">'+escape(entry['kind'])+' · '+escape(entry['category'])+'</div><h1 id="article-title">'+title+'</h1><div id="article-body">'+body+'</div><div class="article-end"><h2>读完后，留下一点行动</h2><p>把文章中的一个方法用到当前任务，记录真实结果，再决定下一步。</p><a href="learning.html#direction">帮我找方向</a> <a href="learning.html#overview">回到27节点路线</a></div><div id="related"><h2>继续读</h2>'+links+'</div></article><aside class="article-sidebar"><h2>这篇文章</h2><nav id="article-toc" aria-label="文章目录"><a href="'+url+'#article-body">阅读正文</a><a href="'+url+'#related">继续读</a></nav><a href="cases/authorized/index.html">查看全部项目与方法</a><p>结合自己的时间、能力和客户反馈，选择适合的尝试。</p></aside></div></main>'+footer+'</body></html>'
 page=re.sub(r'<aside class="article-sidebar">.*?</aside>','',page,flags=re.S)
 page=page.replace('<body class="article-page">','<body class="article-page story-reader">')
 page=page.replace('</head>','<style>.story-reader .article-layout{display:block;max-width:900px;margin:0 auto}.story-reader .article-breadcrumb{max-width:900px;margin:0 auto}</style><script defer src="public-read-counts.08e06980cf89.js"></script></head>')
 page=page.replace('href="/public-read-counts.','href="public-read-counts.')
 file.write_text(page,encoding='utf-8')
print('59 篇音频文章已使用当前文章模板，保留正文并补齐行动与继续读区域')
