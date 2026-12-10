"""Refresh existing article bodies and lazy reader chunks from the editorial source."""
from pathlib import Path
from html import escape
import hashlib
import json
import re

root = Path(__file__).resolve().parents[1]
dist = root / 'dist'


def inline(text):
    parts = []
    position = 0
    for match in re.finditer(r'\[([^\]]+)\]\(([^)]+)\)', text):
        parts.append(escape(text[position:match.start()]))
        parts.append('<a href="' + escape(match[2], quote=True) + '">' + escape(match[1]) + '</a>')
        position = match.end()
    parts.append(escape(text[position:]))
    return ''.join(parts)


def render(markdown):
    blocks = []
    toc = []
    number = 0
    for block in markdown.strip().split('\n\n'):
        if block.startswith('## '):
            number += 1
            title = block[3:].strip()
            anchor = 'guide-section-' + str(number)
            blocks.append('<h2 id="' + anchor + '">' + escape(title) + '</h2>')
            toc.append((anchor, title))
        elif all(line.startswith('- ') for line in block.splitlines()):
            blocks.append('<ul>' + ''.join('<li>' + inline(line[2:]) + '</li>'
                                          for line in block.splitlines()) + '</ul>')
        else:
            blocks.append('<p>' + inline(block).replace('\n', ' ') + '</p>')
    return ''.join(blocks), toc


def write_changed(path, content):
    if path.read_text() != content:
        path.write_text(content)


if __name__ == '__main__':
    articles = json.loads((root / 'content/hot-questions.json').read_text())['articles']
    reader = (dist / 'guide-reader.js').read_text()
    old_files = json.loads(re.search(r'const guideChunkFiles=(.*?);', reader)[1])
    new_files = {}
    changed_articles = 0
    for group, old_name in old_files.items():
        source = dist / ('guide-content-' + group + '.js')
        text = source.read_text()
        prefix, payload = text.split('["' + group + '"]=', 1)
        rows = json.loads(payload.strip().rstrip(';'))
        for article in [row for row in articles if row['group'] == group and row['id'].endswith(('-01', '-02'))]:
            body, headings = render(article['content'])
            if body == rows[article['id']]['body']:
                continue
            # Only replace edited records. Other articles keep their published HTML.
            path = dist / article['href']
            page = path.read_text()
            start = page.index('<div id="article-body">') + len('<div id="article-body">')
            end = page.index('</div><section class="article-end"', start)
            if page[start:end] == body:
                continue
            changed_articles += 1
            page = page[:start] + body + page[end:]
            toc = ''.join('<a href="' + article['href'] + '#' + anchor + '">' +
                          escape(title) + '</a>' for anchor, title in headings)
            page = re.sub(r'(<nav id="article-toc"[^>]*>).*?(</nav>)',
                          lambda m: m[1] + toc + m[2], page, flags=re.S)
            path.write_text(page)
            rows[article['id']]['body'] = body
            rows[article['id']]['minutes'] = max(2, round(len(article['content']) / 400))
        content = prefix + '["' + group + '"]=' + json.dumps(rows, ensure_ascii=False,
                   separators=(',', ':')).replace('<', '\\u003c') + ';\n'
        write_changed(source, content)
        name = 'guide-content-' + group + '.' + hashlib.sha256(content.encode()).hexdigest()[:12] + '.js'
        (dist / name).write_text(content)
        new_files[group] = name
    reader = re.sub(r'const guideChunkFiles=.*?;',
                    'const guideChunkFiles=' + json.dumps(new_files, separators=(',', ':')) + ';',
                    reader, count=1)
    write_changed(dist / 'guide-reader.js', reader)
    name = 'guide-reader.' + hashlib.sha256(reader.encode()).hexdigest()[:12] + '.js'
    (dist / name).write_text(reader)
    page = dist / 'getting-started.html'
    source = re.sub(r'guide-reader\.[a-f0-9]+\.js', name, page.read_text())
    write_changed(page, source)
    print('Updated articles:', changed_articles)
