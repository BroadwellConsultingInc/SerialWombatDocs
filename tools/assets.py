import hashlib, zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

def extract(docx):
    with zipfile.ZipFile(docx) as z:
        rel={x.get('Id'):x.get('Target') for x in ET.fromstring(z.read('word/_rels/document.xml.rels'))}
        doc=ET.fromstring(z.read('word/document.xml'))
        result=[]
        for image in doc.findall('.//{*}blip'):
            key=image.attrib['{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed']
            src=rel[key]
            data=z.read('word/'+src)
            name=hashlib.sha256(data).hexdigest()[:24]+Path(src).suffix.lower()
            result.append((name,data))
        return result

if __name__=='__main__':
    import sys
    for name,data in extract(sys.argv[1]):
        Path('docs/assets',name).write_bytes(data)
