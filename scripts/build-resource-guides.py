"""Publish the curated resource notes and their reader bundle locally."""
from pathlib import Path
import hashlib
import json
import re

root = Path(__file__).resolve().parents[1]
dist = root / 'dist'
reviews = json.loads((root / 'content/resource-guides/reviews.json').read_text())
(dist / 'resource-guides.json').write_text(json.dumps(reviews, ensure_ascii=False, separators=(',', ':')))
script = (dist / 'resource.js').read_text()
name = 'resource.' + hashlib.sha256(script.encode()).hexdigest()[:12] + '.js'
(dist / name).write_text(script)
page = dist / 'resource.html'
source = re.sub(r'src="resource\.[a-f0-9]+\.js"', 'src="' + name + '"', page.read_text())
page.write_text(source)
