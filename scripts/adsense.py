"""Shared, idempotent AdSense finalizer for published static content."""
from html.parser import HTMLParser
from pathlib import Path
import re

CLIENT = 'ca-pub-6046057030696136'
SCRIPT = ('<script async src="https://pagead2.googlesyndication.com/pagead/js/'
          'adsbygoogle.js?client=' + CLIENT + '" crossorigin="anonymous"></script>')

class HeadInfo(HTMLParser):
    def __init__(self):
        super().__init__()
        self.head = False
        self.excluded = False
        self.loaders = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'head':
            self.head = True
        if not self.head:
            return
        if tag == 'meta':
            if attrs.get('name', '').lower() in ('robots', 'googlebot'):
                self.excluded |= 'noindex' in attrs.get('content', '').lower()
            self.excluded |= attrs.get('http-equiv', '').lower() == 'refresh'
        if tag == 'script' and 'pagead/js/adsbygoogle.js' in attrs.get('src', ''):
            self.loaders.append(attrs)

    def handle_endtag(self, tag):
        if tag == 'head':
            self.head = False


def ensure_adsense(html):
    info = HeadInfo()
    info.feed(html)
    if info.excluded or info.loaders:
        return html
    if not re.search(r'</head\s*>', html, re.I):
        raise ValueError('Published page is missing </head>')
    return re.sub(r'</head\s*>', lambda m: SCRIPT + m[0], html, count=1, flags=re.I)


def sync_directory(directory):
    changed = []
    for path in sorted(Path(directory).rglob('*.html')):
        before = path.read_text(encoding='utf8')
        after = ensure_adsense(before)
        if after != before:
            path.write_text(after, encoding='utf8')
            changed.append(path)
    return changed


if __name__ == '__main__':
    print('补齐 AdSense:', len(sync_directory(Path(__file__).resolve().parents[1] / 'dist')), '页')
