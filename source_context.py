"""Generate the source context guide from its structured source data."""
import json
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
R = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'
REL = '{http://schemas.openxmlformats.org/package/2006/relationships}'
PREFIX = 'rId'
INTRO = (
    "These profiles give the author and intended audience where they can be identified, the work’s content, "
    "the time and place of composition, the likely purpose, and how this book uses it. A traditional "
    "attribution, a critical reconstruction, and a statement made inside the text are different kinds of evidence."
)
CAUTION = (
    "Composition is not the same as the setting of the story, the date of an oral tradition, "
    "or the date and findspot of a surviving manuscript. Where a work has several layers or no known writer, "
    "the entry says so. The guide covers the biblical books, additional canonical and noncanonical writings "
    "listed above, and named primary sources used in the comparative argument. These profiles do not score "
    "a tradition by how many sources it has or turn philosophical arguments into independent historical reports."
)
FIELDS = [('who','Who and audience'),('what','What'),('when','When'),('where','Where'),('why','Why'),('role','How this book uses it')]

def data():
    return json.loads((ROOT/'source_context.json').read_text(encoding='utf-8'))

def parts(rec):
    yield rec['title'] + '. ', True
    fields = FIELDS if 'who' in rec else [('what', 'What changed and why'), ('why', 'Reception and limits')]
    for key, label in fields:
        yield label + ': ', True
        yield rec[key].rstrip('. ') + '. ', False
    if rec['source']:
        yield 'Reference: ', True
        yield (rec['source_label'] if rec['source'].startswith('https://') else rec['source']) + '.', False

def ids(groups):
    urls=list(dict.fromkeys(rec['source'] for group in groups for rec in group['rows'] if rec['source'].startswith('https://')))
    return {u: PREFIX+str(i+701) for i,u in enumerate(urls)}

def docx_parts(make_para, make_heading2, make_heading3, make_run):
    groups=data()
    links=ids(groups)
    paragraphs=[make_heading2('F.6 Primary-source context guide'),make_para(INTRO),make_para(CAUTION)]
    for n, group in enumerate(groups,1):
        paragraphs.append(make_heading3(f"F.6.{n} {group['label']}"))
        for rec in group['rows']:
            para=make_para('')
            para.remove(para[-1])
            chunks=list(parts(rec))
            for i,(text,bold) in enumerate(chunks):
                node=make_run(text,font='Constantia',sz='22',color='142F48' if bold else '202C38',bold=bold)
                if i==len(chunks)-1 and rec['source'] in links:
                    link=ET.Element(W+'hyperlink',{R+'id':links[rec['source']]})
                    node.find(W+'rPr').append(ET.Element(W+'u',{W+'val':'single'}))
                    link.append(node)
                    para.append(link)
                else:
                    para.append(node)
            paragraphs.append(para)
    return paragraphs,links

def add_relationships(raw,links):
    ET.register_namespace('', REL[1:-1])
    rels=ET.fromstring(raw)
    used={el.get('Id') for el in rels}
    for url,rid in links.items():
        if rid in used: raise ValueError("Already present: "+rid)
        ET.SubElement(rels,REL+'Relationship', {
            'Id':rid, 'Type':R[1:-1]+'/hyperlink', 'Target':url, 'TargetMode':'External',
        })
    return ET.tostring(rels,encoding='utf-8',xml_declaration=True)
