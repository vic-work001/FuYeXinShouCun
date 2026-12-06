from pathlib import Path
from html import escape
import json,re
root=Path(__file__).resolve().parents[1];dist=root/'dist'
data=json.loads((root/'content/career-board.json').read_text())
header=re.search(r'<header>.*?</header>',(dist/'index.html').read_text(),re.S)[0]
header=re.sub(r' class="active" aria-current="page"','',header)
parts=[]
for r in data['roles']:
 g=next(g for g in data['groups'] if g['id']==r['group'])
 parts.append('<a class="job-row" href="#role='+r['id']+'" data-role="'+r['id']+'"><span class="job-name">'+escape(r['title'])+'</span><span class="job-meta">'+g['name']+(' · '+{'service':'服务','business':'经营'}[r['type']] if r['type']!='job' else '')+'</span></a>')
counts={g['id']:sum(r['group']==g['id'] for r in data['roles']) for g in data['groups']}
def category_button(group_id,name,count,index,active=False):
 return '<button type="button" data-group="'+group_id+'" aria-pressed="'+str(active).lower()+'" aria-label="'+escape(name)+'"><span class="category-number" aria-hidden="true">'+str(index).zfill(2)+'</span><span class="category-name">'+escape(name)+'</span><small class="category-count">'+str(count)+'</small></button>'
sidebar='<span class="category-selection" aria-hidden="true"></span>'+category_button('','全部方向',len(data['roles']),0,True)+''.join(category_button(g['id'],g['name'],counts[g['id']],i) for i,g in enumerate(data['groups'],1))
condition_html='<button type="button" class="condition-chip" id="all-conditions" aria-pressed="true"><span>全部</span><small></small></button>'+''.join('<button type="button" class="condition-chip" data-condition="'+c['id']+'" aria-pressed="false" aria-describedby="condition-hint" title="'+escape(c['description'])+'"><span>'+c['name']+'</span><small></small></button>' for c in data['conditions'])
frontier_html='<section class="frontier-observation" aria-labelledby="frontier-heading"><h2 id="frontier-heading">前沿方向观察</h2><p>以下'+str(len(data.get('frontier',[])))+'个是研究与产业观察方向，不计入'+str(len(data['roles']))+'个岗位与服务条目。进入条件须按实际机构、学科和职责判断。</p><div class="frontier-grid">'+''.join('<article><h3>'+escape(x['title'])+'</h3><p>'+escape(x['entry'])+'</p></article>' for x in data.get('frontier',[]))+'</div></section>'
page='''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>热门方向 · 副业新手村</title><link rel="icon" href="assets/side-hustle-shop-logo-selected.4472720fc9.webp"><link rel="stylesheet" href="style.a02a88ae583f.css"><link rel="stylesheet" href="comic-preview.dbaf85e6e41a.css"><link rel="stylesheet" href="career-board.css"><script defer src="career-board-data.js"></script><script defer src="career-board.js"></script></head><body class="career-board">'''+header+'''
<main><div class="board-toolbar"><div class="board-title"><h1>热门方向</h1><p id="total-count">'''+str(len(data['roles']))+''' 个岗位与服务方向</p></div><label class="board-search"><span class="sr-only">搜索岗位、别名或技能</span><input id="job-search" type="search" placeholder="搜索岗位、技能，如：剪辑、RAG、家电清洗" autocomplete="off"></label></div>
<div class="career-layout"><aside class="career-sidebar" aria-label="岗位分类"><h2><span>行业分类</span><small>15 类行业 · 点击探索</small></h2><div class="category-buttons" role="group" aria-label="选择岗位分类">'''+sidebar+'''</div></aside><section class="career-results" aria-labelledby="selected-category"><label class="mobile-category">岗位分类 <select id="mobile-category"><option value="">全部方向</option>'''+''.join('<option value="'+g['id']+'">'+g['name']+'</option>' for g in data['groups'])+'''</select></label><div class="results-toolbar"><div><h2 id="selected-category">全部方向</h2><p id="result-status" role="status">悬停看简介，点击看详情与学习资源。</p></div><a href="index.html#section-side-general">去技能学习 →</a></div><div class="board-controls"><div class="condition-filters" role="group" aria-label="按条件找方向"><span class="condition-heading">按条件找方向</span><button type="button" id="toggle-combine" class="combine-toggle" aria-pressed="false" aria-controls="condition-options">组合筛选</button><div id="condition-options" class="condition-options">'''+condition_html+'''</div></div><div class="filter-actions"><label id="search-scope-label" class="search-scope" hidden><input type="checkbox" id="search-all">跨行业搜索</label><button type="button" id="clear-filters" class="clear-filters" hidden>清除条件与搜索</button></div><p class="condition-hint" id="condition-hint">快捷单选；数量为当前范围已确认匹配，未标记不代表不适合。</p></div><div id="job-board" class="job-board">'''+''.join(parts)+'''</div><div id="empty-results" class="empty-results" hidden><h2>没有找到匹配的岗位</h2><p>试试更短的关键词，或取消部分条件或清除搜索。</p><button type="button" id="empty-reset">清除当前分类条件</button></div></section></div>
'''+frontier_html+'''<details class="board-note"><summary>关于岗位、服务与学习资源</summary><p>本目录用于探索工作内容与进入条件，不代表实时招聘或收入预测。“服务”“经营”标记表示条目性质，详情中的进入方式需要结合实际机会核对。远程与沟通要求以具体工作约定为准。</p><p>学习入口来自本站资源导航。专业基础、课程检索、培训信息和专项实操有所区别；课程学习不能替代岗位所需的专业训练与资格。暂无匹配的专项资源会明确标注。</p></details><noscript><p>岗位名称可直接浏览；查看详情与学习关联需要启用JavaScript。</p></noscript></main><footer class="board-footer">慢慢探索，好好生活。</footer>
<div id="job-tooltip" class="job-tooltip" role="tooltip" hidden></div>
<dialog id="job-detail" class="job-detail" aria-labelledby="job-detail-title"><div class="drawer-toolbar"><span>岗位档案</span><button type="button" id="close-detail" aria-label="关闭岗位详情">关闭 ×</button></div><div id="job-detail-body"></div></dialog>
</body></html>'''
(dist/'career-board.html').write_text(page)
# Publish a separate, crawlable section; retain the previous preview URL.
from importlib.util import spec_from_file_location,module_from_spec
spec=spec_from_file_location('careers_nav',root/'scripts/add-careers-navigation.py');navigation=module_from_spec(spec);spec.loader.exec_module(navigation)
public=page.replace('<meta name="robots" content="noindex,nofollow">','').replace('热门方向','热门方向').replace('<h2>岗位分类</h2>','<h2>行业分类</h2>')
public=navigation.update(public,True)
description='按行业浏览岗位与服务方向，了解工作内容、可迁移经验、进入门槛，并关联技能学习资源，为转行、找工作和副业探索提供参考。'
canonical='https://fycun.com/careers.html'
metadata='<meta name="description" content="'+description+'"><link rel="canonical" href="'+canonical+'"><meta property="og:title" content="热门方向 · 副业新手村"><meta property="og:description" content="'+description+'"><meta property="og:url" content="'+canonical+'"><meta property="og:type" content="website"><meta property="og:site_name" content="副业新手村">'
public=public.replace('</head>',metadata+'</head>')
import hashlib
schema={'@context':'https://schema.org','@type':'CollectionPage','name':'热门方向','url':canonical,'description':description,'inLanguage':'zh-CN'}
public=public.replace('</head>','<script type="application/ld+json">'+json.dumps(schema,ensure_ascii=False).replace('<','\\u003c')+'</script></head>')
for name in ['career-board.css','career-board.js','career-board-data.js']:
 asset=dist/name;payload=asset.read_bytes();version=asset.stem+'.'+hashlib.sha256(payload).hexdigest()[:12]+asset.suffix
 (dist/version).write_bytes(payload);public=public.replace('"'+name+'"','"'+version+'"')
(dist/'careers.html').write_text(public)
print('已构建岗位看板及热门方向新页面，共',len(data['roles']),'项')
