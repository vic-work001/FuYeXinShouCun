"""Shared content extraction and recommendations; no article prose is generated here."""
import re
from html import unescape

def plain(html):
    html=re.sub(r'<(script|style)\b[^>]*>.*?</\1>', '', html, flags=re.S)
    return re.sub(r'\s+', ' ', unescape(re.sub('<[^>]+>', ' ', html))).strip()

def inner(html, tag, attributes=''):
    start=re.search(r'<'+tag+r'\b'+attributes+r'[^>]*>',html,re.S)
    if not start:return ''
    depth=1
    for token in re.finditer(r'</?'+tag+r'\b[^>]*>',html[start.end():],re.S):
        depth += -1 if token[0].startswith('</') else 1
        if depth==0:return html[start.end():start.end()+token.start()]
    raise ValueError('Unclosed '+tag)

def prose(html):
    body=inner(html,'div',r'[^>]*id="article-body"')
    if body:return body
    article=inner(html,'article')
    if article:
        # Preserve the lead, examples, tables, and every section of the full reader.
        article=re.sub(r'<div class="project-reading-heading">.*?</div>','',article,count=1,flags=re.S)
        article=re.sub(r'<details class="project-mobile-toc">.*?</details>','',article,flags=re.S)
        article=re.sub(r'<section id="project-related".*?</section>','',article,flags=re.S)
        return article
    body=inner(html,'main')
    body=re.sub(r'^.*?</h1>','',body,count=1,flags=re.S)
    # Keep source records in the editorial snapshot, as requested no source footer is rendered.
    body=re.sub(r'<section><h2>资料出处</h2>.*?</section>','',body,flags=re.S)
    return body

TOPICS={
 '定价收款':['定价','报价','价格','收费','收款','退款','利润','成本'],
 '验证需求':['需求','验证','预售','样例','样品','测试','点子'],
 '获客推广':['获客','推广','邮件','广告','关注者','营销','第一批','客户从'],
 '交付协作':['交付','供应商','配送','剪辑','修改','协作','团队','时间'],
 '复盘调整':['失败','停止','关闭','转向','亏','没能','破产'],
}
def tags(title,body):
    scored=[(sum(title.count(w)*4+min(body.count(w),3) for w in words), label) for label,words in TOPICS.items()]
    return [label for score,label in sorted(scored,reverse=True) if score][:3]

def recommendations(item,rows):
    def score(x):
        return len(set(item['tags'])&set(x['tags']))*4+(x['category']==item['category'])*3+(x['kind']=='实操方法')
    candidates=sorted((x for x in rows if x['url']!=item['url']),key=lambda x:-score(x))
    # Include a useful next-step method without filling every story with the same first entries.
    selected=candidates[:2]
    method=next((x for x in candidates if x not in selected and x['kind']=='实操方法'),None)
    return selected+([method] if method else candidates[2:3])
