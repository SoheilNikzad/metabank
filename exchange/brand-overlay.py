"""Generate local title and manifest overlays from the existing upstream frontend images."""
import json, pathlib, re, subprocess, sys
root=pathlib.Path(sys.argv[1]); root.mkdir(parents=True,exist_ok=True)
for service,title in [('web-app','MetaBank Exchange'),('admin-panel','MetaBank Exchange Admin')]:
    dest=root/service; dest.mkdir(exist_ok=True)
    c='metabank-exchange-smoke-'+service+'-1'
    def read(path):
        return subprocess.check_output(['docker','exec',c,'cat','/var/www/opex/html/'+path],text=True)
    html=read('index.html')
    if re.search(r'<title[^>]*>.*?</title>',html,re.I|re.S):
        html=re.sub(r'<title[^>]*>.*?</title>',f'<title>{title}</title>',html,flags=re.I|re.S)
    else:
        html=re.sub(r'</head>',f'<title>{title}</title></head>',html,count=1,flags=re.I)
    html=re.sub(r'<meta\s+name="description"[^>]*>',f'<meta name="description" content="{title}"/>',html,flags=re.I)
    (dest/'index.html').write_text(html)
    manifest=json.loads(read('assets/manifest.json'))
    manifest.update(name=title,short_name='MetaBank' if service=='web-app' else 'MetaBank Admin')
    (dest/'manifest.json').write_text(json.dumps(manifest,indent=2))
    for p in dest.iterdir():p.chmod(0o644)
    print(service,title)
