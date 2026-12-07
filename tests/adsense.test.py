"""Check published coverage and safe, repeatable AdSense generation."""
from pathlib import Path
import importlib.util
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('adsense', ROOT / 'scripts/adsense.py')
ads = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ads)

class AdSenseTests(unittest.TestCase):
    def test_published_page_coverage(self):
        files = subprocess.check_output(['git', 'ls-files', 'dist/*.html'], cwd=ROOT, text=True).splitlines()
        count = 0
        for name in files:
            if Path(name).name.startswith("baidu_verify_"):
                continue
            source = (ROOT / name).read_text()
            info = ads.HeadInfo()
            info.feed(source)
            if info.excluded:
                continue
            count += 1
            with self.subTest(page=name):
                self.assertEqual(len(info.loaders), 1)
                self.assertIn('client=' + ads.CLIENT, info.loaders[0]['src'])
                self.assertIn('async', info.loaders[0])
                self.assertEqual(info.loaders[0].get('crossorigin'), 'anonymous')
                self.assertEqual(source.count('pagead/js/adsbygoogle.js'), 1)
        self.assertGreater(count, 500)

    def test_preserves_preview_redirect_and_existing_code(self):
        for head in ['<meta content="noindex,follow" name="robots">',
                     '<meta http-equiv="refresh" content="0;url=/">', '<meta name="village-ads" content="off">', ads.SCRIPT]:
            page = '<html><head>' + head + '</head><body>Content</body></html>'
            self.assertEqual(ads.ensure_adsense(page), page)

    def test_idempotent_and_body_unchanged(self):
        page = '<html><HEAD><title>文章</title></HEAD><body><h1>内容</h1></body></html>'
        result = ads.ensure_adsense(page)
        self.assertEqual(result.replace(ads.SCRIPT, ''), page)
        self.assertEqual(ads.ensure_adsense(result), result)

    def test_excluded_pages_remove_existing_loader(self):
        for head in ['<meta name="robots" content="noindex">', '<meta name="village-ads" content="off">', '<meta http-equiv="refresh" content="0;url=/">']:
            page = '<html><head>' + head + ads.SCRIPT + '</head><body>Content</body></html>'
            self.assertNotIn('pagead/js/adsbygoogle.js', ads.ensure_adsense(page))

    def test_runtime_navigation_is_not_monetized(self):
        for filename in ['resource.b2af60bf767f.js', 'resource.js', 'article-redirect.c0e481df190f.js']:
            page = '<html><head>' + ads.SCRIPT + '</head><body><script src="' + filename + '"></script></body></html>'
            self.assertNotIn('pagead/js/adsbygoogle.js', ads.ensure_adsense(page))

    def test_support_links_and_idempotence(self):
        page = '<html><head></head><body><footer><button data-dialog="contact">联系邮箱</button><button data-dialog="ads">广告说明</button><a href="https://beian.miit.gov.cn/">备案信息待补充</a></footer></body></html>'
        result = ads.ensure_adsense(page)
        self.assertIn('/contact.html', result)
        self.assertIn('/privacy.html', result)
        self.assertNotIn('备案信息待补充', result)
        self.assertEqual(result, ads.ensure_adsense(result))

    def test_plain_text_verification_is_untouched(self):
        token = 'bd6e20df6a1a6050418b0f7349e17b3f'
        self.assertEqual(ads.ensure_adsense(token), token)

    def test_publisher_matches_ads_txt(self):
        expected = 'google.com, ' + ads.CLIENT.removeprefix('ca-') + ', DIRECT, f08c47fec0942fa0'
        self.assertIn(expected, (ROOT / 'dist/ads.txt').read_text().splitlines())

if __name__ == '__main__':
    unittest.main()
