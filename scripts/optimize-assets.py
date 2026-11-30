"""Run with Pillow, fonttools and brotli installed. Original artwork is preserved."""
from pathlib import Path
import hashlib, json, re
from PIL import Image
from fontTools import subset
root=Path(__file__).resolve().parents[1]/'dist'
manifest={}
for source,width,quality in [('village-spring-day-v6.png',1920,85),('stage-pixel-atlas.png',1500,90),('side-hustle-shop-logo-selected.png',192,90)]:
    image=Image.open(root/'assets'/source)
    if image.width>width:
        image=image.resize((width,round(image.height*width/image.width)),Image.Resampling.LANCZOS)
    import io
    buf=io.BytesIO();image.save(buf,format='WEBP',quality=quality,method=6)
    data=buf.getvalue();name=Path(source).stem+'.'+hashlib.sha256(data).hexdigest()[:10]+'.webp'
    (root/'assets'/name).write_bytes(data);manifest[source]='assets/'+name
# Keep characters used by the current HTML, resource catalogues and interface scripts.
text=''.join(p.read_text() for p in root.glob('*.html'))
for p in root.glob('*.js'):
    if p.name not in ['route-articles.js','reading-articles.js','search-core.js']:text+=p.read_text()
options=subset.Options();options.flavor='woff2';options.desubroutinize=True
font=subset.load_font(str(root/'assets/fonts/ZCOOLKuaiLe-Regular.ttf'),options)
subsetter=subset.Subsetter(options=options);subsetter.populate(text=text);subsetter.subset(font)
output=root/'assets/fonts/village-ui.tmp.woff2';subset.save_font(font,str(output),options)
data=output.read_bytes();name='village-ui.'+hashlib.sha256(data).hexdigest()[:10]+'.woff2';output.rename(output.with_name(name))
manifest['ZCOOLKuaiLe-Regular.ttf']='assets/fonts/'+name
(root/'assets/performance-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
for old,new in manifest.items():print(old,'=>',new,(root/new).stat().st_size)
