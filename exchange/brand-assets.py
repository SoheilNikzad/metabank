"""Build branding overlays from existing MetaBank assets; leave upstream code intact."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import base64, io, json, shutil, sys
root=Path(sys.argv[1])
upstream=Path.home()/'deploy/metabank-exchange'
icon=Image.open('demo/assets/icon-512.png').convert('RGBA')
font=ImageFont.truetype('demo/assets/fonts/Outfit-variable.ttf',96)
def svg_image(im):
    buf=io.BytesIO(); im.save(buf,format='PNG')
    w,h=im.size; data=base64.b64encode(buf.getvalue()).decode()
    return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {w} {h}"><image width="{w}" height="{h}" xlink:href="data:image/png;base64,{data}"/></svg>'
for service in ['web-app','admin-panel']:
    src=upstream/service/'public/assets'
    dest=root/service
    shutil.copytree(src/'logo',dest/'logo',dirs_exist_ok=True)
    for p in (dest/'logo').glob('*.png'):
        with Image.open(p) as old: size=old.size
        icon.resize(size,Image.Resampling.LANCZOS).save(p)
    icon.save(dest/'favicon.ico',sizes=[(16,16),(32,32),(48,48)])
    shutil.copyfile(dest/'favicon.ico',dest/'logo/favicon.ico')
    (dest/'logo/logo-mini.svg').write_text(svg_image(icon))
    word='MetaBank Exchange'
    draw=ImageDraw.Draw(Image.new('RGBA',(1,1)))
    width=int(draw.textlength(word,font=font))+170
    logo=Image.new('RGBA',(width,150),'white')
    logo.alpha_composite(icon.resize((122,122),Image.Resampling.LANCZOS),(8,14))
    ImageDraw.Draw(logo).text((145,75),word,font=font,fill='black',anchor='lm')
    (dest/'logo/logo.svg').write_text(svg_image(logo))
    if service=='web-app':
        shutil.copytree(src/'locales',dest/'locales',dirs_exist_ok=True)
        for p in (dest/'locales').glob('*/translation.json'):
            d=json.loads(p.read_text())
            d['title']='متابانک اکسچنج' if p.parent.name=='fa' else 'MetaBank Exchange'
            if 'login' in d:d['login']['description']='MetaBank Exchange'
            if 'charts' in d:d['charts']['opexChart']='داخلی' if p.parent.name=='fa' else 'Internal'
            # Do not remove upstream copyright notices.
            p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
    for p in dest.rglob('*'):
        p.chmod(0o755 if p.is_dir() else 0o644)
    print(service,'generated',sum(x.is_file() for x in (dest/'logo').iterdir()),'logo assets')
