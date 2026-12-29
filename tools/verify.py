"""Validate generated HTML against the registry and converted Markdown."""
from pathlib import Path
from urllib.parse import urlsplit
from bs4 import BeautifulSoup
import json
import re

root = Path('site').resolve()
registry = json.loads(Path('config/page-map.json').read_text(encoding='utf8'))
mapped = {x['url'].strip('/') for x in registry['entries'] if x['kind']=='Page'}
assert {p.parent.relative_to(root).as_posix().replace('.','') for p in root.rglob('index.html')} == mapped
pages={}
for key in mapped:
    p = root/key/'index.html'
    rendered=BeautifulSoup(p.read_text(encoding='utf8'),'html.parser').select_one('.guide')
    source=BeautifulSoup((Path('docs')/key/'index.md').read_text(encoding='utf8'),'html.parser').select_one('.guide')
    assert re.sub(r'\s+','',source.get_text())==re.sub(r'\s+','',rendered.get_text()),key
    pages[p.parent]=rendered
for e in registry['entries']:
    key=e['url'].split('#')[0].strip('/')
    assert pages[root/key].find(id=e['id']),e
for folder,page in pages.items():
    for item in page.select('a[href], img[src]'):
        u=urlsplit(item.get('href') or item.get('src'))
        if u.scheme: continue
        dest=(folder/u.path).resolve()
        assert dest.is_relative_to(root)
        if item.name=='img':
            assert dest.is_file(),dest
        else:
            assert dest in pages and (not u.fragment or pages[dest].find(id=u.fragment)),(folder,u)
index=json.loads((root/'search/search_index.json').read_text(encoding='utf8'))
assert not mapped-{p['location'].split('#')[0].strip('/') for p in index['docs']}
print(len(pages),'pages;',len(registry['entries']),'headings;',sum(len(p.select('img')) for p in pages.values()),'image placements')
