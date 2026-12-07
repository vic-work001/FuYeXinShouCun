"""Shared, idempotent AdSense finalizer for published static content."""
from html.parser import HTMLParser
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
PRIVACY_ASSET = (ROOT / 'scripts/privacy-asset.txt').read_text().strip()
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
        if tag == 'script' and re.search(r'(?:^|/)(?:resource(?:\.[a-f0-9]+)?|article-redirect(?:\.[a-f0-9]+)?)\.js(?:[?].*)?$', attrs.get('src', '')):
            self.excluded = True
        if not self.head:
            return
        if tag == 'meta':
            if attrs.get('name', '').lower() in ('robots', 'googlebot'):
                self.excluded |= 'noindex' in attrs.get('content', '').lower()
            self.excluded |= attrs.get('http-equiv', '').lower() == 'refresh'
            self.excluded |= attrs.get('name', '').lower() == 'village-ads' and attrs.get('content', '').lower() == 'off'
        if tag == 'script' and 'pagead/js/adsbygoogle.js' in attrs.get('src', ''):
            self.loaders.append(attrs)

    def handle_endtag(self, tag):
        if tag == 'head':
            self.head = False


def ensure_footer_links(html):
    def update(match):
        footer = match[0]
        footer = re.sub(r'<a\b[^>]*href="https://beian\.miit\.gov\.cn/"[^>]*>备案信息待补充</a>', '', footer)
        footer = re.sub(r'<button\b[^>]*data-dialog="contact"[^>]*>.*?</button>', '<a href="/contact.html">联系邮箱</a>', footer, flags=re.S)
        footer = re.sub(r'<button\b[^>]*data-dialog="ads"[^>]*>.*?</button>', '<a href="/privacy.html#advertising">广告说明</a>', footer, flags=re.S)
        footer = re.sub(r'<a\b[^>]*href="mailto:[^"]*"[^>]*>.*?</a>', '<a href="mailto:vic_001@126.com">联系邮箱</a>', footer, flags=re.S)
        if 'id="site-privacy-links"' not in footer:
            links = '<div id="site-privacy-links"><a href="/privacy.html">隐私政策</a> · <a href="/privacy.html#choices" data-consent-settings>隐私设置</a>'
            if '/contact.html' not in footer and 'mailto:vic_001@126.com' not in footer:
                links += ' · <a href="/contact.html">联系我们</a>'
            footer = footer.replace('</footer>', links + '</div></footer>')
        return footer
    html = re.sub(r'<footer\b[^>]*>.*?</footer>', update, html, flags=re.S)
    if 'id="site-privacy-links"' in html and 'privacy-controls.' not in html:
        html = html.replace('</body>', '<script defer src="/' + PRIVACY_ASSET + '"></script></body>', 1)
    if 'mailto:' in html and 'id="site-email-style"' not in html:
        html = html.replace('</head>', '<style id="site-email-style">a[href^="mailto:"]{text-decoration:none!important;border-bottom:0!important}</style></head>', 1)
    return html


def ensure_adsense(html):
    # Ownership verification files contain an exact plain-text token.
    if "<" not in html:
        return html
    html = ensure_footer_links(html)
    info = HeadInfo()
    info.feed(html)
    # noindex and explicit opt-out pages must not retain an older loader either.
    if info.excluded:
        return re.sub(r'<script\b[^>]*src=["\'][^"\']*pagead/js/adsbygoogle\.js[^"\']*["\'][^>]*>\s*</script>', '', html, flags=re.I)
    if info.loaders:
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
