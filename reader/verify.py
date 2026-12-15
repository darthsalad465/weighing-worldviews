import json,re,html,sys,zipfile
import xml.etree.ElementTree as ET
W="{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
M="{http://schemas.openxmlformats.org/officeDocument/2006/math}"
docx,out=sys.argv[1],sys.argv[2]
body=ET.fromstring(zipfile.ZipFile(docx).read('word/document.xml')).find(W+'body')
src=[]
for e in body:
    if e.tag==W+'p':
        ps=e.find(f'{W}pPr/{W}pStyle')
        if ps is not None and ps.get(W+'val')=='TOC1': continue
    t=''.join(x.text or '' for x in e.iter() if x.tag in (W+'t',M+'t'))
    if t.strip()=='Contents': continue
    src.append(t)
S=re.sub(r'\s+','',''.join(src))
ix=open(out+'/index.html',encoding='utf-8').read()
man=json.JSONDecoder().raw_decode(ix[ix.index('window.BOOK = ')+len('window.BOOK = '):])[0]
parts=[man['front']]+[json.load(open(f"{out}/c/{c['id']}.json"))['html'] for c in man['chapters']]
O=re.sub(r'\s+','',html.unescape(re.sub(r'<[^>]+>','',''.join(parts))))
print(len(S),len(O),S==O)
if S!=O:
    i=next(i for i in range(min(len(S),len(O))) if S[i]!=O[i]); print(i,S[i-80:i+80]); print(O[i-80:i+80])
# number check: every digit sequence order identical
print(re.findall(r'\d+',S)==re.findall(r'\d+',O))
