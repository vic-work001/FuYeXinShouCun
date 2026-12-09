#!/usr/bin/env python3
"""Add the user's rewritten articles to the existing project categories."""
from html import escape
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parents[1]
source = Path('/Users/vic/Documents/HowToLearn/HowToLearn/02-资料/副业网/项目')
output = root / 'dist/cases/stories'
project = root / 'dist/cases/authorized/index.html'
home = root / 'dist/index.html'

categories = {
    2923: 5, 2924: 1, 2925: 5, 2926: 5, 2927: 5, 2928: 2, 2929: 5,
    2930: 1, 2931: 4, 2932: 5, 2933: 5, 2934: 5, 2935: 1, 2936: 5,
    2937: 2, 2938: 3, 2939: 5, 2940: 5, 2941: 5, 2942: 4, 2943: 5,
    2944: 1, 2945: 1, 2946: 5, 2947: 5, 2948: 5, 2949: 2, 2950: 5,
    2951: 2, 2952: 4, 2953: 5, 2954: 5, 2955: 5, 2956: 3, 2957: 5,
    2958: 4, 2959: 4, 2960: 5, 2961: 5, 2962: 5, 2963: 4, 2964: 5,
    2965: 1, 2966: 3, 2967: 5, 2968: 5, 2969: 5, 2970: 1, 2971: 5,
    2972: 1, 2973: 3, 2974: 5, 2975: 5, 2976: 5, 2977: 3, 2978: 5,
    2979: 2, 2980: 3, 2981: 5,
}
names = ['软件与AI工具', '电商与实物', '内容与数字产品', '设计与专业服务', '本地生活服务', '经营方法与工具']

def pick(ident):
    files = list(source.glob(f'{ident}-*.md'))
    for token in ('完整版', '案例改写', '网站文章改写'):
        candidates = [f for f in files if token in f.name]
        if len(candidates) > 1:
            raise RuntimeError(f'{ident} 有多篇 {token}，需要人工选择')
        if candidates:
            return candidates[0]
    raise RuntimeError(f'{ident} 缺少改写稿')

output.mkdir(parents=True, exist_ok=True)
header = '<header><a class="brand" href="index.html"><img class="shop-logo" src="assets/side-hustle-shop-logo-selected.4472720fc9.webp" alt="" width="44" height="44"><span>副业新手村<small class="brand-domain">www.fycun.com</small></span></a><nav aria-label="主导航"><a href="index.html#resources">资源导航</a><a href="learning.html">副业实践</a><a href="cases/authorized/index.html">副业项目</a><a href="about.html">关于村子</a></nav><span class="header-note">给生活，多一个可能</span></header>'
style = '<style>.article-wrap{max-width:790px;margin:0 auto;padding:35px 24px 80px}.article-wrap h1{font-size:clamp(28px,4vw,42px);line-height:1.45}.article-wrap p{font-size:18px;line-height:2;color:#34412e;margin:1.1em 0}.article-wrap .label{font-size:15px;color:#637854}.article-wrap a{color:#436431}.mp3-label{display:block;margin:8px 0 20px;color:#617259}.mp3-grid{margin-bottom:28px}.article-wrap strong{color:#243e23}</style>'
groups = {i: [] for i in range(6)}
for ident, category in categories.items():
    lines = pick(ident).read_text(encoding='utf-8').strip().splitlines()
    title = lines[0].removeprefix('# ').strip()
    paras = [x.strip() for x in lines[1:] if x.strip() and x.strip() != '---' and not x.startswith('来源：')]
    def render(line):
        return '<p>' + re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', escape(line)) + '</p>'
    kind = '方法' if category == 5 else '案例'
    meta = f'<meta name="description" content="{escape(title, quote=True)}：副业新手村{kind}文章。"><link rel="canonical" href="https://fycun.com/cases/stories/{ident}.html"><meta name="robots" content="noindex,follow">'
    page = '<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><base href="../../"><link rel="stylesheet" href="style.a02a88ae583f.css">' + style + '<title>' + escape(title) + '｜副业新手村</title>' + meta + '</head><body>' + header + '<main class="article-wrap"><a href="cases/authorized/index.html#type-' + str(category) + '">返回' + names[category] + '</a><p class="label">' + kind + ' · ' + names[category] + '</p><h1>' + escape(title) + '</h1>' + ''.join(render(p) for p in paras) + '<aside><h2>继续探索</h2><p>可以到<a href="learning.html">副业实践</a>看看适合自己的下一步。</p></aside></main></body></html>'
    (output / f'{ident}.html').write_text(page, encoding='utf-8')
    groups[category].append(f'<a class="authorized-card project-info-card" data-kind="{"method" if category == 5 else "project"}" data-ready="true" href="cases/stories/{ident}.html"><small>{kind} · 音频改写</small><strong>{escape(title)}</strong><span class="project-read">阅读全文</span></a>')

(output / 'index.html').write_text('<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url=../authorized/index.html"><title>副业项目库</title></head><body><p><a href="../authorized/index.html">前往副业项目库</a></p></body></html>', encoding='utf-8')
# A deliberate audio rebuild refreshes the preserved bodies from the selected Markdown drafts.
import json
snapshot=root/'content/library-original-pages.json'
if snapshot.exists():
    originals=json.loads(snapshot.read_text())
    for ident in categories:
        file=output/f'{ident}.html'
        originals[f'cases/stories/{ident}.html']=file.read_text()
    snapshot.write_text(json.dumps(originals,ensure_ascii=False))
print(f'已生成 {len(categories)} 篇文章；请继续运行 build-unified-library.py 生成统一目录与文章样式')
