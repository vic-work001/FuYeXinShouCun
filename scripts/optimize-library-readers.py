"""Render public library entries from preserved bodies, never from a shortened summary."""
from pathlib import Path
from html import escape
import json,re
from library_content import prose,plain,recommendations

root=Path(__file__).resolve().parents[1];dist=root/'dist'
originals=json.loads((root/'content/library-original-pages.json').read_text())
rows=json.loads((dist/'cases/unified-catalog.json').read_text())
template=(dist/'articles/009.html').read_text()
header=re.search('<header>.*?</header>',template,re.S)[0].replace('href="learning.html" class="active" aria-current="page"','href="learning.html"').replace('href="cases/authorized/index.html"','href="cases/authorized/index.html" class="active" aria-current="page"')
footer=re.search('<footer>.*?</footer>',template,re.S)[0]
styles=''.join(re.findall(r'<link rel="stylesheet"[^>]+>',template)).replace('href="/','href="')
actions={
 '定价收款':'列一张试单账单：售价、直接支出、沟通与制作工时、退款或返工成本。分别算出扣除直接支出后的余额与实际用时。',
 '验证需求':'写下准备服务的人、最近遇到的具体问题和目前的解决方法。向一位可能使用的人核对，再确定一个最小样例及验收标准。',
 '获客推广':'写一段介绍，包含“帮助谁、解决什么、交付什么”。选一个能接触到目标客户的渠道，记录一次真实沟通及对方没有接受的原因。',
 '交付协作':'为一次试单列清输入材料、交付格式、截止时间、修改范围和验收人。先用样例检查最容易出错的环节。',
 '复盘调整':'把案例里的收入、成本、客户采用和时间安排分开记录。选择一个自己的关键假设，写出什么结果会让你缩小、调整或停止尝试。',
}
specific={
 'cases/stories/2965.html':('本的起步条件','故事中的本已有二十年的企业工作经历，以及两万至三万名社交媒体关注者。首批预订建立在这些资源之上，不能直接当作零基础起步的结果。', '列出一批咖啡试单的豆子、包装、配送和售后支出，并和烘焙商确认处理时限；先核算一次小批量交付。'),
 'cases/stories/2973.html':('先确定服务范围','从什么视频都接到服务特定创作者，关键在于理解客户内容并控制交付范围。','写一份剪辑交付清单：素材时长、成片长度、字幕、修改次数和交付时间，再用自己的素材完成一个样例。'),
 'cases/stories/2962.html':('把事实和猜测分开','同行的公开价格和服务说明可以比较，但不等于对方的实际订单或利润。','选三家同行，按客户、交付范围、价格条件、客户配合、公开反馈五栏记录；每栏标记已知或待确认。'),
}
review=[]
for item in rows:
    url=item['url']; source=originals[url];body=prose(source)
    if not body:raise RuntimeError('Missing full body '+url)
    title=escape(item['title']); note=''
    if item.get('format')=='案例简读':
        note='<p class="reader-context">'+escape(item.get('period',''))+' 历史采访 · 案例简读：保留这份历史采访整理稿中已有的信息，适合先了解业务。文中收入属于当时自述，不能视为当前利润或新手可复制的结果。</p>'
    if url in specific:
        heading,text,action=specific[url];note+='<section class="reader-context"><h2>'+heading+'</h2><p>'+text+'</p></section>'
    else: action=actions.get(next(iter(item['tags']),''),'选一个与你当前尝试有关的问题，写下已有证据、缺少的信息，以及下一次可以完成的具体交付。')
    related=''.join('<a href="'+escape(x['url'],quote=True)+'">'+escape(x['title'])+'</a>' for x in recommendations(item,rows))
    published=item['publication']=='published'
    robots='' if published else '<meta name="robots" content="noindex,follow">'
    if not published:review.append({'url':url,'title':item['title'],'reason':'保留原稿noindex；需核对原材料和数字后决定是否开放收录'})
    meta='<meta name="description" content="'+escape(item['summary'],quote=True)+'"><link rel="canonical" href="https://fycun.com/'+url+'">'+robots
    page='<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><base href="/"><title>'+title+'｜副业新手村</title>'+meta+styles+'<link rel="stylesheet" href="library-readers.css"><script defer src="public-read-counts.5ba5f73b0839.js"></script><script defer src="article-protection.f3c4f5c3b5cc.js"></script><script defer src="return-tools.476207a2bd31.js"></script></head><body class="article-page story-reader">'+header+'<main><div class="article-breadcrumb"><a href="cases/authorized/index.html?category='+__import__('urllib.parse',fromlist=['quote']).quote(item['category'])+'">返回'+escape(item['category'])+'</a><a href="learning.html">副业实践</a></div><div class="article-layout"><article id="article"><div class="article-label">'+escape(item.get('format') or item['kind'])+' · '+escape(item['category'])+'</div><h1 id="article-title">'+title+'</h1><p id="article-meta"></p>'+note+'<div id="article-body">'+body+'</div><div class="article-end"><h2>读完后，留下一点行动</h2><p>'+action+'</p><a href="learning.html">到副业实践，选择当前问题 →</a></div><div id="related"><h2>继续读</h2>'+related+'</div></article></div></main>'+footer+'</body></html>'
    # Preserve file:// preview support for both article and case subdirectories.
    page=page.replace('<base href="/">','<base href="'+('../'*len(Path(url).parts[:-1]))+'">')
    (dist/url).write_text(page)
(root/'content/library-review-queue.json').write_text(json.dumps(review,ensure_ascii=False,indent=2))
print('已统一',len(rows),'篇详情，正文完整保留；待事实核对',len(review),'篇')
