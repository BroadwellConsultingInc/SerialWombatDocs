"""Run from the repository root with a Google Docs JSON snapshot and matching DOCX."""
import collections
import html
import json
import posixpath
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET
from zipfile import ZipFile
import yaml
from assets import extract
from compare_outline import compare

def read(path):
    return json.loads(Path(path).read_text(encoding='utf8'))

def check(test, message):
    if not test:
        raise ValueError(message)

doc = read(sys.argv[1])
registry = read('config/page-map.json')
changes = compare(doc, registry)['review']
check(not changes, changes)
tab = doc['tabs'][0].get('documentTab',doc['tabs'][0])
entries = {r['id']:r for r in registry['entries']}
images = extract(sys.argv[2])
with ZipFile(sys.argv[2]) as z:
    xml = ET.fromstring(z.read('word/document.xml'))
extents = xml.findall('.//{*}inline/{*}extent')
check(len(images)==len(extents),'Check floating images')
esc = html.escape
pages = {}
nav = []
page = '/'
stats = collections.Counter()
numbering = {}
report = {}
plain = []
toc = []
for r in entries.values():
    if r['level'] and not r['url'].startswith('/#'):
        toc.append('<li class="depth%d"><a href="%s">%s</a></li>' % (
            r['level'],esc(r['url'].lstrip('/') or './'),esc(r['title'])))

def link(url):
    path,sep,frag = url.partition('#')
    dest = posixpath.relpath(path,page)
    return dest+'/' + sep+frag

def inline(i):
    if 'pageBreak' in i:
        stats['page_breaks']+=1
        return ''
    if 'inlineObjectElement' in i:
        j = stats['placements']
        obj = tab['inlineObjects'][i['inlineObjectElement']['inlineObjectId']]['inlineObjectProperties']['embeddedObject']
        w,h = [obj['size'][k]['magnitude'] for k in ('width','height')]
        check(all(abs(float(extents[j].get(k))/12700-v)<1 for k,v in [('cx',w),('cy',h)]),f'Check image order at {j}')
        stats['placements']+=1
        alt = esc(obj.get('description') or obj.get('title') or '')
        src = posixpath.relpath('/assets/'+images[j][0],page)
        value = f'<img loading="lazy" width="{round(w*4/3)}" alt="{alt}" src="{src}">'
        ref = i['inlineObjectElement'].get('textStyle',{}).get('link')
        if ref:
            dest = ref.get('url','')
            check(urlsplit(dest).scheme in ('http','https'),ref)
            stats['image_links']+=1
            value=f'<a href="{esc(dest)}">{value}</a>'
        return value
    run = i['textRun']
    s = run.get('textStyle',{})
    value = esc(run['content'].rstrip('\n')).replace('\u000b','<br>')
    if not value:
        return ''
    for flag,tag in [('bold','strong'),('italic','em'),('underline','u'),('strikethrough','s')]:
        if s.get(flag):
            value = f'<{tag}>{value}</{tag}>'
    tag={'SUPERSCRIPT':'sup','SUBSCRIPT':'sub'}.get(s.get('baselineOffset'))
    if tag:
        value=f'<{tag}>{value}</{tag}>'
    if s.get('weightedFontFamily',{}).get('fontFamily') in ('Roboto Mono','Courier New'):
        value='<code>'+value+'</code>'
    ref = s.get('link')
    if ref:
        if 'heading' in ref:
            dest=link(entries[ref['heading']['id']]['url'])
            stats['internal_links']+=1
        else:
            dest=ref['url']
            check(urlsplit(dest).scheme in ('http','https','mailto'),dest)
            stats['external_links']+=1
        value=f'<a href="{esc(dest)}">{value}</a>'
    return value

def render(blocks,cell=False):
    global page
    out=[]
    active=None
    nested=[]
    def emit(v):
        (out if cell else pages[page]).append(v)
    for block in blocks:
        p=block.get('paragraph',{})
        bullet=p.get('bullet')
        lid=bullet['listId'] if bullet else None
        depth=bullet.get('nestingLevel',0) if bullet else 0
        while nested and (active!=lid or len(nested)>depth):
            emit(f'</{nested.pop()}></li>')
        if active and active!=lid:
            emit(f'</{tag}>')
            active=None
        if 'sectionBreak' in block:
            continue
        if 'tableOfContents' in block:
            emit('<div class="contents"><ul>'+''.join(toc)+'</ul></div>')
            continue
        if 'table' in block:
            stats['tables']+=1
            rows=[]
            for row in block['table']['tableRows']:
                cells=[]
                for c in row['tableCells']:
                    style=c.get('tableCellStyle',{})
                    attrs=''.join(f' {k}="{style[k]}"' for k in ('rowSpan','columnSpan') if style.get(k,1)>1).replace('columnSpan','colspan')
                    cells.append(f'<td{attrs}>'+render(c['content'],True)+'</td>')
                rows.append('<tr>'+''.join(cells)+'</tr>')
            emit('<div class="table-scroll"><table><tbody>'+''.join(rows)+'</tbody></table></div>')
            continue
        check(p, list(block))
        style=p.get('paragraphStyle',{})
        title=entries.get(style.get('headingId'))
        if title and title['kind']=='Page':
            page=title['url']
            pages[page]=[]
            file=page.strip('/')+'/index.md' if page!='/' else 'index.md'
            if title['level']==2:
                if isinstance(nav[-1],str):
                    nav[-1]={entries[parent]['title']:[nav[-1]]}
                next(iter(nav[-1].values())).append(file)
            else:
                nav.append(file)
                parent=title['id']
        parts=p['elements']
        text=''.join(i.get('textRun',{}).get('content','') for i in parts)
        plain.append(text)
        value=''.join(inline(i) for i in parts)
        if title:
            level=max(2,title['level'])
            if title['kind']=='Page':
                level=1
            emit(f'<h{level} id="{title["id"]}">{value}</h{level}>')
        elif bullet:
            if depth:
                check(active==lid and depth<=len(nested)+1, 'Missing parent list item')
                if depth>len(nested):
                    target=out if cell else pages[page]
                    check(target[-1].endswith('</li>'), 'No parent list item')
                    target[-1]=target[-1][:-5]
                    fmt=tab['lists'][lid]['listProperties']['nestingLevels'][depth]
                    nested.append('ol' if fmt.get('glyphType')=='DECIMAL' else 'ul')
                    emit('<'+nested[-1]+'>')
                emit('<li>'+value+'</li>')
                stats['list_items']+=1
                continue
            fmt=tab['lists'][lid]['listProperties']['nestingLevels'][0]
            tag='ol' if fmt.get('glyphType')=='DECIMAL' else 'ul'
            numbering[lid]=numbering.get(lid,fmt.get('startNumber',1)-1)+1
            if not active:
                active=lid
                emit(f'<ol start="{numbering[lid]}">' if tag=='ol' else '<ul>')
            emit('<li>'+value+'</li>')
            stats['list_items']+=1
        elif value.strip():
            align={'CENTER':'center','END':'right'}.get(style.get('alignment'),'left')
            emit(f'<p class="sw {align}">{value}</p>')
    while nested:
        emit(f'</{nested.pop()}></li>')
    if active:
        emit(f'</{tag}>')
    return ''.join(out)

render(tab['body']['content'])
check(stats['placements']==len(images),'Image count mismatch')
check(len(pages)==sum(x['kind']=='Page' for x in entries.values()),'Page count mismatch')
from bs4 import BeautifulSoup
norm=lambda s:re.sub(r'\s+','',s)
soup=BeautifulSoup(''.join(''.join(v) for v in pages.values()),'html.parser')
for el in soup.select('.contents'):el.decompose()
check(norm(soup.get_text())==norm(''.join(plain)), 'Body text mismatch')
root=Path('docs')
(root/'assets').mkdir(parents=True,exist_ok=True)
for name,data in images:
    (root/'assets'/name).write_bytes(data)
# Use the source headings as the landing page navigation for split chapters.
children = collections.defaultdict(list)
for child in entries.values():
    if child['level']==1:
        chapter=child
    elif child['level']==2 and child['kind']=='Page' and chapter.get('indexChildren'):
        children[chapter['url']].append(child)

for entry in entries.values():
    if entry['kind']!='Page':continue
    dest=root/entry['url'].strip('/')/'index.md'
    dest.parent.mkdir(parents=True,exist_ok=True)
    body='\n'.join(pages[entry['url']])
    if children[entry['url']]:
        items=[]
        for child in children[entry['url']]:
            url=posixpath.relpath(child['url'],entry['url'])+'/'
            items.append(f'<li><a href="{esc(url)}">{esc(child["title"])}</a></li>')
        body+='\n<nav class="chapter-index"><ul>'+''.join(items)+'</ul></nav>'
    meta=yaml.safe_dump({'title':entry['title']},allow_unicode=True)
    dest.write_text('---\n'+meta+'---\n\n<div class="guide">\n'+body+'\n</div>\n',encoding='utf8')
config={'site_name':registry['entries'][0]['title'],'theme':{'name':'material','font':False,'icon':{'logo':'material/chip'},'features':['navigation.indexes','navigation.top'],'palette':{'primary':'custom','accent':'teal'}},'extra_css':['style.css'],'nav':nav}
Path('mkdocs.yml').write_text(yaml.safe_dump(config,sort_keys=False,allow_unicode=True),encoding='utf8')
print(dict(stats),len(pages),'pages')
