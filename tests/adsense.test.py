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
                     '<meta http-equiv="refresh" content="0;url=/">', ads.SCRIPT]:
            page = '<html><head>' + head + '</head><body>Content</body></html>'
            self.assertEqual(ads.ensure_adsense(page), page)

    def test_idempotent_and_body_unchanged(self):
        page = '<html><HEAD><title>文章</title></HEAD><body><h1>内容</h1></body></html>'
        result = ads.ensure_adsense(page)
        self.assertEqual(result.replace(ads.SCRIPT, ''), page)
        self.assertEqual(ads.ensure_adsense(result), result)

    def test_publisher_matches_ads_txt(self):
        expected = 'google.com, ' + ads.CLIENT.removeprefix('ca-') + ', DIRECT, f08c47fec0942fa0'
        self.assertIn(expected, (ROOT / 'dist/ads.txt').read_text().splitlines())

if __name__ == '__main__':
    unittest.main()
