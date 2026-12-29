"""Compare a Google Docs API snapshot against the proposed URL registry.
Accept either documents.get JSON with tabs or the connector's flattened tabs.
No network requests, file writes or changes to the source document.
"""
import json
from pathlib import Path
import sys

def compare(doc, registry):
    if doc.get('documentId') != registry['documentId']:
        raise ValueError('Wrong source document')
    tabs = doc['tabs']
    if len(tabs) != 1 or tabs[0].get('childTabs'):
        raise ValueError('Review tab hierarchy before mapping this document')
    content = tabs[0].get('documentTab', tabs[0])['body']['content']
    old = {r['id']:r for r in registry['entries']}
    if len(old) != len(registry['entries']) or len({r['url'] for r in old.values()}) != len(old):
        raise ValueError('Duplicate heading ID or URL')
    changes, current, retained = [], [], []
    for block in content:
        p = block.get('paragraph', {})
        style = p.get('paragraphStyle', {})
        key = style.get('namedStyleType', '')
        if key != 'TITLE' and not key.startswith('HEADING_'):
            continue
        title = ''.join(i.get('textRun', {}).get('content','') for i in p['elements']).strip()
        if not title:
            continue  # Ignore for navigation only. The converter must preserve images.
        ident = style.get('headingId')
        if not ident or ident in current:
            raise ValueError('Missing or duplicate heading ID for ' + title)
        current.append(ident)
        level = 0 if key == 'TITLE' else int(key.split('_')[-1])
        if ident not in old:
            changes.append(['new', ident, title, level])
            continue
        row = old[ident]
        retained.append({'id':ident, 'url':row['url'], 'level':level, 'title':title})
        if (title,level) != (row['title'],row['level']):
            changes.append(['changed',ident,row['url'],title,level])
    for ident in old:
        if ident not in current:
            changes.append(['missing',ident,old[ident]['url']])
    if [i for i in current if i in old] != [i for i in old if i in current]:
        changes.append(['order changed'])
    return {'retained':retained,'review':changes}

if __name__ == '__main__':
    registry = json.loads((Path(__file__).resolve().parents[1]/'config/page-map.json').read_text(encoding='utf8'))
    result = compare(json.loads(Path(sys.argv[1]).read_text(encoding='utf8')), registry)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(1 if result['review'] else 0)
