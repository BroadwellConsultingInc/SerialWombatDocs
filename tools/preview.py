"""Create an offline, single-file proof from the verified pages."""
from verify import pages, registry, root
from pathlib import Path
from bs4 import BeautifulSoup
from urllib.parse import urlsplit
import html, sys, base64, mimetypes
ids={root/r['url'].strip('/'):r['id'] for r in registry['entries'] if r['kind']=='Page'}
title=html.escape(registry['entries'][0]['title'])
style=Path("docs/style.css").read_text(encoding='utf8')
output=['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+title+'</title><style>'+style+"""
body{font:17px/1.56 system-ui;color:#1e3541;margin:auto;padding:2vw 4vw;max-width:960px}
a{color:#006c65}h1{border-top:3px solid #1a867c;padding-top:1.2em;margin-top:2em}
.guide:first-of-type h1{text-align:center;margin-top:0}table{border-collapse:collapse}
.guide{overflow-wrap:anywhere}td{font-size:90%}nav{position:sticky;top:0;background:white;border-bottom:1px solid #ddd;padding:.75em 0}
[id]{scroll-margin-top:5em}nav a{text-decoration:none;font-weight:600}
@media print{nav{display:none}.guide{break-before:page}}
</style><body>""",f'<nav><a href="#{registry["entries"][1]["id"]}">↑ {html.escape(registry["entries"][1]["title"])}</a></nav>']
for folder,ident in ids.items():
    page=pages[folder]
    for a in page.select('a[href]'):
        u=urlsplit(a['href'])
        if not u.scheme:
            a['href']='#'+(u.fragment or ids[(folder/u.path).resolve()])
    for img in page.select('img'):
        src=folder/img['src']
        img['src']='data:'+mimetypes.guess_type(src.name)[0]+';base64,'+base64.b64encode(src.read_bytes()).decode()
    output.append(str(page))
Path(sys.argv[1]).write_text('\n'.join(output)+'</body></html>',encoding='utf8')
