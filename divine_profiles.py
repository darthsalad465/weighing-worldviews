"""Insert consistently framed introductions into the comparative chapters."""
from pathlib import Path
import json
import xml.etree.ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
ROOT = Path(__file__).resolve().parent
LEAD = "God or ultimate reality. "


def insert_profiles(body, make_para):
    profiles = json.loads((ROOT / "divine_profiles.json").read_text(encoding="utf-8"))
    originals = list(body)
    def plain(node):
        return "".join(x.text or "" for x in node.iter(W + "t")).strip()

    insertions = []
    cursor = 0
    for anchor, tradition, content in profiles:
        # Ordinary headings recur in the TOC; locate the copy in the chapter body.
        matches = [i for i in range(cursor, len(originals))
                   if plain(originals[i]).startswith(anchor)
                   and originals[i].find(f"{W}pPr/{W}pStyle") is not None
                   and not originals[i].find(f"{W}pPr/{W}pStyle").get(W + "val", "").lower().startswith("toc")]
        if len(matches) != 1:
            raise ValueError(f"{tradition}: expected one chapter anchor, got {len(matches)}")
        i = matches[0]
        # Leave each existing heading immediately above its new profile.
        offset = 1 if anchor.startswith(("7.7.", "7.5 ")) else 0
        insertions.append((i + offset, make_para(content, lead_bold=LEAD)))
        cursor = i + 1
    for i, node in reversed(insertions):
        body.insert(i, node)


def update_manuscript(src, dest, make_para):
    """Apply just this prose edit without rebuilding unrelated manuscript content."""
    from io import BytesIO
    from zipfile import ZipFile
    from lxml import etree
    with ZipFile(src) as zin:
        document = etree.fromstring(zin.read("word/document.xml"))
        body = document.find(W + "body")
        before = [etree.tostring(x) for x in body]
        def paragraph(content, lead_bold):
            return etree.fromstring(ET.tostring(make_para(content, lead_bold=lead_bold)))
        insert_profiles(body, paragraph)
        after = [etree.tostring(x) for x in body
                 if not "".join(y.text or "" for y in x.iter(W + "t")).startswith(LEAD)]
        if before != after:
            raise ValueError("Non-profile manuscript material changed")
        out = BytesIO()
        with ZipFile(out, "w") as zout:
            for entry in zin.infolist():
                payload = etree.tostring(document, encoding="UTF-8", xml_declaration=True, standalone=True) if entry.filename == "word/document.xml" else zin.read(entry)
                zout.writestr(entry, payload)
    Path(dest).write_bytes(out.getvalue())


if __name__ == "__main__":
    from build_rev10 import make_para
    import sys
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python divine_profiles.py Weighing_Worldviews_X.docx")
    update_manuscript(sys.argv[1], sys.argv[1], make_para)
