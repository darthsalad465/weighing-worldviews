"""
Build Weighing Worldviews — Revision X (Weighing_Worldviews_X.docx)
directly from Weighing_Worldviews_IX.docx while preserving 100% of Revision IX's
OOXML styles, headers, footers, numbering, equations, and typography.

Additions in Revision X:
  1. Front matter updates (Title page -> Tenth Revision, Reading Paths, Authorship, Abstract).
  2. Three new publication-grade existence-scale diagrams in §§4.14–4.15:
       - Figure 1b: The cosmic-to-personal rarity cascade (linear + double-exponential chasm)
       - Figure 1c: Ancestral explosion vs. pedigree collapse & contact-pool sensitivity
       - Figure 1d: What these chances look like at human scale (end of §4.14)
       - Figure 1e: Many-sites saturation & retrospective specificity cancellation (§4.15.5)
  3. Comprehensive new §4.27: The Simulation Hypothesis: Created Reality Without Ultimate Theism
       - Covers Bostrom's trilemma, Descartes' skepticism, computational consciousness,
         quantum scaling & lazy rendering, observer demographics & ethical filter,
         nested simulations & finite-compute regress, empirical tests & falsifiability,
         simulator-as-God vs. relocation of ultimate mystery.
  4. New §9.22: Incorporating Simulated Existence and Separating Three Ultimate Questions
       - Splits Physicalist Naturalism (0.31) into Unsimulated (0.27) + Naturalistic Simulation (0.04)
       - Separates Q1 (observable universe intentionally created), Q2 (ultimate intelligent
         foundation), and Q3 (at least one deity, with simulator classification sensitivity)
       - Full sensitivity table + Figure 5 & Figure 6
  5. Updated Chapter 11 (§11.4 and new §§11.12–11.13), Appendix A (Propositions 63–66),
     Appendix E (Revision X note), Appendix H (H.9), and 12 verified Bibliography entries.
"""

import os
import re
import zipfile
import xml.etree.ElementTree as ET
from PIL import Image

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_DOCX = os.path.join(BASE_DIR, "archive", "Weighing Worldviews IX.docx")
OUT_DOCX = os.path.join(BASE_DIR, "Weighing_Worldviews_X.docx")
FIG_DIR = os.path.join(BASE_DIR, "figures")

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
WP_NS = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
PIC_NS = "http://schemas.openxmlformats.org/drawingml/2006/picture"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
XML_NS = "http://www.w3.org/XML/1998/namespace"

# Register common OOXML prefixes so serialized XML stays clean and Word-native
NS_MAP = {
    "w": W_NS,
    "wp": WP_NS,
    "a": A_NS,
    "pic": PIC_NS,
    "r": R_NS,
    "m": "http://schemas.openxmlformats.org/officeDocument/2006/math",
    "mc": "http://schemas.openxmlformats.org/markup-compatibility/2006",
    "w14": "http://schemas.microsoft.com/office/word/2010/wordml",
    "w15": "http://schemas.microsoft.com/office/word/2012/wordml",
    "wps": "http://schemas.microsoft.com/office/word/2010/wordprocessingShape",
    "v": "urn:schemas-microsoft-com:vml",
    "o": "urn:schemas-microsoft-com:office:office",
}
for prefix, uri in NS_MAP.items():
    ET.register_namespace(prefix, uri)


def qn(ns, tag):
    return f"{{{ns}}}{tag}"


def w(tag):
    return qn(W_NS, tag)


def make_run(text, font="Constantia", sz="22", color="202C38", bold=False, italic=False):
    r = ET.Element(w("r"))
    rPr = ET.SubElement(r, w("rPr"))
    rFonts = ET.SubElement(rPr, w("rFonts"))
    rFonts.set(w("ascii"), font)
    rFonts.set(w("hAnsi"), font)
    if bold:
        ET.SubElement(rPr, w("b"))
    else:
        b = ET.SubElement(rPr, w("b"))
        b.set(w("val"), "0")
    if italic:
        ET.SubElement(rPr, w("i"))
    else:
        i = ET.SubElement(rPr, w("i"))
        i.set(w("val"), "0")
    c = ET.SubElement(rPr, w("color"))
    c.set(w("val"), color)
    s = ET.SubElement(rPr, w("sz"))
    s.set(w("val"), sz)
    t = ET.SubElement(r, w("t"))
    t.set(qn(XML_NS, "space"), "preserve")
    t.text = text
    return r


M_NS = NS_MAP["m"]


def m(tag):
    return qn(M_NS, tag)


def make_math_run(text):
    r = ET.Element(m("r"))
    rPr = ET.SubElement(r, m("rPr"))
    ET.SubElement(rPr, m("nor"))
    t = ET.SubElement(r, m("t"))
    t.set(qn(XML_NS, "space"), "preserve")
    t.text = text
    return r


def make_omath(items):
    """Inline Office Math. Each item is plain text, or ("sub"|"sup", base, script)."""
    o = ET.Element(m("oMath"))
    for item in items:
        if isinstance(item, str):
            o.append(make_math_run(item))
            continue
        kind, base, script = item
        s = ET.SubElement(o, m("sSub" if kind == "sub" else "sSup"))
        ET.SubElement(s, m("e")).append(make_math_run(base))
        ET.SubElement(s, m(kind)).append(make_math_run(script))
    return o


def make_math_para(segments):
    """Body paragraph mixing text (str) and inline math (list of make_omath items)."""
    p = make_para(segments[0])
    for seg in segments[1:]:
        p.append(make_run(seg) if isinstance(seg, str) else make_omath(seg))
    return p


def make_heading2(text, page_break=False):
    p = ET.Element(w("p"))
    pPr = ET.SubElement(p, w("pPr"))
    ps = ET.SubElement(pPr, w("pStyle"))
    ps.set(w("val"), "Heading2")
    ET.SubElement(pPr, w("keepNext"))
    ET.SubElement(pPr, w("keepLines"))
    if page_break:
        ET.SubElement(pPr, w("pageBreakBefore"))
    ET.SubElement(pPr, w("widowControl"))
    sp = ET.SubElement(pPr, w("spacing"))
    sp.set(w("before"), "280")
    sp.set(w("after"), "140")
    sp.set(w("line"), "250")
    sp.set(w("lineRule"), "auto")
    p.append(make_run(text, font="Baskerville", sz="36", color="142F48", bold=False))
    return p


def make_heading3(text):
    p = ET.Element(w("p"))
    pPr = ET.SubElement(p, w("pPr"))
    ps = ET.SubElement(pPr, w("pStyle"))
    ps.set(w("val"), "Heading3")
    ET.SubElement(pPr, w("keepNext"))
    ET.SubElement(pPr, w("keepLines"))
    ET.SubElement(pPr, w("widowControl"))
    sp = ET.SubElement(pPr, w("spacing"))
    sp.set(w("before"), "200")
    sp.set(w("after"), "110")
    sp.set(w("line"), "250")
    sp.set(w("lineRule"), "auto")
    p.append(make_run(text, font="Constantia", sz="27", color="226867", bold=True))
    return p


def make_para(text, lead_bold=None):
    p = ET.Element(w("p"))
    pPr = ET.SubElement(p, w("pPr"))
    kn = ET.SubElement(pPr, w("keepNext"))
    kn.set(w("val"), "0")
    kl = ET.SubElement(pPr, w("keepLines"))
    kl.set(w("val"), "0")
    ET.SubElement(pPr, w("widowControl"))
    sp = ET.SubElement(pPr, w("spacing"))
    sp.set(w("before"), "0")
    sp.set(w("after"), "120")
    sp.set(w("line"), "274")
    sp.set(w("lineRule"), "auto")
    if lead_bold:
        p.append(make_run(lead_bold, font="Constantia", sz="22", color="142F48", bold=True))
    p.append(make_run(text, font="Constantia", sz="22", color="202C38", bold=False))
    return p


def make_callout(label, text):
    """Shaded teal-bordered Finding / Verdict box matching Revision IX."""
    p = ET.Element(w("p"))
    pPr = ET.SubElement(p, w("pPr"))
    kn = ET.SubElement(pPr, w("keepNext"))
    kn.set(w("val"), "0")
    ET.SubElement(pPr, w("keepLines"))
    ET.SubElement(pPr, w("widowControl"))
    sp = ET.SubElement(pPr, w("spacing"))
    sp.set(w("before"), "100")
    sp.set(w("after"), "180")
    sp.set(w("line"), "274")
    sp.set(w("lineRule"), "auto")
    shd = ET.SubElement(pPr, w("shd"))
    shd.set(w("fill"), "EDF3F2")
    pb = ET.SubElement(pPr, w("pBdr"))
    left = ET.SubElement(pb, w("left"))
    left.set(w("val"), "single")
    left.set(w("sz"), "20")
    left.set(w("space"), "5")
    left.set(w("color"), "226867")
    ind = ET.SubElement(pPr, w("ind"))
    ind.set(w("left"), "200")
    ind.set(w("right"), "120")
    p.append(make_run(label + " ", font="Constantia", sz="22", color="226867", bold=True))
    p.append(make_run(text, font="Constantia", sz="22", color="142F48", bold=False))
    return p


def make_warning_callout(label, text):
    """Shaded soft-yellow amber-bordered Reader Note / Warning box."""
    p = ET.Element(w("p"))
    pPr = ET.SubElement(p, w("pPr"))
    kn = ET.SubElement(pPr, w("keepNext"))
    kn.set(w("val"), "0")
    ET.SubElement(pPr, w("keepLines"))
    ET.SubElement(pPr, w("widowControl"))
    sp = ET.SubElement(pPr, w("spacing"))
    sp.set(w("before"), "120")
    sp.set(w("after"), "180")
    sp.set(w("line"), "274")
    sp.set(w("lineRule"), "auto")
    shd = ET.SubElement(pPr, w("shd"))
    shd.set(w("fill"), "FFF8E6")
    pb = ET.SubElement(pPr, w("pBdr"))
    left = ET.SubElement(pb, w("left"))
    left.set(w("val"), "single")
    left.set(w("sz"), "24")
    left.set(w("space"), "6")
    left.set(w("color"), "C98A2B")
    ind = ET.SubElement(pPr, w("ind"))
    ind.set(w("left"), "200")
    ind.set(w("right"), "120")
    p.append(make_run(label + " ", font="Constantia", sz="22", color="8A5A10", bold=True))
    p.append(make_run(text, font="Constantia", sz="22", color="2A2215", bold=False))
    return p


def make_caption_title(text):
    p = ET.Element(w("p"))
    pPr = ET.SubElement(p, w("pPr"))
    ET.SubElement(pPr, w("keepNext"))
    ET.SubElement(pPr, w("keepLines"))
    ET.SubElement(pPr, w("widowControl"))
    sp = ET.SubElement(pPr, w("spacing"))
    sp.set(w("before"), "180")
    sp.set(w("after"), "80")
    sp.set(w("line"), "247")
    sp.set(w("lineRule"), "auto")
    p.append(make_run(text, font="Calibri", sz="20", color="9B572E", bold=True))
    return p


def make_how_to_read(text):
    p = ET.Element(w("p"))
    pPr = ET.SubElement(p, w("pPr"))
    kn = ET.SubElement(pPr, w("keepNext"))
    kn.set(w("val"), "0")
    ET.SubElement(pPr, w("keepLines"))
    ET.SubElement(pPr, w("widowControl"))
    sp = ET.SubElement(pPr, w("spacing"))
    sp.set(w("before"), "80")
    sp.set(w("after"), "200")
    sp.set(w("line"), "247")
    sp.set(w("lineRule"), "auto")
    p.append(make_run("How to read this   ", font="Calibri", sz="18", color="226867", bold=True))
    p.append(make_run(text, font="Calibri", sz="18", color="455F71", bold=False))
    return p


def make_image_para(rid, doc_pr_id, filename, img_path, target_cx=5879592):
    with Image.open(img_path) as im:
        w_px, h_px = im.size
    cx = target_cx
    cy = int(round(cx * (h_px / w_px)))

    p = ET.Element(w("p"))
    pPr = ET.SubElement(p, w("pPr"))
    ET.SubElement(pPr, w("keepNext"))
    ET.SubElement(pPr, w("keepLines"))
    ET.SubElement(pPr, w("widowControl"))
    sp = ET.SubElement(pPr, w("spacing"))
    sp.set(w("before"), "160")
    sp.set(w("after"), "40")
    sp.set(w("line"), "240")
    sp.set(w("lineRule"), "auto")

    r = ET.SubElement(p, w("r"))
    drawing = ET.SubElement(r, w("drawing"))
    inline = ET.SubElement(drawing, qn(WP_NS, "inline"))
    ext = ET.SubElement(inline, qn(WP_NS, "extent"))
    ext.set("cx", str(cx))
    ext.set("cy", str(cy))
    docPr = ET.SubElement(inline, qn(WP_NS, "docPr"))
    docPr.set("id", str(doc_pr_id))
    docPr.set("name", f"Picture {doc_pr_id}")
    cNv = ET.SubElement(inline, qn(WP_NS, "cNvGraphicFramePr"))
    locks = ET.SubElement(cNv, qn(A_NS, "graphicFrameLocks"))
    locks.set("noChangeAspect", "1")
    graphic = ET.SubElement(inline, qn(A_NS, "graphic"))
    gd = ET.SubElement(graphic, qn(A_NS, "graphicData"))
    gd.set("uri", PIC_NS)
    pic = ET.SubElement(gd, qn(PIC_NS, "pic"))
    nvPicPr = ET.SubElement(pic, qn(PIC_NS, "nvPicPr"))
    cNvPr = ET.SubElement(nvPicPr, qn(PIC_NS, "cNvPr"))
    cNvPr.set("id", "0")
    cNvPr.set("name", filename)
    ET.SubElement(nvPicPr, qn(PIC_NS, "cNvPicPr"))
    blipFill = ET.SubElement(pic, qn(PIC_NS, "blipFill"))
    blip = ET.SubElement(blipFill, qn(A_NS, "blip"))
    blip.set(qn(R_NS, "embed"), rid)
    stretch = ET.SubElement(blipFill, qn(A_NS, "stretch"))
    ET.SubElement(stretch, qn(A_NS, "fillRect"))
    spPr = ET.SubElement(pic, qn(PIC_NS, "spPr"))
    xfrm = ET.SubElement(spPr, qn(A_NS, "xfrm"))
    off = ET.SubElement(xfrm, qn(A_NS, "off"))
    off.set("x", "0")
    off.set("y", "0")
    ext2 = ET.SubElement(xfrm, qn(A_NS, "ext"))
    ext2.set("cx", str(cx))
    ext2.set("cy", str(cy))
    prst = ET.SubElement(spPr, qn(A_NS, "prstGeom"))
    prst.set("prst", "rect")
    return p


def make_table(headers, rows, col_widths):
    """Build a cleanly styled Revision IX navy-header table (total width = 9303 dxa)."""
    tbl = ET.Element(w("tbl"))
    tblPr = ET.SubElement(tbl, w("tblPr"))
    tblW = ET.SubElement(tblPr, w("tblW"))
    tblW.set(w("type"), "auto")
    tblW.set(w("w"), "0")
    tl = ET.SubElement(tblPr, w("tblLayout"))
    tl.set(w("type"), "fixed")
    cm = ET.SubElement(tblPr, w("tblCellMar"))
    for side in ("top", "bottom", "left", "right"):
        m = ET.SubElement(cm, w(side))
        m.set(w("w"), "55")
        m.set(w("type"), "dxa")

    grid = ET.SubElement(tbl, w("tblGrid"))
    for cw in col_widths:
        gc = ET.SubElement(grid, w("gridCol"))
        gc.set(w("w"), str(cw))

    def add_row(cells, is_header=False, shaded=False):
        tr = ET.SubElement(tbl, w("tr"))
        trPr = ET.SubElement(tr, w("trPr"))
        ET.SubElement(trPr, w("cantSplit"))
        if is_header:
            ET.SubElement(trPr, w("tblHeader"))
        for val, cw in zip(cells, col_widths):
            tc = ET.SubElement(tr, w("tc"))
            tcPr = ET.SubElement(tc, w("tcPr"))
            tcW = ET.SubElement(tcPr, w("tcW"))
            tcW.set(w("type"), "dxa")
            tcW.set(w("w"), str(cw))
            va = ET.SubElement(tcPr, w("vAlign"))
            va.set(w("val"), "center")
            if is_header:
                shd = ET.SubElement(tcPr, w("shd"))
                shd.set(w("fill"), "142F48")
            elif shaded:
                shd = ET.SubElement(tcPr, w("shd"))
                shd.set(w("fill"), "F3F6F8")
            p = ET.SubElement(tc, w("p"))
            pPr = ET.SubElement(p, w("pPr"))
            if is_header:
                ET.SubElement(pPr, w("keepNext"))
            ET.SubElement(pPr, w("keepLines"))
            ET.SubElement(pPr, w("widowControl"))
            sp = ET.SubElement(pPr, w("spacing"))
            sp.set(w("before"), "25")
            sp.set(w("after"), "25")
            sp.set(w("line"), "240")
            sp.set(w("lineRule"), "auto")
            p.append(make_run(
                val,
                font="Calibri",
                sz="18",
                color="FFFFFF" if is_header else "202C38",
                bold=is_header,
            ))
        return tr

    add_row(headers, is_header=True)
    for idx, row in enumerate(rows):
        add_row(row, is_header=False, shaded=(idx % 2 == 1))
    return tbl


def make_bib_para(text):
    p = ET.Element(w("p"))
    pPr = ET.SubElement(p, w("pPr"))
    kn = ET.SubElement(pPr, w("keepNext"))
    kn.set(w("val"), "0")
    ET.SubElement(pPr, w("keepLines"))
    ET.SubElement(pPr, w("widowControl"))
    sp = ET.SubElement(pPr, w("spacing"))
    sp.set(w("before"), "0")
    sp.set(w("after"), "100")
    sp.set(w("line"), "257")
    sp.set(w("lineRule"), "auto")
    ind = ET.SubElement(pPr, w("ind"))
    ind.set(w("left"), "300")
    ind.set(w("hanging"), "300")
    p.append(make_run(text, font="Constantia", sz="20", color="202C38", bold=False))
    return p


def elem_text(elem):
    return "".join(t.text or "" for t in elem.findall(f".//{w('t')}"))


def replace_para_text(p, old, new):
    """Replace text across runs cleanly if contained, else rebuild paragraph runs."""
    full = elem_text(p)
    if old not in full:
        return False
    # Try simple single-run replacement first to preserve exact formatting
    for t in p.findall(f".//{w('t')}"):
        if t.text and old in t.text:
            t.text = t.text.replace(old, new)
            return True
    # Fallback: replace full text in first run and clear remaining text nodes
    ts = p.findall(f".//{w('t')}")
    if ts:
        ts[0].text = full.replace(old, new)
        for t in ts[1:]:
            t.text = ""
        return True
    return False


def replace_across_runs(p, old, new):
    """Replace every occurrence of old in paragraph p, even when it spans runs.

    The replacement text goes into the run where the match starts, so it keeps
    that run's formatting; the rest of the matched text is removed from the
    following runs. Returns the number of replacements made.
    """
    ts = [t for t in p.iter(w("t"))]
    full = "".join(t.text or "" for t in ts)
    starts = []
    pos = full.find(old)
    while pos != -1:
        starts.append(pos)
        pos = full.find(old, pos + len(old))
    for start in reversed(starts):
        end = start + len(old)
        offset = 0
        first = True
        for t in ts:
            text = t.text or ""
            t_start, t_end = offset, offset + len(text)
            offset = t_end
            if t_end <= start or t_start >= end:
                continue
            a = max(start, t_start) - t_start
            b = min(end, t_end) - t_start
            if first:
                t.text = text[:a] + new + text[b:]
                first = False
            else:
                t.text = text[:a] + text[b:]
            t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
        # re-read node texts for any earlier occurrence
    return len(starts)


# Revision XI review fixes, applied as a final pass over every paragraph in the
# body (table cells included). Each entry is (old, new, expected number of
# paragraphs changed); the build stops if a count does not match, so a change
# in the source text cannot silently skip a fix.
REV11_TEXT_FIXES = [
    # 1. Naturalism's lead: call it slight, as §3.2.6 defines the term.
    ("There are two comparisons here. Naturalism has the largest named family share.",
     "There are two comparisons here. Naturalism has the largest named family share, but by the standard in §3.2.6 its lead over the purposive family is slight, because reasonable changes to central assumptions reverse it. Figures in this chapter are rounded to whole percentages because the inputs are judgments; §9.22 and Appendix I give the exact values so that each calculation can be checked.", 1),
    ("The difference is substantial within this model. It remains sensitive to what a good creator would be expected to prevent.",
     "Against perfect theism alone the gap is wider, about 24 points. It narrows most when less weight is given to what a good creator would be expected to prevent: with no penalty for suffering in the engine, naturalism receives about 34% and perfect theism about 30%.", 1),
    ("Which account leads? Naturalism as a family. The ranking of religions changes with the boundaries of each hypothesis. A clear family lead is compatible with substantial uncertainty about the truth of any complete view.",
     "Which account leads? Naturalism as a family, by a slight margin in the sense of §3.2.6: the reasonable changes named in §11.1 put the purposive family ahead. The ranking of religions changes with the boundaries of each hypothesis. A slight family lead is compatible with substantial uncertainty about the truth of any complete view.", 1),
    ("Naturalism has a clear numerical lead over perfect theism here, but the evidence does not settle a complete worldview.",
     "Naturalism leads perfect theism numerically here, its lead over the purposive family is slight (§11.1), and the evidence does not settle a complete worldview.", 1),
    ("First as a family, clear lead held with low confidence",
     "First as a family, slight lead held with low confidence", 1),
    ("For the naturalist reader. Naturalism leads perfect theism by 25.3 percentage points and the purposive family by 8.3.",
     "For the naturalist reader. Naturalism leads perfect theism by about 24 percentage points and the purposive family by about 7, a slight lead that reasonable changes reverse (§11.1).", 1),
    # 2. Revision IX figures that were still presented as current.
    ("With readings mixed, Islam receives 1.19%. Removing the conflict over execution raises it to 2.35%.",
     "With readings mixed, Islam receives about 1%. Removing the conflict over execution roughly doubles it, to about 2%.", 1),
    ("The classical and moderate branches together receive 1.76%, above either Islam or Nicene Christianity separately.",
     "The classical and moderate branches together receive about 2%, above either Islam or Nicene Christianity separately.", 1),
    ("A broader divine vindication of Jesus, including prophetic and Nicene branches, receives 3.41%.",
     "A broader divine vindication of Jesus, including prophetic and Nicene branches, receives about 3%.", 1),
    ("The revised analysis retains 42.39% as a reproducible reference for any deity. Separating half the old log penalty and assigning equal biological predictions gives 44.27%.",
     "The revised analysis retains about 42% as a reproducible reference for any deity (about 43% in the Revision X ledger of §9.22). Separating half the old log penalty and assigning equal biological predictions gives about 44% (about 45% in Revision X).", 1),
    ("The baseline gives perfect theism 18.6% against 43.9% for naturalism.",
     "The baseline gives perfect theism 18.9% against 43.1% for naturalism (18.6% against 43.9% in Revision IX).", 1),
    ("Strongly disfavored overall at 1.23%.", "Strongly disfavored overall at 1.25%.", 1),
    ("Strongly disfavored overall at 1.19%.", "Strongly disfavored overall at 1.21%.", 1),
    ("The ranking depends on judgments about which reasonable people disagree. The following tables show what happens when those judgments change.",
     "The ranking depends on judgments about which reasonable people disagree. The following tables show what happens when those judgments change. These tables, and those in §§9.12–9.21, were computed with the Revision IX model. Section 9.22 adds naturalistic simulation, which moves naturalism from 43.90% to 43.13% and any deity from 42.39% to 43.09%; every other family share moves by less than one point at the reference inputs. Current figures are in §9.22 and Chapter 11.", 1),
    # 5. Summary places round to whole percentages, because the inputs are
    #    judgments. Chapter 9, the appendices and the engine keep exact figures
    #    so every calculation can be checked.
    ("And it must state the result in a form that a reader can check, dispute and revise.",
     "And it must state the result in a form that a reader can check, dispute and revise. For that reason this chapter, like Appendix I, gives results to two decimal places; the inputs are judgments and are not that precise, so the Abstract and Chapter 11 round them to whole percentages.", 1),
    ("leaves naturalism at 43.4% and theism at 22.0% in the skeptical test.",
     "leaves naturalism at about 43% and theism at about 22% in the skeptical test.", 1),
    ("Removing the mechanisms factor raises the broad estimate to 45.1% (§9.14).",
     "Removing the mechanisms factor raises the broad estimate to about 45% (§9.14).", 1),
    # 4. "Dissertation" no longer names the book itself (it was never submitted
    #    for a degree). The §10.9 heading keeps the word because it quotes an objection.
    ("How to read this dissertation", "How to read this book", 2),
    ("This dissertation was prepared by Jack Broda", "This monograph was prepared by Jack Broda", 1),
    ("This dissertation compares philosophical naturalism", "This monograph compares philosophical naturalism", 1),
    ("This dissertation asks a comparative question instead.", "This study asks a comparative question instead.", 1),
    ("The core of this dissertation began as an exercise", "The core of this book began as an exercise", 1),
    ("The first version of this dissertation kept that verdict", "The first version of this study kept that verdict", 1),
    ("A reader who finishes this dissertation unconvinced", "A reader who finishes this book unconvinced", 1),
    ("This dissertation tries to fill part of that gap.", "This study tries to fill part of that gap.", 1),
    ("The source analysis on which this dissertation is built", "The source analysis on which this monograph is built", 1),
    ("the method of this dissertation tries to keep", "the method of this study tries to keep", 1),
    ("a mean probability for this dissertation’s hypotheses", "a mean probability for the hypotheses compared here", 1),
    ("This dissertation asked which account of ultimate reality", "This study asked which account of ultimate reality", 1),
    ("Their contents are reported in this dissertation from", "Their contents are reported here from", 1),
    ("B.7 Sources added for this dissertation", "B.7 Sources added for this monograph", 1),
    # 3. Scripts cited by earlier editions that are not in the repository.
    ("Replication. The odds function in model.py prints the unrounded numerical checks for the main examples.",
     "Replication. The earlier script that printed unrounded checks for these examples (model.py) was never published. Run python rev9_reproduce.py to recompute every printed figure in §§4.14 and 4.15 from the arithmetic shown in the text (§9.24.5).", 1),
    ("Full arithmetic appears in model.py and inputs.csv.",
     "Running python simulation_model.py rebuilds these inputs and the baseline posteriors.", 1),
    ("Replication. Run python model.py with Python 3.9 or later. The script writes inputs.csv, scenarios.csv and checks.csv. Results agree to displayed precision. See Appendix B.9.",
     "Replication. Run python simulation_model.py with Python 3.9 or later. It rebuilds this baseline from the Table 50 inputs and prints U = 0.9213822, naturalism 43.90%, perfect theism 18.62%, the purposive family 35.59%, Nicene Christianity 1.23% and any deity 42.39%, which agree with this section to displayed precision. The earlier script that wrote the scenario and check tables (model.py, with inputs.csv, scenarios.csv and checks.csv) was never published. Run python rev9_reproduce.py to rebuild the sensitivity rows of §9.8 and the tables of this section from the same inputs (§9.24.5). See Appendix H.9.", 1),
    ("Run python joint.py after the commands in §§H.7–H.8. The file joint-leaves.csv gives every named branch. The 243 rows of joint-grid.csv cross three values each",
     "The script for these joint tests (joint.py, which wrote joint-leaves.csv and the 243-row joint-grid.csv) was never published. Run python rev9_reproduce.py to rebuild Table 65 and the thresholds of §9.20.1 from the stated inputs (§9.24.5). The grid crossed three values each", 1),
    ("Calculated outcomes can be checked independently in the three CSV files.",
     "Calculated outcomes were checked in the three CSV files written by the sixth-edition script, which was never published. Running python rev9_reproduce.py recomputes them from the published inputs (§9.24.5).", 1),
    ("The script reconstructs the previous baseline and its disputed biblical sensitivity row, verifies that the exclusive alternatives sum to one, and tests that the five nested Christian probabilities decrease with added commitments. It checks the perfect-theism and purposive totals separately. The rows in checks.csv distinguish a log probability from a probability.",
     "The sixth-edition script (model.py) reconstructed the previous baseline and its disputed biblical sensitivity row, verified that the exclusive alternatives sum to one, and tested that the five nested Christian probabilities decrease with added commitments. It checked the perfect-theism and purposive totals separately. That script and its checks.csv were never published. simulation_model.py now reproduces the baseline totals (Appendix H.9), and rev9_reproduce.py recomputes the five nested Christian probabilities of Table 51 (§9.24.5).", 1),
    ("Keep both Python files together. Run python model.py and then python deity.py. The second script uses the first as a module. No download or external package is needed. See deity-stages.csv for the successive evidence updates, deity-cases.csv for earlier sensitivity cases, deity-grid.csv for joint tests, crossings.csv for equality thresholds, residual.csv for unknown alternatives and existence.csv for the numerical experiments.",
     "The seventh-edition scripts (model.py and deity.py) and the files they wrote (deity-stages.csv, deity-cases.csv, deity-grid.csv, crossings.csv, residual.csv and existence.csv) were never published. Their reference value for the deity question, 42.39% for any deity, is reproduced by simulation_model.py (§H.9). Running python rev9_reproduce.py rebuilds the printed results of the grids and the crossing thresholds, and each matches the text (§9.24.5).", 1),
    ("Run python biology.py after the two commands in §H.7. The file biology-cases.csv reproduces the comparisons in §9.14.2. The 729 rows of biology-grid.csv vary three likelihoods independently. The fraction of rows above any threshold has no interpretation as a probability.",
     "The eighth-edition script biology.py and its outputs (biology-cases.csv for the comparisons in §9.14.2, and the 729-row biology-grid.csv, which varied three likelihoods independently) were never published. Running python rev9_reproduce.py rebuilds its printed results, including the central biological split (44.27% for any deity) and the grid fractions of §9.14.4 (§9.24.5). The fraction of grid rows above any threshold has no interpretation as a probability.", 1),
    ("The file biology-tests.csv covers copying fidelity and the number of sites. The file biosurvey.csv gives 21 possible counts at each of three error rates. The script checks normalization and both restricted thresholds.",
     "Its tests (biology-tests.csv and biosurvey.csv, also never published) covered copying fidelity and the number of sites, and gave 21 possible counts at each of three error rates. The script checked normalization and both restricted thresholds.", 1),
]


def apply_rev11_text_fixes(body):
    paras = list(body.iter(w("p")))
    for old, new, expected in REV11_TEXT_FIXES:
        changed = sum(1 for p in paras if replace_across_runs(p, old, new))
        if changed != expected:
            raise ValueError(f"Revision XI fix matched {changed} paragraphs, expected {expected}: {old[:70]}")


# ---------------------------------------------------------------------------
# Automatic Contents
# ---------------------------------------------------------------------------
# The Contents page used to carry hand-typed page numbers, which went stale
# whenever the text moved. It is now a real table of contents field:
#   * every chapter, appendix and front-matter heading gets a hidden TC entry
#     holding the exact wording shown in the Contents ("1 Introduction",
#     "Appendix A. Verdicts on individual propositions", ...);
#   * the Contents list is wrapped in a TOC field that collects those entries
#     (TOC \f \l "1-1"), so LibreOffice and Word compute the page numbers.
# TC entries are used instead of the heading styles directly because the
# chapter headings hold only the bare title (the "CHAPTER 01" label is a
# separate line) and Appendix I is a level-2 heading. The cached page numbers
# are left blank so a PDF exported without refreshing the field shows the gap
# instead of silently wrong numbers. export_pdf.py refreshes and checks it.

CONTENTS_FIELD_INSTR = ' TOC \\f \\l "1-1" \\h \\z '
CONTENTS_TC_STYLE = "TOCPageNumber"


def _field_runs(instr, dirty=False):
    """Return (begin, instr, separate_or_None) runs for a complex field."""
    r1 = ET.Element(w("r"))
    fc = ET.SubElement(r1, w("fldChar"))
    fc.set(w("fldCharType"), "begin")
    if dirty:
        fc.set(w("dirty"), "true")
    r2 = ET.Element(w("r"))
    it = ET.SubElement(r2, w("instrText"))
    it.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    it.text = instr
    return r1, r2


def _fld_char_run(kind):
    r = ET.Element(w("r"))
    ET.SubElement(r, w("fldChar")).set(w("fldCharType"), kind)
    return r


def contents_entry_heading(entry):
    """Map a Contents line to (heading style, heading text) in the body."""
    if entry.startswith("Appendix I."):
        return "Heading2", entry
    m_ch = re.match(r"(\d+) (.*)", entry)
    if m_ch:
        return "Heading1", m_ch.group(2)
    m_app = re.match(r"Appendix [A-H]\. (.*)", entry)
    if m_app:
        return "Heading1", m_app.group(1)
    return "Heading1", entry


def para_style(p):
    ps = p.find(f"{w('pPr')}/{w('pStyle')}")
    return ps.get(w("val")) if ps is not None else ""


def make_contents_automatic(body):
    idx_c = next(i for i, el in enumerate(body) if elem_text(el).strip() == "Contents")
    idx_rp = next(i for i in range(idx_c + 1, len(body)) if elem_text(body[i]).strip() == "READING PATHS")
    entry_paras = body[idx_c + 1:idx_rp]
    if len(entry_paras) != 24:
        raise ValueError(f"Expected 24 Contents lines, found {len(entry_paras)}")

    for p in entry_paras:
        ts = p.findall(f".//{w('t')}")
        entry = ts[0].text
        style, head = contents_entry_heading(entry)
        hits = [el for el in body[idx_rp + 1:]
                if el.tag == w("p") and para_style(el) == style and elem_text(el).strip() == head]
        if len(hits) != 1:
            raise ValueError(f"Contents line {entry!r}: {len(hits)} matching {style} headings")
        esc = entry.replace('"', "'")
        begin, instr = _field_runs(f' TC "{esc}" \\l 1 ')
        hits[0].extend([begin, instr, _fld_char_run("end")])
        # Blank cached page number; the paragraph keeps its tab and look.
        ts[-1].text = ""
        # Cached result uses the Contents style so Word/LibreOffice keep the look.
        ppr = p.find(w("pPr"))
        ps = ET.Element(w("pStyle"))
        ps.set(w("val"), "TOC1")
        ppr.insert(0, ps)

    first, last = entry_paras[0], entry_paras[-1]
    begin, instr = _field_runs(CONTENTS_FIELD_INSTR, dirty=True)
    pos = list(first).index(first.find(w("pPr"))) + 1
    for k, r in enumerate([begin, instr, _fld_char_run("separate")]):
        first.insert(pos + k, r)
    last.append(_fld_char_run("end"))


def add_contents_styles(styles_xml):
    s = styles_xml.decode("utf-8")
    if 'w:styleId="TOC1"' in s or 'w:styleId="TOC2"' in s:
        raise ValueError("styles.xml already has Contents styles")
    # LibreOffice files TC entries marked \l 1 under its second Contents
    # level, Word under the first, so both levels get the same look.
    def toc_para_style(level):
        return (
            f'<w:style w:type="paragraph" w:styleId="TOC{level}"><w:name w:val="toc {level}"/>'
            '<w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:uiPriority w:val="39"/>'
            '<w:unhideWhenUsed/><w:pPr><w:widowControl/>'
            '<w:tabs><w:tab w:val="right" w:leader="none" w:pos="9302"/></w:tabs>'
            '<w:spacing w:before="40" w:after="60" w:line="250" w:lineRule="auto"/>'
            '<w:ind w:left="0" w:right="0" w:firstLine="0"/></w:pPr>'
            '<w:rPr><w:rFonts w:ascii="Constantia" w:hAnsi="Constantia"/>'
            '<w:color w:val="142F48"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr></w:style>'
        )
    toc1 = (
        toc_para_style(1) + toc_para_style(2) +
        f'<w:style w:type="character" w:customStyle="1" w:styleId="{CONTENTS_TC_STYLE}">'
        '<w:name w:val="TOC Page Number"/><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>'
        '<w:b/><w:color w:val="9B572E"/><w:sz w:val="20"/><w:szCs w:val="20"/></w:rPr></w:style>'
    )
    if "</w:styles>" not in s:
        raise ValueError("styles.xml has no closing tag")
    return s.replace("</w:styles>", toc1 + "</w:styles>").encode("utf-8")


def add_update_fields_setting(settings_xml):
    """Ask Word to refresh fields (the Contents) when the file is opened."""
    s = settings_xml.decode("utf-8")
    if "<w:updateFields" in s:
        return settings_xml
    for anchor in ("<w:hdrShapeDefaults", "<w:footnotePr", "<w:endnotePr", "<w:compat"):
        if anchor in s:
            return s.replace(anchor, '<w:updateFields w:val="true"/>' + anchor, 1).encode("utf-8")
    raise ValueError("No place for updateFields in settings.xml")


# ---------------------------------------------------------------------------
# §6.3.2: what the ʿUthmānic burning means for the evidence of early variation
# ---------------------------------------------------------------------------
UTHMAN_BURNING_PARA = (
    "The Bukhārī report is more specific than “suppressed.” It states that ʿUthmān returned the sheets he had copied to Ḥafṣa, "
    "sent a copy to each province and ordered every other written copy of the Qur’an, whole or fragmentary, to be burned "
    "(Bukhārī 4987). "
    "It gives the motive as ending disputes over how the text was recited. Other reports name the personal codices of "
    "companions such as ʿAbdallāh ibn Masʿūd and Ubayy ibn Kaʿb, whose variant readings later scholars recorded (Jeffery 1937). "
    "One has Ibn Masʿūd telling the people of Iraq to keep their copies and conceal them (Tirmidhī 3104). Several say that "
    "Ḥafṣa’s sheets were themselves destroyed after her death, on Marwān ibn al-Ḥakam’s order in some versions and ʿUthmān’s "
    "in others (Anthony and Bronson 2016). These are transmitted reports like the first. If they are broadly right, they bear "
    "on the argument above. Destroying rival copies removed much of the record of early variation, so the uniformity of later "
    "manuscripts is partly a product of the standardization and cannot by itself show that the text was uniform before it. "
    "The Ṣanʿāʾ lower text (§6.3.1) and the reported readings of Ibn Masʿūd are the main surviving glimpses of what came before. "
    "The shared spellings still point to a single written archetype. What they cannot show is how far that archetype differed "
    "from the copies it replaced."
)

UTHMAN_BURNING_BIB = [
    ("Anthony, Sean W. 2020.",
     "Anthony, Sean W., and Catherine L. Bronson. 2016. “Did Ḥafṣah Edit the Qurʾān? A Response with Notes on the Codices "
     "of the Prophet’s Wives.” Journal of the International Qur’anic Studies Association 1: 93–125."),
    ("Jaynes, E. T. 2003.",
     "Jeffery, Arthur, ed. 1937. Materials for the History of the Text of the Qurʾān: The Old Codices; The Kitāb al-Maṣāḥif "
     "of Ibn Abī Dāwūd, Together with a Collection of the Variant Readings from the Codices of Ibn Maʿsūd, Ubai, ʿAlī, "
     "Ibn ʿAbbās, Anas, Abū Mūsā and Other Early Qurʾānic Authorities. Leiden: Brill."),
]


def add_uthman_burning(body):
    anchor = "Marijn van Putten studied how the word niʿmat"
    hits = [i for i, el in enumerate(body) if elem_text(el).startswith(anchor)]
    if len(hits) != 1:
        raise ValueError(f"§6.3.2 anchor found {len(hits)} times")
    body.insert(hits[0] + 1, make_para(UTHMAN_BURNING_PARA))
    for after, entry in UTHMAN_BURNING_BIB:
        prev = [i for i, el in enumerate(body) if elem_text(el).startswith(after)]
        if len(prev) != 1:
            raise ValueError(f"Bibliography anchor {after!r} found {len(prev)} times")
        body.insert(prev[0] + 1, make_bib_para(entry))


# --- §8.12.5: historical, literary and audience context (revised) -------------
# Every contextual claim below carries a citation that was checked against a
# publisher, catalogue or primary-text record (see the working notes). Context is
# applied to admired and troubling passages alike, in all nine traditions.

CONTEXT_PARAS = [
    (None,
     "The survey in §8.12.2 quotes short passages, and a short quotation can mislead when it ignores when a text was written, "
     "where, by whom and for whom. This section asks those four questions of the passages §8.12.2 judges, in every tradition, "
     "and of the admired passages as well as the troubling ones. Context can do three different things. It can change what a "
     "passage means or commands. It can explain why something was said without changing what it permits. Or it can make a "
     "passage harder, by showing that a humane rule or an admired saying was narrower than it looks. Where scholars disagree "
     "about the context itself, the disagreement is reported and the reading is marked as disputed."),
    ("Christianity. ",
     "Luke 14:26 tells disciples to “hate” father and mother. Biblical Hebrew uses “love” and “hate” for preferring one person "
     "to another (Genesis 29:30–31; Malachi 1:2–3), and Matthew’s parallel reads “whoever loves father or mother more than me” "
     "(Matthew 10:37). Here context changes the meaning: the verse ranks loyalties and does not command hostility. Ephesians "
     "6:5–9 belongs to a type of ancient household instruction addressed in turn to wives, children and slaves. It reminds "
     "masters that they too have a Master in heaven (Ephesians 6:9), and Paul asks Philemon to receive the runaway Onesimus as "
     "a beloved brother (Philemon 16). Context explains the instruction, but the passage still tells slaves to obey, and no "
     "New Testament text tells masters to free them. First Timothy 2:12 is often set beside the women Paul commends in Romans "
     "16, such as Phoebe and Junia. Most critical scholars, however, date 1 Timothy after Paul’s death (Ehrman 2013; Appendix "
     "F), so its rule cannot simply be weighed against Paul’s own letters as his word. Its purpose is also disputed. Richard "
     "and Catherine Kroeger read the verse as a response to a local heresy shaped by the cult of Artemis at Ephesus (Kroeger "
     "and Kroeger 1992). The contributors to Köstenberger and Schreiner (2016), including S. M. Baugh in his study of "
     "first-century Ephesus, reject that reconstruction and read the verse as a general rule for the churches. Matthew "
     "25:46 closes an apocalyptic judgment scene, and readings of its “eternal punishment” differ (§8.8). The same filter "
     "narrows an admired text. “Neither slave nor free … male nor female” (Galatians 3:28) concerns standing before God "
     "through faith (Galatians 3:26–29), and Paul did not draw from it a rule against slavery (Philemon)."),
    ("Judaism. ",
     "The commands to destroy the Canaanites and the Amalekites (Deuteronomy 20:16–17; 1 Samuel 15:3) use language that "
     "ancient victory reports often exaggerated. The Moabite king Mesha boasted that Israel had been destroyed forever (Mesha "
     "Stele, line 7), and the Bible itself reports total destruction in Joshua 10:40 while Judges 1:21–33 shows the same "
     "peoples still living in the land. Paul Copan reads the commands as partly hyperbolic war rhetoric (Copan 2011). John "
     "Collins replies that such texts still present killing as obedience to God and have been used to legitimate violence "
     "(Collins 2003). On either reading the text commands the destruction it describes, so context explains the genre without "
     "changing what is commanded. Deuteronomy 23:15–16 forbids returning an escaped slave to his master, where the Laws of "
     "Hammurabi made sheltering a runaway slave a capital crime (Laws of Hammurabi §§15–16). The scope of the law is "
     "disputed. The Talmud and Maimonides apply it to a slave who flees into the land of Israel from abroad (Babylonian "
     "Talmud, Gittin 45a; Maimonides, Mishneh Torah, Slaves 8:10–11), while Jeffrey Tigay reads it as making the whole land "
     "a sanctuary (Tigay 1996). Context also makes a humane law harder. The rules that forbid treating a poor Israelite as a "
     "slave (Leviticus 25:39–43) are followed at once by permission to buy foreign slaves as permanent property (Leviticus "
     "25:44–46). The admired command to love one’s neighbor (Leviticus 19:18) speaks in the same verse of “the children of "
     "your people”, that is, fellow Israelites. Leviticus 19:34 extends the same love to the resident foreigner, which is why "
     "§8.12.2 cites both. Finally, Mishnah Makkot 1:10 records a debate. One view calls a court that executes once in seven "
     "years destructive and another says once in seventy. Rabbis Tarfon and Akiva say that no one would ever have been "
     "executed by a court on which they sat, and Rabban Simeon ben Gamaliel objects that they would multiply murderers in "
     "Israel. The passage shows a strong tendency to restrict the death penalty, not a settled abolition."),
    ("Islam. ",
     "Q 9:29 orders war against those given earlier scriptures who do not believe “until they pay the jizya”. Commentators "
     "usually link it to the expedition to Tabūk in 630. The dominant classical reading, represented by al-Shāfiʿī, made it "
     "a standing basis for fighting the People of the Book on grounds of religion. Restricting it to those at war with the "
     "early community is mainly a modern reading, although Asma Afsaruddin finds narrower readings among some early "
     "commentators (Afsaruddin 2013). The Qur’an names no worldly penalty for apostasy, and Q 2:256 says there is no "
     "compulsion in religion. The classical Sunni schools nevertheless prescribed death for an adult male apostate who would "
     "not repent, citing hadith such as Bukhārī 6922 (“whoever changes his religion, kill him”). The reading that ties the "
     "penalty to wartime treason or political rebellion is largely modern (Saeed and Saeed 2004). Precolonial exegetes and "
     "jurists did not read Q 4:34 as forbidding a husband to strike his wife. They limited how and how hard he might strike "
     "(Chaudhry 2013). The report that Muhammad never struck a woman or a servant (Muslim 2328) supported those limits "
     "without removing the permission. Strict rules of evidence and the defense of doubt narrowed convictions for the fixed "
     "penalty of Q 5:38 (Peters 2005), but classical law kept amputation as that penalty, and judges could still punish under "
     "discretionary law. In these four cases context explains the occasion and the limits without changing what classical "
     "law permitted. Context also narrows an admired verse. The teaching that killing one person is like killing all humanity "
     "(Q 5:32) is addressed to the Children of Israel, and the next verse prescribes death, crucifixion or amputation for "
     "those who wage war against God and his messenger (Q 5:33)."),
    ("Hindu traditions. ",
     "The Bhagavad Gītā is a dialogue on a battlefield in which Krishna urges the warrior Arjuna to fight (2.31–38). Its "
     "teaching on one’s own duty (18.47) is spoken to a member of the warrior class. Context does not confine that teaching "
     "to Arjuna, however. Krishna says that he created the fourfold class order “according to the division of qualities and "
     "actions” (4.13), and the Gītā assigns each class its duties (18.41–44). Whether “qualities and actions” means birth or "
     "character is disputed, but the text endorses the class order itself. The admired verse on the wise who see the same in "
     "a learned priest, a cow, an elephant, a dog and an outcaste (5.18) describes the sage’s vision of one self in all "
     "beings. Its word for the outcaste, “dog-cooker” (śvapāka), presupposes the hierarchy, so the verse is not a rule of "
     "social equality. The law book of Manu is a remembered text (smṛti), probably composed in the second or third century "
     "CE (Olivelle 2005). Its date and lesser authority explain how later Hindus could set aside 5.148 and 8.270. They do not "
     "change what those verses command."),
    ("Buddhism and Jainism. ",
     "The rule that a nun of a hundred years must bow to a monk ordained that day is one of eight rules the Vinaya says the "
     "Buddha laid down when he admitted women (Cullavagga 10.1). Theravāda tradition accepts that account. Comparison of the "
     "surviving Vinaya versions suggests that at least some of the eight rules took their present wording later (Tsedroen and "
     "Anālayo 2013). If so, context changes who is responsible for the rule but not what the canonical rule requires. The "
     "teaching that killing leads to a short life in a later birth (Majjhima Nikāya 135) is qualified elsewhere in the canon. "
     "In the Sīvaka Sutta the Buddha denies that everything a person feels comes from past action and names bile, phlegm, "
     "wind, the seasons, careless conduct and assault among other causes (Saṃyutta Nikāya 36.21). That changes the meaning "
     "for the sick: illness need not be deserved. The admired simile of the saw (Majjhima Nikāya 21) is addressed to monks, "
     "which is why §8.12.2 treats its application to lay defense as disputed. In Jainism, the Digambara view that women "
     "cannot reach liberation in a female body is tied to the rule that a monk renounce all clothing, which nuns may not do. "
     "The Śvetāmbara tradition rejects that view and holds that the nineteenth ford-maker, Mallī, was a woman (Jaini 1991). "
     "Context shows a sectarian dispute rather than a teaching of all Jainism."),
    ("Sikhism, Confucianism and Daoism. ",
     "Guru Gobind Singh’s Zafarnama is a Persian verse letter to the emperor Aurangzeb, written after the fall of Anandpur in "
     "1704 and a broken promise of safe conduct (Fenech 2013). Its verse that the sword is just once all other means have "
     "failed (22) defends a community under attack, and context confirms the last-resort condition that §8.12.2 already "
     "credits. Analects 17.25 says that women (nüzi) and petty people (xiaoren) are hard to look after. Zhu Xi took the petty "
     "people to be household servants and read the saying as advice on how a gentleman should treat his servants and "
     "concubines (Zhu Xi, Collected Commentaries on the Analects, 17.25). Many modern readers take it to mean women in "
     "general, and the scope is disputed. On either reading it is a complaint about managing dependents, not a rule that "
     "removes their protection. Analects 13.18, where Confucius says that father and son conceal each other’s wrongdoing, "
     "answers the Duke of She’s boast that in his country a son testified against his father who had stolen a sheep. It "
     "ranks family loyalty above public testimony, and context leaves that conflict in place. Daodejing 65 says that those "
     "who practiced the Way of old did not use it to make the people clever but to keep them simple, and that ruling a state "
     "by cleverness harms it. Readers divide over whether this counsels keeping the people ignorant or rejecting rule by "
     "cunning, the ruler’s included. The chapter’s own condemnation of the ruler’s cleverness supports the second reading in "
     "part, but it does not remove the advice not to enlighten the people. The admired counsels to answer injury with virtue "
     "(63) and to treat the good and the not good alike (49) are likewise addressed to the sage who rules."),
]

CONTEXT_TABLE_ROWS = [
    ["Christianity", "Luke 14:26", "Semitic idiom of preference (Matt 10:37)", "Changes meaning"],
    ["Christianity", "Eph 6:5–9; Philem 16", "Household instruction; masters warned, slavery kept", "Explains only"],
    ["Christianity", "1 Tim 2:12", "Widely dated after Paul; Ephesus heresy reading disputed", "Disputed"],
    ["Christianity", "Gal 3:28 (admired)", "Standing before God, not a rule against slavery", "Narrows"],
    ["Judaism", "Deut 20:16–17; 1 Sam 15:3", "War rhetoric (Copan) or legitimated violence (Collins)", "Explains only"],
    ["Judaism", "Deut 23:15–16", "Reverses Hammurabi §§15–16; scope disputed", "Disputed"],
    ["Judaism", "Lev 25:39–46", "Protection for Israelite servants only", "Makes harder"],
    ["Judaism", "Lev 19:18 (admired)", "Fellow Israelite; 19:34 adds the foreigner", "Narrows"],
    ["Judaism", "m. Makkot 1:10", "Recorded debate with a dissent", "Explains only"],
    ["Islam", "Q 9:29", "Tabūk occasion; classical reading general", "Explains only"],
    ["Islam", "Apostasy hadith", "Classical death penalty; treason reading modern", "Explains only"],
    ["Islam", "Q 4:34; Q 5:38", "Classical limits, permission and penalty kept", "Explains only"],
    ["Islam", "Q 5:32 (admired)", "Addressed to Israel; followed by Q 5:33", "Narrows"],
    ["Hindu", "Gītā 18.47; 4.13", "Warrior’s dialogue, but class order endorsed", "Explains only"],
    ["Hindu", "Gītā 5.18 (admired)", "Sage’s vision; presupposes the hierarchy", "Narrows"],
    ["Hindu", "Manusmṛti 5.148; 8.270", "Remembered text, 2nd or 3rd century CE", "Explains only"],
    ["Buddhism", "Cullavagga 10.1", "Parts likely later; rule still canonical", "Explains only"],
    ["Buddhism", "MN 135", "Qualified by SN 36.21", "Changes meaning"],
    ["Jainism", "Digambara limit on women", "Sectarian; Śvetāmbara dissent", "Explains only"],
    ["Sikhism", "Zafarnama 22", "Letter after Anandpur; last resort", "Explains only"],
    ["Confucianism", "Analects 17.25", "Household dependents (Zhu Xi) or women generally", "Disputed; score revised"],
    ["Confucianism", "Analects 13.18", "Reply to the Duke of She; family over testimony", "Explains only"],
    ["Daoism", "Daodejing 65", "Against rule by cunning, or keeping people simple", "Disputed"],
]

CONTEXT_SCORE_PARA = (
    "Most contextual readings explain a passage without changing what it permits, so most scores in Tables 40 and 41 "
    "stand. Two readings change meaning, Luke 14:26 and Majjhima Nikāya 135. Neither changes a score, because §8.12.2 "
    "already read Luke 14:26 as a comparison and the Buddhist score for protecting vulnerable people already stood at 2 "
    "because of the nuns’ rules. The narrowed admired passages leave their scores in place as well. Christianity, Judaism "
    "and Islam already received 2 for breadth, and the Hindu 3 rests also on Mahābhārata 13.113.8 and on nonviolence toward "
    "animals. One score changes. The Confucian score for protecting vulnerable people rested on Analects 17.25. Read in "
    "context, that saying is a disputed complaint about household dependents, not a norm that removes protection, so under "
    "§8.12.1 it enters as mixed evidence. The score moves from 1 to 2, and the Confucian total from 17 to 18. In Table 41 the "
    "Confucian row moves from 17, 24, 22 and 17 to 18, 25, 23 and 18. Confucianism moves above Daoism and remains below the "
    "other seven traditions."
)

CONTEXT_QUESTION_PARA = (
    "Every passage examined here fits its time and place. The laws answer Iron Age legal problems, the letters answer "
    "first-century churches, the Gītā answers a warrior’s doubt and the Zafarnama answers an emperor. Human authorship "
    "predicts that fit directly, because people write for the problems and audiences in front of them, improving on some "
    "local norms and sharing others. Divine accommodation is the rival explanation. Jewish and Christian thinkers long held "
    "that God speaks in terms an audience can receive (Benin 1993). Jesus says that Moses allowed divorce “because of the "
    "hardness of your hearts” (Matthew 19:8), and Maimonides explains sacrifice as a concession to the habits of its time "
    "(Guide of the Perplexed 3.32). The Qur’an’s staged treatment of wine (Q 2:219; 4:43; 5:90) is often read the same "
    "way. Accommodation explains the reforms well, such as asylum for escaped slaves, limits on executions and the "
    "encouragement to free slaves. It explains less well the cases where context makes a text harder, such as permanent "
    "foreign slavery in Leviticus 25:44–46, and it must add an account of why each accommodation stopped where it did. Human "
    "authorship explains both the reforms and the limits without that addition, but it must treat the moral advances as "
    "ordinary human achievement, which the parallels in §8.12.4 make plausible. The same fit to time and place appears in "
    "Buddhist, Jain, Confucian and Daoist texts that claim no divine author. The pattern therefore fits human authorship "
    "somewhat better without discriminating sharply, and a reader who gives accommodation more weight is not being "
    "unreasonable. As in §8.12.4, it enters no multiplier in Chapter 9, and no number in that chapter changes."
)


def build_context_section():
    elems = [make_heading3("8.12.5 Historical, literary and audience context across the traditions")]
    for lead, text in CONTEXT_PARAS:
        elems.append(make_para(text, lead_bold=lead))
    elems.append(make_caption_title(
        "TABLE  41b     /     What context does to the passages of §8.12.2, in all nine traditions"))
    elems.append(make_table(
        ["Tradition", "Passage", "What context shows", "Effect"],
        CONTEXT_TABLE_ROWS,
        [1300, 1950, 4153, 1900],
    ))
    elems.append(make_how_to_read(
        "Changes meaning: the passage says something different from its surface reading. Explains only: context accounts "
        "for why it was said but leaves what it permits. Narrows and Makes harder: context limits an admired passage or "
        "shows that a humane rule was restricted. Disputed: scholars disagree about the context itself."))
    elems.append(make_para(CONTEXT_SCORE_PARA, lead_bold="Effect on the scores. "))
    elems.append(make_para(CONTEXT_QUESTION_PARA, lead_bold="Context and the question of this book. "))
    elems.append(make_callout(
        "Contextual symmetry.",
        "The same four questions were put to every tradition and to admired as well as troubling passages. Context "
        "changed the meaning of two passages, left most as they stood, and narrowed or hardened five. It favors no "
        "tradition. The scores of §8.12.3 therefore remain illustrative, and §8.12 enters no separate multiplier into "
        "Chapter 9."))
    return elems


# Changes that carry the contextual readings into §8.12.2 and Tables 40 and 41.
MORAL_TEXT_EDITS = [
    ("Paul declares that in Christ there is neither slave nor free, male nor female (Galatians 3:28).",
     "Paul declares that in Christ there is neither slave nor free, male nor female (Galatians 3:28), a statement about "
     "standing before God that he did not apply as a rule against slavery (§8.12.5)."),
    ("forbids women to teach men (1 Timothy 2:12)",
     "forbids women to teach men in a letter most critical scholars date after Paul (1 Timothy 2:12)"),
    ("The Hebrew Bible teaches love of the neighbor (Leviticus 19:18)",
     "The Hebrew Bible teaches love of the neighbor, in context a fellow Israelite (Leviticus 19:18),"),
    ("the slave laws (Leviticus 25:44-46)",
     "the slave laws of Leviticus 25:39-46, which protect Israelite servants but allow foreign slaves to be held as "
     "permanent property,"),
    ("the Mishnah records the view that a court which executes once in seven years is called murderous (Mishnah Makkot 1:10).",
     "the Mishnah records the view that a court which executes once in seven years is called murderous, together with the "
     "objection that such restraint would multiply murderers (Mishnah Makkot 1:10)."),
    ("It repeats the rabbinic teaching on the worth of a single life (Q 5:32).",
     "It repeats the rabbinic teaching on the worth of a single life, in a verse addressed to the Children of Israel "
     "(Q 5:32)."),
    ("The apostasy reports are hadith, distinct from the Qur’an.",
     "The apostasy reports are hadith, distinct from the Qur’an, but classical law made death the penalty for an "
     "unrepentant male apostate (§8.12.5)."),
    ("teaches that it is better to do one’s own duty badly than another’s well (Bhagavad Gītā 18.47).",
     "teaches that it is better to do one’s own duty badly than another’s well (Bhagavad Gītā 18.47). Krishna also says "
     "that he created the four classes (Bhagavad Gītā 4.13)."),
    ("can present the misfortunes of the sick and disabled as deserved.",
     "can present the misfortunes of the sick and disabled as deserved, although elsewhere the Buddha denies that "
     "everything a person feels comes from past action (Saṃyutta Nikāya 36.21)."),
    ("and he called women and petty people hard to deal with (Analects 17.25).",
     "and he called women and petty people hard to deal with (Analects 17.25), a saying Zhu Xi read as concerning "
     "household servants and concubines (§8.12.5)."),
    ("It advises rulers not to enlighten the people (Daodejing 65).",
     "It advises rulers not to enlighten the people, in a chapter that also condemns ruling by cleverness (Daodejing 65)."),
    ("Confucianism and Daoism receive 17.",
     "Confucianism receives 18 and Daoism 17. The Confucian total rose from 17 after the contextual reading of §8.12.5."),
]

PRIMARY_SOURCE_EDITS = [
    ("Mishnah Makkot 1:10; Babylonian Talmud Bava Metzia 59b,",
     "Mishnah Makkot 1:10; Babylonian Talmud Bava Metzia 59b, Gittin 45a,"),
    ("Maimonides, Mishneh Torah, Kings and Wars 8:11;",
     "Maimonides, Mishneh Torah, Kings and Wars 8:11 and Slaves 8:10–11;"),
    ("Majjhima Nikāya 21 and 135, Pali Text Society numbering.",
     "Majjhima Nikāya 21 and 135 and Saṃyutta Nikāya 36.21, Pali Text Society numbering."),
    ("Confucius, Analects, in the translations of D. C. Lau and James Legge;",
     "Confucius, Analects, in the translations of D. C. Lau and James Legge, with Zhu Xi’s Collected Commentaries "
     "(Lunyu jizhu);"),
    ("Hume, David. An Enquiry Concerning Human Understanding (1748), section X.",
     "Hume, David. An Enquiry Concerning Human Understanding (1748), section X. Laws of Hammurabi, translated by L. W. "
     "King, Avalon Project, Yale Law School. Mesha Stele (Moabite Stone), by line."),
]

CONTEXT_BIB = [
    ('Aguirre, Anthony',
     'Afsaruddin, Asma. 2013. Striving in the Path of God: Jihād and Martyrdom in Islamic Thought. New York: Oxford University Press.'),
    ('Benson, Herbert',
     'Benin, Stephen D. 1993. The Footprints of God: Divine Accommodation in Jewish and Christian Thought. Albany: State University of New York Press.'),
    ('Fitelson, Branden',
     'Fenech, Louis E. 2013. The Sikh Ẓafar-nāmah of Guru Gobind Singh: A Discursive Blade in the Heart of the Mughal Empire. New York: Oxford University Press.'),
    ('Krinis, Ehud',
     'Köstenberger, Andreas J., and Thomas R. Schreiner, eds. 2016. Women in the Church: An Interpretation and Application of 1 Timothy 2:9–15. 3rd ed. Wheaton, IL: Crossway.'),
    ('Kronen, John',
     'Kroeger, Richard Clark, and Catherine Clark Kroeger. 1992. I Suffer Not a Woman: Rethinking 1 Timothy 2:11–15 in Light of Ancient Evidence. Grand Rapids, MI: Baker Book House.'),
    ('Oppy, Graham. 1995',
     'Olivelle, Patrick. 2005. Manu’s Code of Law: A Critical Edition and Translation of the Mānava-Dharmaśāstra. New York: Oxford University Press.'),
    ('Pew Research Center. 2025a',
     'Peters, Rudolph. 2005. Crime and Punishment in Islamic Law: Theory and Practice from the Sixteenth to the Twenty-first Century. Cambridge: Cambridge University Press.'),
    ('Salimpoor, Valorie N.',
     'Saeed, Abdullah, and Hassan Saeed. 2004. Freedom of Religion, Apostasy and Islam. Aldershot, UK: Ashgate.'),
    ('Tillemans, Tom',
     'Tigay, Jeffrey H. 1996. Deuteronomy: The Traditional Hebrew Text with the New JPS Translation. JPS Torah Commentary. Philadelphia: Jewish Publication Society.'),
    ('Tsirelson',
     'Tsedroen, Jampa, and Bhikkhu Anālayo. 2013. “The Gurudharma on Bhikṣuṇī Ordination in the Mūlasarvāstivāda Tradition.” Journal of Buddhist Ethics 20: 743–774.'),
]


def _set_cell_text(tc, value):
    ts = tc.findall(f".//{w('t')}")
    ts[0].text = value
    for t in ts[1:]:
        t.text = ""


def _table_after_caption(body, caption):
    hits = [i for i, el in enumerate(body) if el.tag == w("p") and elem_text(el).startswith(caption)]
    if len(hits) != 1:
        raise ValueError(f"Caption {caption!r} found {len(hits)} times")
    for j in range(hits[0] + 1, hits[0] + 4):
        if body[j].tag == w("tbl"):
            return body[j]
    raise ValueError(f"No table after {caption!r}")


def _update_row(tbl, first_cell, expected, new):
    rows = [tr for tr in tbl.findall(w("tr")) if elem_text(tr.findall(w("tc"))[0]).strip() == first_cell]
    if len(rows) != 1:
        raise ValueError(f"Row {first_cell!r} found {len(rows)} times")
    cells = rows[0].findall(w("tc"))
    got = [elem_text(c).strip() for c in cells]
    if got != expected:
        raise ValueError(f"Row {first_cell!r} is {got}, expected {expected}")
    for c, old, val in zip(cells, expected, new):
        if old != val:
            _set_cell_text(c, val)


def apply_context_moral_revisions(body):
    paras = [el for el in body if el.tag == w("p")]
    for old, new in MORAL_TEXT_EDITS + PRIMARY_SOURCE_EDITS:
        changed = sum(replace_across_runs(p, old, new) for p in paras)
        if changed != 1:
            raise ValueError(f"Context edit matched {changed} times: {old[:60]!r}")

    _update_row(_table_after_caption(body, "TABLE  40 "), "Confucianism",
                ["Confucianism", "2", "2", "1", "3", "2", "2", "2", "3", "17"],
                ["Confucianism", "2", "2", "2", "3", "2", "2", "2", "3", "18"])
    _update_row(_table_after_caption(body, "TABLE  41 "), "Confucianism",
                ["Confucianism", "17", "24", "22", "17"],
                ["Confucianism", "18", "25", "23", "18"])

    for before, entry in CONTEXT_BIB:
        if any(elem_text(el).startswith(entry[:40]) for el in body):
            raise ValueError(f"Bibliography entry already present: {entry[:40]}")
        nxt = [i for i, el in enumerate(body) if elem_text(el).startswith(before)]
        if len(nxt) != 1:
            raise ValueError(f"Bibliography anchor {before!r} found {len(nxt)} times")
        body.insert(nxt[0], make_bib_para(entry))


REV12_TEXT_EDITS = [
    ("six briefs, two for and two against each of Christianity, Islam and philosophical naturalism,",
     "six briefs, one for and one against each of Christianity, Islam and philosophical naturalism,"),
    ("But because the wager is often raised in response to comparisons of this kind, three points are worth making.",
     "Section 10.16 treats it formally, including the many-gods objection and the objection that a God might reward honest belief over a calculated wager. One further point belongs here."),
    ("Second, belief cannot simply be chosen.", "Belief cannot simply be chosen."),
    ("and when the many traditions are taken seriously, it sends the reader back",
     "and when the many traditions are taken seriously (§10.16), it sends the reader back"),
    ("The former avoids part of the archaeological cost while attracting little independent confirmation.",
     "The former avoids part of the archaeological cost while attracting little independent confirmation. Chapter 7 treated Judaism, Hindu traditions and Buddhism more briefly than Christianity and Islam, so their figures deserve wider ranges. Halving or doubling the history factor for each tradition’s distinctive evidence (the Hist. column of Table 50), with every other input fixed and the Revision X split of §9.22 in place, moves Judaism between about 1% and 4% and theistic Vedānta from under 1% to about 2%."),
    ("The split and the range of possible religious groupings make a single winner among traditions a poor summary.",
     "The same test moves traditional Buddhism between about 1% and 4% and Jainism from under 1% to about 2%. The split and the range of possible religious groupings make a single winner among traditions a poor summary."),
]

REV12_DELETE_PARAS = [
    "First, the wager faces what is called the many-gods objection, and the comparison in this work illustrates it vividly.",
    "Third, the wager depends on a particular picture of what a God would reward.",
]

REV12_APPENDIX_E_ANCHOR = "That reading raises the illustrative Confucian moral total from 17 to 18 and changes no number in Chapter 9."
REV12_APPENDIX_E_NOTE = (
    " The same pass made the Preliminaries agree with Chapter 1 on the six briefs, listed the factors behind the 0.661 simulation product in §4.27,"
    " explained in Figure 5 why Q3* exceeds Q3 by 3.21 points rather than 2.92, shortened §10.4 so that Pascal’s wager is treated fully only in §10.16,"
    " removed the unreproducible Patch Debt score from §9.23 and Figure 7, added wider ranges for the more briefly treated traditions in §11.1,"
    " and noted in Appendix H that agreement among AI reviewers is not independent confirmation. No point estimate changed."
    " A later Revision XII pass added the robustness tests of §9.24 (dependence between columns, alternative divisions of the"
    " worldviews, the reasons for each prior and the change that would reverse each result, and a range for each likelihood"
    " ratio), rebuilt every printed Revision IX figure from published inputs (§9.24.5), and added §§10.5.3–10.5.5 on what"
    " numerical priors can and cannot claim. These additions report ranges around the reference figures and change none of them."
)


def apply_rev12_fixes(body):
    paras = [el for el in body if el.tag == w("p")]
    for old, new in REV12_TEXT_EDITS + [(REV12_APPENDIX_E_ANCHOR, REV12_APPENDIX_E_ANCHOR + REV12_APPENDIX_E_NOTE)]:
        changed = sum(replace_across_runs(p, old, new) for p in paras)
        if changed != 1:
            raise ValueError(f"Rev XII edit matched {changed} times: {old[:60]!r}")
    for start in REV12_DELETE_PARAS:
        hits = [el for el in body if el.tag == w("p") and elem_text(el).startswith(start)]
        if len(hits) != 1:
            raise ValueError(f"Rev XII delete matched {len(hits)} times: {start[:60]!r}")
        body.remove(hits[0])


def add_robustness_section(body):
    import sys as _sys
    _sys.path.insert(0, BASE_DIR)
    import robustness_section
    hits = [i for i, el in enumerate(body) if el.tag == w("p") and elem_text(el).strip() == "CHAPTER  10"]
    if len(hits) != 1:
        raise ValueError(f"CHAPTER  10 found {len(hits)} times")
    for offset, el in enumerate(robustness_section.build(_sys.modules[__name__])):
        body.insert(hits[0] + offset, el)
    paras = [el for el in body if el.tag == w("p")]
    for old_t, new_t in robustness_section.E_TEXT_EDITS:
        changed = sum(replace_across_runs(p, old_t, new_t) for p in paras)
        if changed != 1:
            raise ValueError(f"Robustness edit matched {changed} times: {old_t[:60]!r}")
    f_hits = [i for i, el in enumerate(body) if el.tag == w("p") and elem_text(el).strip() == robustness_section.F_ANCHOR]
    if len(f_hits) != 1:
        raise ValueError(f"{robustness_section.F_ANCHOR!r} found {len(f_hits)} times")
    for offset, el in enumerate(robustness_section.section_f(_sys.modules[__name__])):
        body.insert(f_hits[0] + offset, el)
    c_hits = [i for i, el in enumerate(body) if el.tag == w("p") and elem_text(el).startswith(robustness_section.CH11_AFTER)]
    if len(c_hits) != 1:
        raise ValueError(f"Chapter 11 anchor found {len(c_hits)} times")
    body.insert(c_hits[0] + 1, robustness_section.ch11_paragraph(_sys.modules[__name__]))
    for before, entry in robustness_section.F_BIB:
        if any(elem_text(el).startswith(entry[:40]) for el in body):
            raise ValueError(f"Bibliography entry already present: {entry[:40]}")
        nxt = [i for i, el in enumerate(body) if elem_text(el).startswith(before)]
        if len(nxt) != 1:
            raise ValueError(f"Bibliography anchor {before!r} found {len(nxt)} times")
        body.insert(nxt[0], make_bib_para(entry))


def build():
    with zipfile.ZipFile(SRC_DOCX, "r") as zin:
        files = {name: zin.read(name) for name in zin.namelist()}

    # 1. Replace cover art with perfected high-resolution wave illustration,
    #    and register 25 new images (9 original Rev X/XI + 11 chapter plates + 5 chapter diagrams)
    with open(os.path.join(FIG_DIR, "cover_perfected.png"), "rb") as f:
        files["word/media/image1.png"] = f.read()

    new_images = [
        ("rId101", 101, "image6.png",  os.path.join(FIG_DIR, "fig1b_existence_cascade.png")),
        ("rId102", 102, "image7.png",  os.path.join(FIG_DIR, "fig1c_pedigree_collapse.png")),
        ("rId103", 103, "image8.png",  os.path.join(FIG_DIR, "fig1e_many_sites_and_targets.png")),
        ("rId104", 104, "image9.png",  os.path.join(FIG_DIR, "fig5_three_questions.png")),
        ("rId105", 105, "image10.png", os.path.join(FIG_DIR, "fig6_simulation_sensitivity.png")),
        ("rId106", 106, "image11.png", os.path.join(FIG_DIR, "fig7_pareto_mdl.png")),
        ("rId107", 107, "image12.png", os.path.join(FIG_DIR, "fig8_monte_carlo_and_ladder.png")),
        ("rId108", 108, "image13.png", os.path.join(FIG_DIR, "fig1d_human_scale_intuition.png")),
        ("rId109", 109, "image14.png", os.path.join(FIG_DIR, "fig9_quantum_wall.png")),
        # 11 cohesive Chapter Opening Art Plates
        ("rId110", 110, "image15.png", os.path.join(FIG_DIR, "art_ch01.png")),
        ("rId111", 111, "image16.png", os.path.join(FIG_DIR, "art_ch02.png")),
        ("rId112", 112, "image17.png", os.path.join(FIG_DIR, "art_ch03.png")),
        ("rId113", 113, "image18.png", os.path.join(FIG_DIR, "art_ch04.png")),
        ("rId114", 114, "image19.png", os.path.join(FIG_DIR, "art_ch05.png")),
        ("rId115", 115, "image20.png", os.path.join(FIG_DIR, "art_ch06.png")),
        ("rId116", 116, "image21.png", os.path.join(FIG_DIR, "art_ch07.png")),
        ("rId117", 117, "image22.png", os.path.join(FIG_DIR, "art_ch08.png")),
        ("rId118", 118, "image23.png", os.path.join(FIG_DIR, "art_ch09.png")),
        ("rId119", 119, "image24.png", os.path.join(FIG_DIR, "art_ch10.png")),
        ("rId120", 120, "image25.png", os.path.join(FIG_DIR, "art_ch11.png")),
        # 5 Essential Chapter Explanatory Diagrams
        ("rId121", 121, "image26.png", os.path.join(FIG_DIR, "fig0_bayesian_flow.png")),
        ("rId122", 122, "image27.png", os.path.join(FIG_DIR, "fig1f_christian_timeline.png")),
        ("rId123", 123, "image28.png", os.path.join(FIG_DIR, "fig1g_quran_timeline.png")),
        ("rId124", 124, "image29.png", os.path.join(FIG_DIR, "fig1h_moral_profiles.png")),
        ("rId125", 125, "image30.png", os.path.join(FIG_DIR, "fig7b_five_family_flip.png")),
    ]

    rels_root = ET.fromstring(files["word/_rels/document.xml.rels"])
    REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"
    ET.register_namespace("", REL_NS)
    for rid, _, media_name, disk_path in new_images:
        with open(disk_path, "rb") as f:
            files[f"word/media/{media_name}"] = f.read()
        rel = ET.SubElement(rels_root, f"{{{REL_NS}}}Relationship")
        rel.set("Id", rid)
        rel.set("Type", "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image")
        rel.set("Target", f"media/{media_name}")
    files["word/_rels/document.xml.rels"] = ET.tostring(rels_root, encoding="utf-8", xml_declaration=True)

    # 2. Parse word/document.xml
    doc_root = ET.fromstring(files["word/document.xml"])
    body = doc_root.find(w("body"))

    def find_idx(substr, start=0):
        for i in range(start, len(body)):
            if substr in elem_text(body[i]):
                return i
        raise ValueError(f"Anchor not found: {substr}")

    # --- FRONT MATTER EDITS ---
    import copy
    idx_rev = find_idx("NINTH REVISION")
    replace_para_text(body[idx_rev], "NINTH REVISION", "ELEVENTH REVISION")

    # Add the Appendix I line to the Contents. Page numbers are no longer typed
    # here: make_contents_automatic() turns the whole list into a real table of
    # contents field that LibreOffice or Word fills in from the headings.
    idx_toc_app_h = None
    for i in range(6, 30):
        ts = body[i].findall(f".//{w('t')}")
        if len(ts) >= 2 and (ts[0].text or "").startswith("Appendix H."):
            idx_toc_app_h = i
            break
    if idx_toc_app_h is None:
        raise ValueError("Contents line for Appendix H not found")
    toc_app_i = copy.deepcopy(body[idx_toc_app_h])
    ts_i = toc_app_i.findall(f".//{w('t')}")
    ts_i[0].text = "Appendix I. The Worldview Probability Engine"
    body.insert(idx_toc_app_h + 1, toc_app_i)

    idx_rp = find_idx("4.14–4.26")
    replace_para_text(
        body[idx_rp],
        "4.14–4.26    Existence, design, biology and human origins",
        "4.14–4.27    Existence, design, biology, human origins and simulation",
    )
    idx_rp2 = find_idx("9.13–9.21")
    replace_para_text(
        body[idx_rp2],
        "9.13–9.21    Joint evidence and thresholds",
        "9.13–9.23    Joint evidence, simulation, three questions and MDL bit-scale",
    )
    idx_rp3 = find_idx("H.4–H.8")
    replace_para_text(body[idx_rp3], "H.4–H.8", "H.4–H.10 & Appendix I (Worldview Probability Engine)")

    idx_auth0 = find_idx("This dissertation was prepared by Jack Broda with substantial help")
    replace_para_text(
        body[idx_auth0],
        "OpenAI’s GPT model, working through the Codex environment, produced the adjudication that forms the backbone of Chapters 3 to 6 and 8 to 10. Anthropic’s Claude model checked that document’s references against publishers’ records and other primary sources, applied the corrections the check required, researched and wrote the chapter on Judaism, Hinduism and Buddhism, and expanded the whole into its present form.",
        "OpenAI’s ChatGPT 6.3 Astra (working through the Codex environment) produced the six-brief adjudication that forms the backbone of Chapters 3 to 6 and 8 to 10. Anthropic’s Claude Opus 5.5 checked all 214 references of the source analysis against publishers’ records and primary sources, applied the corrections the check required, researched and wrote Chapter 7 on Judaism, Hinduism and Buddhism, and expanded the whole into its full monograph form.",
    )

    idx_auth = find_idx("Ninth revision.")
    replace_para_text(
        body[idx_auth],
        "OpenAI’s Codex",
        "OpenAI’s ChatGPT 6.3 Astra (Codex)",
    )
    body.insert(
        idx_auth + 1,
        make_para(
            "Jack Broda directed the Tenth Revision in December 2026 with Google Antigravity (Gemini 4 Neon), which had earlier conducted the outside hostile Bayesian peer reviews recorded in Appendix H. Revision X added the comprehensive simulation hypothesis investigation (§4.27), four new cosmic-to-personal existence-scale diagrams (§§4.14–4.15, Figures 1b–1e), global metaphysical mapping for panentheism, pantheism, classical Chinese and African traditions (§7.9), the revised Bayesian synthesis separating Q1, Q2 and Q3 (§9.22, Figures 5–6), the Shannon log-odds bit-ledger (§9.23, Figure 7), the Structural Fairness Audit (§10.15), Pascal’s Wager and the Many-Gods Objection (§10.16), and Appendix I with the interactive 8-tab Worldview Probability Engine.",
            lead_bold="Tenth revision. ",
        ),
    )
    body.insert(
        idx_auth + 2,
        make_para(
            "Following a Round 3 adversarial AI peer-review audit of Revision X (three AI reviewer personas playing specialist roles across philosophy of religion, physics/biology, and comparative religion), the Eleventh Revision (December 2026) applied all nine objective mathematical, physical, structural and bibliographic corrections, added the Equal-5-Macro-Families fairness test (§10.15) and correlated 100,000-run Monte Carlo uncertainty analysis (Appendix I), synchronized Chapter 11 and the Table of Contents, and recorded the full Round 3 panel critique, independent recalculation and point-by-point response in Appendix H.10.",
            lead_bold="Eleventh revision. ",
        ),
    )

    idx_auth_lim = find_idx("Second, the probability figures in Chapter 9")
    replace_para_text(
        body[idx_auth_lim],
        "Second, the probability figures in Chapter 9 are illustrations of how the qualitative judgments could be expressed numerically. They are not measurements, and they should not be quoted as if they were.",
        "Second, the percentage figures in Chapter 9 and Appendix I do not claim to measure accurate, objective probabilities for any worldview or religion. They function strictly as a transparent comparative scale recording what the adversarial AI adjudications and peer reviews argued over and decided under stated assumptions—so readers can see exactly where the arguments moved the balance and how different assumptions shift it.",
    )

    idx_abs = find_idx("The joint sensitivity test gives 44.27%")
    replace_para_text(
        body[idx_abs],
        elem_text(body[idx_abs]),
        "In the unified Revision X distribution, which splits physicalist naturalism (31% prior) into unsimulated physicalism (27%) and naturalistic simulation (4%), naturalism leads with about 43%, perfect theism receives about 19% and purposive ultimate views together about 36%. Across the eight simulation scenarios of §9.22, naturalism stays between about 40% and 45%. Each particular religion receives far less: Nicene Christianity, Islam and theistic Vedānta about 1% each, Judaism together about 2% and traditional Buddhism about 2%. The traditions treated more briefly carry wider ranges than these single figures suggest (§11.1). No complete worldview holds a majority. Naturalism’s lead of about 7 points over the purposive family is slight in the sense defined in §3.2.6, because reasonable changes to central assumptions reverse it (§11.1). The ranking is sensitive to how the starting priors are grouped (§10.15): with five equal macro-families, naturalism falls from about 43% to about 20% and purposive ultimate reality leads with about 34%, while with three equal macro-families naturalism keeps the lead, about 34% to 26%. Changing how starting probabilities are grouped can therefore decide which side leads. Separating three previously conflated questions gives about 43% for intentional creation of our observable universe (Q1), about 40% for an intelligent foundation of ultimate reality (Q2), and about 43% for at least one deity excluding simulators (Q3), or about 46% if creator-simulators count as deities. On a Shannon log-odds bit-scale (§9.23), naturalism and purposive ultimate reality are separated by about a quarter of a bit. The sensitivity results illustrate, without proving, that careful readers can reasonably reach either answer on that question; this latitude does not extend to particular revealed traditions or to claims that conflict with secure evidence (§11.13). Revision XII tests the model against four internal objections (§9.24). Across reasonable ranges for dependence between the evidence, for how the worldviews are divided, for the priors and for each likelihood ratio, naturalism stays ahead of perfect theism in every test but one, and every separately reported religion stays below 10% in the tests shown. Naturalism’s lead over the purposive family holds in about 85% of joint likelihood draws and in six of ten ways of dividing the worldviews, and the evidence does not settle the order of the particular religions. All 483 printed Revision IX figures were recomputed from published inputs, and each matches. Across 100,000 Monte Carlo draws (Appendix I), small independent changes to the inputs keep Q1–Q3 in the contested middle, while realistic cross-parameter correlation (ρ = 0.55) widens the 10%–90% band for Q1 to roughly 15%–87%, with about 3% of draws above 95%. These figures are rounded because the inputs are judgments; Chapter 9 and Appendix I give them to two decimal places only so that each calculation can be checked. Throughout this study, these percentages do not claim to be accurate objective probabilities; they serve strictly as an explicit comparative scale summarizing what the adversarial AI adjudications argued over and decided under stated assumptions.",
    )

    # --- CHAPTER 1 (§1.8): AUTHOR'S PERSONAL STANDPOINT DISCLOSURE ---
    idx_ch2 = find_idx("CHAPTER  02")
    body.insert(
        idx_ch2,
        make_para(
            "In the interest of complete candor, I am not a professional philosopher, theologian or scientist—just a curious individual exploring consciousness, existence and the question of ultimate reality—and I am a believing Catholic Christian. That personal standpoint is stated openly here so readers can examine this study with full knowledge of my starting point rather than guessing at hidden motives or mistaking this work for credentialed expertise. Alongside the primary goal of weighing competing worldviews fairly on public evidence, a second main aim of this project is an open experiment: seeing what frontier AI models actually say—and how they rank worldviews, weigh evidence and critique one another—when asked to evaluate the publicly available arguments under explicit, auditable rules. That experimental aim stands beside rather than taking away from the philosophical goals of the book: every argument, source and calculation still stands or falls on its own public merits. My personal conviction is never used as an evidential premise anywhere in the argument. On the contrary, the adversarial briefs, uniform historical standards, adversarial AI critiques and reproducible Bayesian and log-odds models were deliberately structured to prevent personal bias from tilting the public-evidence ledger; applied neutrally, the baseline public-evidence model places philosophical naturalism ahead of Nicene Christianity, illustrating that my personal faith did not dictate the outcome. Readers should weigh every claim strictly on its public reasoning, not on the author’s credentials or personal beliefs.",
            lead_bold="Author’s standpoint. ",
        ),
    )

    # --- CHAPTER 4: EXISTENCE-SCALE DIAGRAMS IN §§4.14–4.15 ---
    # Diagram 1b right after Figure 1's "How to read this"
    idx_fig1_htr = find_idx("Penrose would require about 10¹²³ units")
    fig1b_elems = [
        make_image_para("rId101", 101, "fig1b_existence_cascade.png", new_images[0][3]),
        make_caption_title("Figure 1b   /   The cosmic-to-personal rarity cascade"),
        make_how_to_read(
            "Panel A plots negative base-ten logarithms (−log₁₀ p) across three color-coded reference classes: independently specified cosmic preconditions (copper), planetary and evolutionary filters (teal), and retrospective personal birth specificity (navy). Panel B plots log₁₀(−log₁₀ p), the logarithm of the number of digits, exposing the double-exponential chasm separating single-birth scales (14.6 digits) and vacuum energy (120 digits) from a ten-generation pedigree (14,899 digits), a 250,000-year single line (102,314 digits), and Penrose’s initial-entropy ratio (10¹²³ digits)."
        ),
        make_para(
            "Visualizing these numbers across two nested logarithmic tiers clarifies why intuition breaks down when people ask how rare it is to be alive. On a linear order-of-magnitude scale (Panel A), the chance of a habitable-zone rocky planet (0.51 orders) is barely a hairline beside an exact gamete pair (11.01 orders) or the vacuum-energy window (120 orders). Yet even that scale collapses completely when extended to multi-generation pedigrees or cosmic initial conditions (Panel B): Penrose’s phase-space ratio sits 121 powers of ten beyond the vacuum-energy bar in the number of digits alone. Separating these tiers prevents rhetorical conflation between independently specified cosmic preconditions and retrospective personal detail."
        ),
    ]
    for offset, el in enumerate(fig1b_elems):
        body.insert(idx_fig1_htr + 1 + offset, el)

    # Diagram 1c in §4.14.7 right before §4.14.8
    idx_4148 = find_idx("4.14.8 What follows from an improbable birth?")
    fig1c_elems = [
        make_image_para("rId102", 102, "fig1c_pedigree_collapse.png", new_images[1][3]),
        make_caption_title("Figure 1c   /   Ancestral explosion versus pedigree collapse and contact-pool sensitivity"),
        make_how_to_read(
            "Panel A compares theoretical binary ancestor slots (2ᴳ, copper) against approximate historical world population (dashed teal) across forty generations (~1,076 years at 26.9 years per generation). The shaded region above the crossing (~G = 29) is mathematically impossible without repeated shared ancestors. Panel B displays Table 8’s sensitivity test: shifting the assumed contact pool k tenfold or reducing distinct conceptions from 1,023 to 900 alters the ten-generation exponent by thousands of orders of magnitude."
        ),
    ]
    for offset, el in enumerate(fig1c_elems):
        body.insert(idx_4148 + offset, el)

    # Diagram 1d at the end of §4.14.8 right before §4.15
    # (numbered 1d because it comes before the many-sites figure in §4.15.5)
    idx_415 = find_idx("4.15 Which small probabilities change the odds?")
    fig1d_elems = [
        make_image_para("rId108", 108, "fig1d_human_scale_intuition.png", new_images[7][3]),
        make_caption_title("Figure 1d   /   What these chances actually look like at human scale"),
        make_how_to_read(
            "Top row: a literal dot-field zoom from 1 in 100 to 1 in 10,000, illustrating why human visual intuition breaks down long before reaching a single human birth (1 in 10¹¹) or the vacuum-energy window (1 in 10¹²⁰). Bottom row: verified physical-world equivalents for each key probability in §4.14, marking the 10⁸⁰ observable-universe atom ceiling."
        ),
    ]
    for offset, el in enumerate(fig1d_elems):
        body.insert(idx_415 + offset, el)

    # Diagram 1e in §4.15.5 right before "WHAT ENTERS THE FINAL COMPARISON"
    idx_what_enters = find_idx("WHAT ENTERS THE FINAL COMPARISON")
    fig1e_elems = [
        make_image_para("rId103", 103, "fig1e_many_sites_and_targets.png", new_images[2][3]),
        make_caption_title("Figure 1e   /   Many-sites saturation and why retrospective specificity cancels"),
        make_how_to_read(
            "Panel A plots the Poisson probability of at least one observer-bearing world across 3.7 billion habitable-zone candidates (10¹⁰ stars × 0.37, §4.15.3) as a function of the joint per-planet success chance f, marking Table 6’s values and the exact 50% threshold (f = 1.87 × 10⁻¹⁰). Panel B illustrates Equation 52: a purely retrospective biography (wᵢ = 1/K) produces a likelihood ratio of exactly 1.0 regardless of how tiny 1/K is, whereas an independently specified target class (wᵢ ≫ 1/K) can generate genuine evidential force."
        ),
    ]
    for offset, el in enumerate(fig1e_elems):
        body.insert(idx_what_enters + offset, el)

    # --- CHAPTER 4: NEW §4.27 SIMULATION HYPOTHESIS ---
    idx_ch5 = find_idx("CHAPTER  05")
    sim_ch4_elems = [
        make_heading2("4.27 The simulation hypothesis: created reality without ultimate theism", page_break=True),
        make_para(
            "Revision IX touched simulated existence only in a single sentence of §9.13.1, noting that a powerful programmer does not automatically qualify as a deity. That brief dismissal left a major structural hypothesis unexamined. If our observable universe were an artificial simulation running on a computational substrate inside a deeper physical reality, intentional creation would be true of our universe even if ultimate reality were wholly naturalistic. The simulation hypothesis therefore forces a sharper distinction than traditional debates between naturalism and theism recognize."
        ),
        make_para(
            "At first glance, simulated existence appears to offer an alternative explanation for many observations commonly cited as evidence for a Creator. Table 25b maps eight such observations against their proposed simulation explanations and identifies the independent predictive test each explanation must pass. Logical compatibility is cheap; Bayesian credit depends on whether a resource-bounded, naturalistic simulation actually predicts these features better than an unsimulated physical world."
        ),
        make_caption_title("TABLE  25b     /     Observations often cited for creation and their simulation counterparts"),
        make_table(
            ["Observation", "Proposed simulation explanation", "Independent predictive assessment"],
            [
                ["Mathematical laws", "Underlying computational rules or discrete algorithms", "Explains computable regularity, but leaves unexplained why the base reality itself has mathematical laws capable of computation."],
                ["Fine-tuning", "Deliberately selected simulation parameters", "Relocates rather than removes fine-tuning: base reality must still permit complex chemistry, engineers and high-density computation."],
                ["Origin of the universe", "Initialization of a simulation run", "Accounts for a local temporal start (t = 0) without explaining why the base physical order exists at all."],
                ["Biological complexity", "Programmed evolutionary processes or seeded initial states", "Compatible with evolutionary descent, but incurs a computational-cost penalty when deep molecular and fossil histories are rendered in full."],
                ["Consciousness", "Simulated minds or externally interfaced brains", "Pure digital simulation requires substrate independence (computational functionalism), a contested extra commitment; external interfacing leaves mind unsolved at base level."],
                ["Divine hiddenness", "Deliberate noninterference by researchers or programmers", "Naturally expects noninterference without the moral tension facing a relational, perfectly loving God."],
                ["Miracles", "External intervention, debugging or parameter edits", "Logically possible, but unpredicted unless programmers have a specific motive to intervene selectively in ancient history."],
                ["Human suffering", "Experimentation, indifference or computational constraints", "Avoids the problem of perfect goodness, yet faces Bostrom’s ethical filter if advanced civilizations restrict high-suffering ancestor simulations."],
            ],
            [1750, 2900, 4653],
        ),
        make_how_to_read(
            "Read across from observation to predictive assessment. A simulation explanation earns Bayesian credit only where it raises the probability of the observed feature above unsimulated physicalism without relying on ad hoc post-hoc adjustments."
        ),
        make_heading3("4.27.1 Bostrom’s trilemma and Descartes’ skeptical scenarios"),
        make_para(
            "Modern discussion begins with Nick Bostrom’s (2003) simulation argument, which derives a three-way disjunction from an assumption of substrate independence for consciousness and a demographic self-sampling principle (Bostrom 2002). Bostrom argues that at least one of three propositions must be true: (1) the fraction of human-level civilizations that reach a posthuman stage capable of running high-fidelity ancestor simulations is very close to zero; (2) the fraction of posthuman civilizations interested in running significant numbers of ancestor simulations is very close to zero; or (3) the fraction of all observers with our kind of experiences who are living in a simulation is very close to one."
        ),
        make_para(
            "Bostrom’s argument differs in structure from René Descartes’ (1641/1996, First Meditation) evil-demon hypothesis and Hilary Putnam’s (1981, ch. 1) brain-in-a-vat scenario. Descartes and Putnam introduced skeptical possibilities to test the foundations of knowledge and semantic reference without claiming that deceived minds outnumber undeceived ones. Bostrom instead offers a demographic argument: if even a tiny fraction of technological civilizations survive and run vast numbers of conscious simulations, simulated minds would vastly outnumber biological ones, and an observer ignorant of their layer should assign high credence to being simulated. David Kipping (2020b) formalized Bostrom’s trilemma in a Bayesian framework, collapsing the first two horns into a single physical-base hypothesis and showing that under neutral priors the odds between base reality and simulated existence remain close to even—and tilt against simulation if most simulated worlds cannot themselves spawn nested simulations."
        ),
        make_para(
            "The demographic step also carries a subtle circularity risk. Estimating posthuman computing budgets (such as planetary-scale or stellar-scale computers executing 10³³–10⁴² operations per second) relies on the physical laws we observe inside our universe. If we are simulated, our observed physics may not mirror the thermodynamic or computational limits of base reality. Conversely, if our physics does mirror base reality, then the severe quantum-scaling constraints examined in §4.27.3 apply directly to the simulators."
        ),
        make_heading3("4.27.2 Can consciousness be computationally instantiated?"),
        make_para(
            "A digital simulation populated by native simulated minds requires substrate independence: the thesis that implementing the right computational organization on silicon, photonic circuits or any other physical medium suffices to instantiate genuine conscious experience. That thesis is widely defended by computational functionalists (Chalmers 2022) and seriously contested by biological naturalists and critics of purely syntactic computation (Searle 1980). If consciousness depends on specific biological biochemistry, intrinsic categorical properties (Russellian monism, §4.8.4), or non-computable physical dynamics, then an ancestor simulation running on a digital computer would contain philosophical zombies rather than experiencing observers—driving the probability that we are native simulated minds to zero."
        ),
        make_para(
            "An alternative version of the hypothesis—often called a “bio-sim” or brain-in-a-vat model—avoids substrate independence by feeding simulated sensory inputs into biological brains existing at base reality. That variant, however, forfeits Bostrom’s demographic multiplier: it cannot generate trillions of cheap digital minds per biological civilization, and it leaves the origin of conscious biological brains completely unexplained at the base level. Because pure naturalistic simulation commits to computational functionalism on top of physicalism, it is logically narrower than unsimulated physicalist naturalism (which remains compatible with both functionalism and biological naturalism). Accordingly, in Chapter 9 (§9.22), naturalistic simulation receives a modest Mind penalty (0.80) relative to unsimulated physicalism, with sensitivity tested across both functionalist-friendly (1.00) and biological-barrier (0.40) assumptions."
        ),
        make_heading3("4.27.3 Computational feasibility, quantum scaling and lazy rendering"),
        make_para(
            "Simulating an entire observable universe at the resolution of known physics is extraordinarily expensive. Because the Hilbert space of an N-particle entangled quantum system grows exponentially as 2ᴺ, exact classical simulation of even a few hundred interacting quantum particles exhausts any plausible macroscopic computer. Even if simulators possessed base-level quantum computers, rendering ~10⁸⁰ baryons across 13.8 billion years of cosmic expansion, stellar nucleosynthesis, geological strata and unbroken phylogenetic history would demand staggering resources."
        ),
        make_para(
            "Advocates of the simulation hypothesis therefore routinely appeal to “lazy rendering” or on-demand coarse-graining: simulating microscopic quantum states, distant galaxies or deep historical details only when observers probe them, much as a video game renders only the player’s field of view. Yet lazy rendering is a risky prediction that meets friction from the actual scientific record (§§4.24, 8.1.1, 8.4.2). Whenever human instruments have probed deeper into regimes never observed by our ancestors—from the cosmic microwave background and primordial nucleosynthesis to high-energy particle collisions, ancient DNA and nested endogenous retroviruses—the data have exhibited seamless, mutually consistent causal continuity across independent channels. A resource-constrained simulation could still achieve such consistency by investing enormous compute or patching queries dynamically, but an unsimulated physical world governed by local laws produces seamless deep-time consistency automatically. In §9.22, this asymmetry enters as a modest Mechanisms penalty (0.85, tested down to 0.50 under strict compute bottlenecks)."
        ),
        make_heading3("4.27.4 Observer demographics and the ethical filter"),
        make_para(
            "Even if posthuman civilizations can run billions of ancestor simulations, whether simulated observers actually outnumber biological observers depends on what advanced civilizations choose to run. Bostrom (2003) already noted the second horn of his trilemma: mature civilizations with high ethical standards might regard the creation of billions of conscious beings subjected to disease, predation, starvation and premature death as morally impermissible. Preston Greene (2020) and Eric Schwitzgebel (2024) further explore the ethics of simulation and the “termination risk” that discovering our simulated status could prompt simulators to halt the experiment."
        ),
        make_para(
            "Compared with perfect theism, naturalistic simulation avoids the acute problem of evil because finite programmers need not be omnibenevolent or omnipotent; they might be curious historians, indifferent experimenters or constrained by technical trade-offs. Compared with an unsimulated, wholly impersonal universe, however, the ethical filter introduces a mild expectation that deliberate creators of conscious simulations would curtail gratuitous agony. Naturalistic simulation therefore pays a much smaller suffering cost than perfect theism (0.90 versus 0.50 in §9.22), while still trailing completely indifferent unsimulated physics."
        ),
        make_heading3("4.27.5 Nested simulations and the impossibility of an infinite regress"),
        make_para(
            "If simulated civilizations can themselves build computers and run further simulations, reality might consist of a nested stack of simulated worlds. Could such a stack extend infinitely downward or upward without any unsimulated base reality? Physics and information theory place a strict bound on downward nesting: each simulated layer must be represented within the physical states of its host, and thermodynamic dissipation (Landauer’s principle) plus computational overhead ensure that each nested simulation commands strictly less memory and processing power than the world above it. Any finite base universe can therefore host only a finite nesting depth."
        ),
        make_para(
            "Upward nesting faces the same contingency problem examined in §§4.1–4.4 and §11.10. Even an endless upward chain of simulations would be a chain of dependent computational processes whose collective existence and capacity for computation remain unexplained. Consequently, the simulation hypothesis cannot eliminate the need for an unsimulated base reality. It only adds one or more intermediate engineered layers between us and whatever grounds reality fundamentally."
        ),
        make_heading3("4.27.6 Potential empirical tests and falsifiability"),
        make_para(
            "Unlike Descartes’ evil demon, specific physical models of a simulated universe generate testable predictions. Silas Beane, Zohreh Davoudi and Martin Savage (2014) examined how a universe simulated on a discrete spacetime lattice (analogous to lattice quantum chromodynamics) would break continuous rotational invariance at ultra-high energies, leaving an anisotropic signature in the Greisen–Zatsepin–Kuzmin (GZK) cutoff of ultra-high-energy cosmic rays. Tom Campbell et al. (2017) proposed delayed-choice quantum-erasure variations designed to probe whether rendering depends on observer information storage."
        ),
        make_para(
            "To date, no empirical anomaly—neither cosmic-ray lattice anisotropy nor macroscopic rendering glitches—has been confirmed. At the same time, the Duhem–Quine problem limits falsifiability: null results constrain particular discrete-lattice or low-budget simulation architectures, not every conceivable simulation (for instance, a continuous analog simulation or one whose lattice spacing lies at the Planck scale, far beyond accessible energies). Simulation theory is therefore partially testable in its concrete physical variants, while its most general form remains underdetermined by current data."
        ),
        make_heading3("4.27.7 Does a simulator qualify as God, or merely relocate the mystery?"),
        make_para(
            "David Chalmers (2022, chs. 7–8) argues that if our universe were created by an intelligent programmer who designed its laws, initiated its existence and possesses vast power over its states, that programmer would qualify as a limited creator-god in a meaningful sense, even while lacking omniscience, omnipotence or ultimate metaphysical necessity. By contrast, §9.13.1 stipulates that an extraterrestrial, animal or programmer does not qualify as a deity merely by possessing superior technical power. Rather than treating either stipulation as uniquely correct, Revision X treats this boundary explicitly as a classification sensitivity in §9.22."
        ),
        make_para(
            "The deeper philosophical implication is independent of terminology. Suppose tomorrow we conclusively discovered—through an unambiguous mathematical watermark or direct communication from the console—that our universe is a deliberate simulation. That discovery would establish intentional creation of our observable universe, yet it would leave five fundamental questions completely unanswered: (1) Who or what created the programmers? (2) Why does their underlying base reality exist rather than nothing? (3) Where did their intelligence originate? (4) Why do their base physical laws permit stable matter, life and high-density computation? (5) Is their own reality simulated?"
        ),
        make_para(
            "Simulation theory therefore relocates the cosmological and fine-tuning mysteries of Chapter 4 to a deeper level of reality rather than solving them. In doing so, it exposes a crucial distinction that Revision IX’s single 42.39% (or 44.27%) deity figure conflated: our observable universe could have an intelligent creator even if ultimate reality is entirely naturalistic. Revision X therefore separates three probability questions in §9.22: the probability that our observable universe was intentionally created (Q1), the probability that ultimate reality has an intelligent foundation (Q2), and the probability that at least one deity exists (Q3)."
        ),
        make_heading3("4.27.8 Mathematical formulation of Bostrom’s trilemma, Kipping’s bound and SSA versus SIA"),
        make_para(
            "Expressed quantitatively, Bostrom’s (2003) demographic fraction of simulated observers is f_sim = (f_p · f_I · N̄_H) / (f_p · f_I · N̄_H + 1), where f_p is the fraction of human-level civilizations reaching a posthuman stage, f_I is the fraction interested in running ancestor simulations, and N̄_H is the average number of ancestor simulations run per interested civilization (with subscript H denoting human-level ancestor simulations, assuming equal average observer-moments per civilization). Because N̄_H could plausibly be enormous if digital compute is cheap, even a modest product f_p · f_I pushes f_sim close to one. David Kipping (2020b) reformulated Bostrom’s trilemma in a Bayesian framework by collapsing the first two prongs into a single physical-base hypothesis under a 50/50 principle-of-indifference prior and distinguishing parous (simulation-spawning) worlds from nulliparous (non-spawning) worlds at the bottom of a finite stack—showing that observing no human-built conscious simulations yet leaves base reality at roughly even odds (~50.2%) under neutral priors."
        ),
        make_para(
            "The demographic step also depends on a disputed principle of anthropic reasoning (Bostrom 2002). Under the Self-Sampling Assumption (SSA), an observer reasons as if drawn randomly from the actual reference class of observers, which favors simulation whenever simulated minds outnumber biological ones. Under the Self-Indication Assumption (SIA), the sheer fact that one exists favors hypotheses that produce more observers in total—boosting both multiverse naturalism and high-simulation-count hypotheses simultaneously, while introducing notorious “presumptuous philosopher” distortions. Consequently, Bostrom’s demographic weight cannot be treated as a theory-free measurement; in §9.22 it enters as an explicit prior sensitivity table from 1% to 20% (and continuous curve to 25% in Figure 6)."
        ),
        make_heading3("4.27.9 Physical compute ceilings: Landauer, Margolus–Levitin and Bekenstein bounds"),
        make_para(
            "Assuming base reality obeys thermodynamics and quantum mechanics broadly similar to our own, three fundamental physical limits constrain any simulator’s computing budget (though strictly speaking, applying our observed ħ, k_B and c to base reality is conditional on base physics resembling simulated physics). First, Landauer’s principle (Landauer 1961) sets a minimum energy dissipation of E ≥ k_B T ln 2 for every logically irreversible bit erasure, though logically reversible classical computation and unitary quantum computation avoid Landauer heat dissipation. Second, the Margolus–Levitin theorem (Margolus and Levitin 1998) caps the maximum rate of orthogonal quantum state transitions at ν_max = 2E / (π ħ)—reaching ~1.1 × 10⁸¹ operations per second for a solar-mass Dyson computer, compared with Bostrom’s ~10³³–10⁴² classical operations per second for a planetary-mass computer. Third, the Bekenstein bound (Bekenstein 1981) limits the maximum entropy storable within a finite spatial region of radius R and energy E."
        ),
        make_para(
            "Even at planetary-scale classical budgets (~10³³–10⁴² ops/sec), a simulator could emulate coarse macroscopic human environments, yet exact classical tracking of the 2ᴺ entangled quantum state vector of even a macroscopic mole of interacting particles (~10²³ particles) remains vastly beyond any classical computer—unless base reality runs on a native quantum computer whose Hilbert space scales natively with physical qubits. This bottleneck explains why classical-hardware simulations require aggressive coarse-graining or lazy rendering, motivating the modest Mechanisms penalty evaluated in §9.22."
        ),
        make_heading3("4.27.10 Is quantum mechanics evidence of lazy rendering?"),
        make_para(
            "Popular discussions frequently liken quantum wave-function collapse or double-slit interference to video-game occlusion culling—claiming that reality remains unrendered until a conscious player looks. Modern quantum physics undermines that analogy on two primary fronts. First, environmental decoherence (Zurek 2003) shows that macroscopic definiteness arises continuously through local physical interactions with photons, air molecules and thermal baths—long before any conscious mind is present, including in the early universe billions of years before life emerged. Second, Bell-inequality violations demonstrate non-local quantum correlations that are harder, not easier, to compute on local classical grid architectures. While effective-field-theory coarse-graining could in principle generate macroscopic observables like the 2D cosmic microwave background sky map without tracking 10⁸⁰ individual early-universe baryons, quantum mechanics itself supplies no clean empirical signature of observer-triggered lazy rendering."
        ),
        make_heading3("4.27.11 Metaphysical structuralism, theistic simulations and administrator miracles"),
        make_para(
            "David Chalmers (2022) draws a vital distinction between skeptical and structural interpretations of simulated reality. Even if our universe runs on bits in a base-level computer, tables, neurons, galaxies and human suffering are not hallucinations; they are real higher-level structural patterns realized on digital hardware, much as chemistry is realized on quantum fields. Discovering that we are simulated would revise our fundamental physics, not turn our lives or moral duties into illusions."
        ),
        make_para(
            "Finally, simulation is compatible with theism as well as naturalism. A theistic simulation—a universe simulated by finite creatures living inside a base reality ultimately created by God—already belongs inside the theistic parent branches of Chapter 9, because its ultimate foundation is divine. Conversely, invoking “administrator interventions” to explain historical miracles or post-mortem mind uploading (digital resurrection) faces the exact same evidential filter as traditional revelation in Chapters 5–8: it is logically possible, but earns no positive likelihood credit without independent, verifiable public evidence distinguishing deliberate console intervention from ordinary historical and neurological processes."
        ),
        make_callout(
            "Finding.",
            "Naturalistic simulation is a coherent hypothesis that separates local cosmic creation from ultimate theism. Physical compute ceilings (Landauer, Margolus–Levitin and Bekenstein bounds), environmental decoherence against naive lazy rendering, Kipping’s finite-stack Bayesian analysis, substrate independence and Bostrom’s ethical filter all restrain its baseline likelihood product, 0.661, which is 1.08 for order × 0.80 for mind × 0.90 for suffering × 0.85 for mechanisms, with hiddenness and history at 1.00 (§9.22, Table 65b). Above all, it relocates the mystery of ultimate existence to base reality, requiring three separated probability questions in Chapter 9 (§9.22)."
        ),
    ]
    for offset, el in enumerate(sim_ch4_elems):
        body.insert(idx_ch5 + offset, el)

    # --- CHAPTER 7: NEW §7.9 GLOBAL METAPHYSICAL MAPPING (RENUMBERED TO AVOID DUPLICATE §7.8) ---
    idx_ch8 = find_idx("CHAPTER  08")
    global_ch7_elems = [
        make_heading2("7.9 Global metaphysical mapping: panentheism, pantheism, Chinese and African traditions", page_break=True),
        make_para(
            "Chapters 5 through 7 examined the major Abrahamic and South Asian traditions in detail. Two legitimate questions remain for global completeness: where do classical pantheism and process panentheism stand, and how do major non-Western metaphysical frameworks outside the Indian and Abrahamic worlds—specifically classical Chinese cosmology and traditional African theisms—map onto the mutually exclusive partition of Chapter 9?"
        ),
        make_heading3("7.9.1 Spinozistic pantheism and process panentheism"),
        make_para(
            "Baruch Spinoza’s substance monism (Spinoza 1677/1985, Ethics I) identifies God with Nature (Deus sive Natura): a single, necessary, infinite substance possessing both physical extension and thought, acting by necessity rather than anthropomorphic free choice. Because Spinozistic pantheism denies a separate personal creator who intervenes in history or guarantees moral protection, it avoids the problem of evil and divine hiddenness while still affirming a necessary, unified ground of mind and matter. In Chapter 9’s mutually exclusive partition, impersonal pantheism maps most closely onto Russellian naturalism or impersonal idealism—with the explicit caveat that Spinoza’s strict necessitarianism distinguishes it from contingent naturalistic formulations."
        ),
        make_para(
            "Panentheism—developed systematically in the process philosophy of Alfred North Whitehead (1929/1978) and Charles Hartshorne (1948)—holds that the universe exists within God while God also transcends the universe, and that God is genuinely affected by cosmic history and exercises persuasive rather than coercive power. By relinquishing classical omnipotence, process panentheism dramatically softens the evidential cost of animal and human suffering: a persuasive, co-suffering God cannot unilaterally prevent evolutionary predation or tragic accidents. In Chapter 9’s partition, process panentheism sits nearest the Limited cosmic mind branch (though unlike a contingent finite demiurge, Whitehead’s dipolar God is metaphysically necessary)."
        ),
        make_heading3("7.9.2 Classical Chinese cosmology and African traditional theisms"),
        make_para(
            "Classical Chinese thought centers on two complementary metaphysical concepts: the Dao (the nameless, spontaneous, impersonal ordering Way of the cosmos in Daoism) and Tian (Heaven, a moral cosmic order that is sometimes quasi-personal in early Confucian texts). Because classical Daoism treats the Dao as spontaneous and non-anthropomorphic rather than value-maximizing in Leslie’s sense, it aligns best with non-reductive naturalism and impersonal ground views, while moral Tian sits near the boundary between Axiarchism and Deism."
        ),
        make_para(
            "Across sub-Saharan Africa, classic indigenous traditions—such as Yoruba theology of Olodumare (Idowu 1962) and Akan metaphysics of Onyame (Wiredu 1998, who argues Akan metaphysics is quasi-physicalist rather than classically supernaturalist)—commonly affirm a supreme ordering source operating alongside subordinate agents or natural processes, without claiming an infallible written scripture. Table 39b records these approximate mappings explicitly while acknowledging that assigning them dedicated future branches would require specialist primary-language treatment."
        ),
        make_caption_title("TABLE  39b     /     Mapping process, pantheistic, Chinese and African metaphysics onto Chapter 9"),
        make_table(
            ["Tradition / Framework", "Core metaphysical commitment", "Primary Chapter 9 partition mapping"],
            [
                ["Spinozistic pantheism", "One necessary substance (Deus sive Natura) with physical and mental attributes", "Russellian naturalism / Impersonal idealism"],
                ["Process panentheism (Whitehead, Hartshorne)", "Universe within a persuasive, co-suffering, non-omnipotent God", "Limited cosmic mind (softens suffering, trades omnipotence)"],
                ["Classical Daoism (Dao)", "Spontaneous, impersonal, harmonious ordering principle of nature", "Axiarchism / Non-reductive naturalism"],
                ["Confucian Heaven (Tian)", "Moral cosmic order grounding virtue and social harmony", "Axiarchism / Moral Deism"],
                ["African high-god traditions (e.g., Olodumare, Onyame)", "Supreme creator grounding order, often operating through subordinate agents", "Generic theism (no specified scripture) / Deism / Finite-god branches"],
            ],
            [2450, 3650, 3203],
        ),
        make_how_to_read(
            "These mappings show where non-Abrahamic, non-Indian and process frameworks reside inside the 23-branch partition without double-counting them as duplicate rows."
        ),
    ]
    for offset, el in enumerate(global_ch7_elems):
        body.insert(idx_ch8 + offset, el)

    # --- CHAPTER 8: NEW §8.12.5 HISTORICAL, LITERARY & AUDIENCE CONTEXT ACROSS ALL TRADITIONS ---
    idx_ch9 = find_idx("CHAPTER  09")
    ch8_context_elems = build_context_section()
    for offset, el in enumerate(ch8_context_elems):
        body.insert(idx_ch9 + offset, el)

    # --- CHAPTER 9: CROSS-REFERENCE IN §9.13.1 AND NEW §9.22 ---
    idx_9131 = find_idx("A highly capable animal, extraterrestrial or programmer")
    replace_para_text(
        body[idx_9131],
        "A highly capable animal, extraterrestrial or programmer does not qualify merely by possessing unusual powers.",
        "A highly capable animal, extraterrestrial or programmer does not qualify merely by possessing unusual powers (see §§4.27 and 9.22 for a full analysis of the simulation hypothesis and a classification sensitivity row treating creator-simulators as limited deities).",
    )

    idx_ch10 = find_idx("CHAPTER  10")
    sim_ch9_elems = [
        make_heading2("9.22 Incorporating simulated existence and separating three questions", page_break=True),
        make_para(
            "Section 4.27 showed why the simulation hypothesis cannot be inserted as a flat, unrelated sibling row alongside naturalism and theism in Table 50. Simulation is orthogonal to ultimate metaphysics: a simulated universe could run inside a naturalistic base reality, inside a deistically created base reality, or inside a theistically grounded universe. Adding an unqualified “Simulation” row would double-count hypotheses and break the mutually exclusive partition of §9.12."
        ),
        make_heading3("9.22.1 Splitting physicalist naturalism without breaking the partition"),
        make_para(
            "To preserve mutual exclusivity and exhaustiveness while keeping the Revision IX reference architecture intact, Revision X splits the 0.31 prior of Physicalist naturalism into two exclusive leaves: Unsimulated physicalist naturalism (0.27) and Naturalistic simulation (0.04, representing roughly 13% of physicalist naturalism before evidence, with sensitivity tested from 1% to 20% in Table 65d and plotted continuously to 25% in Figure 6). Simulations running inside a theistic or deistic base reality already remain inside those parent branches, since they share an ultimate intelligent foundation. All other twenty named branches and the 9% unknown residual retain their exact Revision IX inputs from Table 50."
        ),
        make_para(
            "Each conditional likelihood ratio for Naturalistic simulation is assessed relative to unsimulated physicalist naturalism (1.00 across all columns): Order receives 1.08 (a slight local advantage for parameter selection and initialization, tightly capped because base reality still requires fine-tuned, computation-permitting laws); Mind receives 0.80 (reflecting the extra commitment to computational functionalism / substrate independence over physicalism’s broader umbrella, §4.27.2); Pain receives 0.90 (reflecting Bostrom’s ethical filter against high-suffering ancestor simulations, far milder than perfect theism’s 0.50); Hiddenness receives 1.00 (deliberate noninterference is natural for researchers); Mechanisms receives 0.85 (reflecting tension between resource-bounded lazy rendering and seamless deep-time physical and biological consistency, §4.27.3); and History receives 1.00 (no specific religious revelation is predicted). Their product is 0.66096."
        ),
        make_caption_title("TABLE  65b     /     Revision X baseline with physicalist naturalism split"),
        make_table(
            ["Family / Branch", "Prior", "Order", "Mind", "Pain", "Hid.", "Mech.", "Hist.", "Prod.", "Post."],
            [
                ["Unsimulated physicalism", "0.2700", "1.00", "1.00", "1.00", "1.00", "1.00", "1.00", "1.000", "29.79%"],
                ["Naturalistic simulation", "0.0400", "1.08", "0.80", "0.90", "1.00", "0.85", "1.00", "0.661", "2.92%"],
                ["Russellian naturalism",   "0.0700", "1.00", "1.35", "1.00", "1.00", "1.00", "1.00", "1.350", "10.42%"],
                ["Naturalism (all three)",  "0.3800", "—",    "—",    "—",    "—",    "—",    "—",    "—",     "43.13%"],
                ["Perfect theism (13 rows)","0.2800", "1.38", "1.60", "0.50", "var.", "0.82", "var.", "var.",  "18.92%"],
                ["Deism",                   "0.0700", "1.21", "1.20", "0.85", "1.00", "0.90", "1.00", "1.111", "8.58%"],
                ["Limited cosmic mind",     "0.0700", "1.21", "1.50", "0.80", "0.90", "0.86", "1.00", "1.124", "8.68%"],
                ["Idealism + Axiarchism",   "0.0800", "var.", "var.", "var.", "1.00", "var.", "var.", "var.",  "8.66%"],
                ["Buddhism + Jainism",      "0.0300", "1.00", "1.10", "1.00", "1.00", "1.00", "var.", "var.",  "3.03%"],
                ["Unconceived alternatives","0.0900", "—",    "—",    "—",    "—",    "—",    "—",    "0.906", "9.00%"],
            ],
            [2350, 760, 740, 740, 740, 740, 740, 740, 820, 933],
        ),
        make_how_to_read(
            "All branches outside physicalist naturalism retain their exact Table 50 inputs. Because naturalistic simulation has product 0.66096 (< 1.00), the average known-branch likelihood U shifts slightly from 0.92138 to 0.90648, moving total naturalism from 43.90% to 43.13% and Nicene Christianity from 1.23% to 1.25%. Full 23-row output is written by simulation_model.py to rev10_branches.csv."
        ),
        make_heading3("9.22.2 Three separated probability questions"),
        make_para(
            "Once naturalistic simulation enters the partition, Revision IX’s single “any deity” number (42.39% reference; 44.27% biological central split) is no longer sufficient. Three distinct questions must be reported side by side, each with its own well-defined membership and proportional allocation of the 9% unknown residual (matching §9.13.2):"
        ),
        make_para("Intentional creation of our observable universe: counts Perfect theism, Deism, Limited cosmic mind, and Naturalistic simulation (all hypotheses on which our observable cosmos was deliberately constructed by intelligence), plus proportional residual.", lead_bold="Q1 — "),
        make_para("Intelligent foundation of ultimate reality: counts Perfect theism, Deism, and Limited cosmic mind only, excluding both Naturalistic simulation (whose base reality is naturalistic) and non-creator finite gods (Traditional Buddhism and Jainism), plus proportional residual.", lead_bold="Q2 — "),
        make_para("Existence of at least one deity: counts Perfect theism, Deism, Limited cosmic mind, and finite gods, reported under both the §9.13.1 stipulation excluding naturalistic simulators (Q3) and Chalmers’s (2022) broader creator-god classification including simulators (Q3*).", lead_bold="Q3 — "),
        make_caption_title("TABLE  65c     /     Three separated questions in Revision X"),
        make_table(
            ["Question", "Named (h=1.0)", "Proportional (h=1.0)", "With bio split (h=0.5)", "Bayes factor (h=1.0)"],
            [
                ["Q1: Observable universe intentionally created", "39.10%", "42.96%", "44.85%", "0.737 (1.36 against)"],
                ["Q2: Ultimate reality has intelligent foundation", "36.18%", "39.76%", "41.75%", "0.770 (1.30 against)"],
                ["Q3: At least one deity (simulator excluded)", "39.21%", "43.09%", "44.98%", "0.774 (1.29 against)"],
                ["Q3*: At least one deity (simulator as creator-god)", "42.13%", "46.30%", "48.07%", "0.739 (1.35 against)"],
            ],
            [3250, 1300, 1550, 1550, 1653],
        ),
        make_how_to_read(
            "Proportional columns divide named mass by 0.91, giving the unknown 9% the same composition as named views (§9.13.2). The bio-split column applies §9.17’s central split (h = 0.5) to the mechanisms score on purposive ultimate branches."
        ),
        make_image_para("rId104", 104, "fig5_three_questions.png", new_images[3][3]),
        make_caption_title("Figure 5   /   Three separated questions in Revision X"),
        make_how_to_read(
            "Teal bars show the Revision X reference calculation (h = 1.0, simulation prior = 4%); copper bars add §9.17’s biological central split (h = 0.5). Even at a modest 4% simulation prior, observable creation (Q1) separates clearly from ultimate intelligent foundation (Q2), and counting simulators as creator-deities (Q3*) raises the deity figure by 3.21 percentage points without any new empirical discovery. The 3.21 points are the 2.92% simulation posterior of Table 65b divided by 0.91, because the proportional columns spread the unknown 9% in the same shares as the named views; in the named column of Table 65c the gap is exactly 2.92 points."
        ),
        make_heading3("9.22.3 Sensitivity to simulation priors, computational consciousness and rendering limits"),
        make_para(
            "Because Bostrom’s demographic argument can motivate much higher simulation priors than 4% while biological barriers to digital consciousness or strict quantum-rendering limits can drive the posterior below 2%, Table 65d and Figure 6 test eight explicit scenarios across the simulation assumptions."
        ),
        make_caption_title("TABLE  65d     /     Sensitivity of Q1, Q2 and Q3 to simulation assumptions"),
        make_table(
            ["Scenario", "Sim %", "Nat %", "Q1 %", "Q2 %", "Q3 (excl.)", "Q3* (incl.)"],
            [
                ["Conservative simulation prior (1%)",      "0.72%",  "43.71%", "40.06%", "39.27%", "42.57%", "43.36%"],
                ["Reference Revision X (4%)",               "2.92%",  "43.13%", "42.96%", "39.76%", "43.09%", "46.30%"],
                ["Moderate simulation prior (10%)",         "7.48%",  "41.92%", "48.98%", "40.76%", "44.18%", "52.40%"],
                ["Bostrom demographic high prior (20%)",    "15.61%", "39.76%", "59.71%", "42.56%", "46.12%", "63.28%"],
                ["Computational functionalism favored",     "4.02%",  "43.73%", "43.68%", "39.26%", "42.55%", "46.97%"],
                ["Strong simulation fit (generous LRs)",    "12.61%", "44.93%", "52.11%", "38.26%", "41.47%", "55.32%"],
                ["Hard biological consciousness barrier",   "1.22%",  "42.21%", "41.87%", "40.52%", "43.92%", "45.26%"],
                ["Strict compute / rendering bottleneck",   "1.74%",  "42.49%", "42.20%", "40.29%", "43.67%", "45.58%"],
            ],
            [3350, 920, 920, 960, 960, 1080, 1113],
        ),
        make_how_to_read(
            "All scenarios keep total physicalist naturalism prior fixed at 0.31 and vary only the simulation split or simulation likelihood ratios. Strong simulation fit sets prior = 0.10, Order = 1.25, Mind = 1.00, Pain = 1.00, Mech = 0.95."
        ),
        make_image_para("rId105", 105, "fig6_simulation_sensitivity.png", new_images[4][3]),
        make_caption_title("Figure 6   /   How simulation prior separates intentional creation (Q1) from ultimate foundation (Q2)"),
        make_how_to_read(
            "As the prior mass assigned to naturalistic simulation inside physicalism rises from 0.5% to 25%, Q1 (copper) crosses 50% near an 11% simulation prior and reaches 59.71% at 20%, while Q2 (navy) stays near 40–43%. The shaded gap represents the probability that our observable universe was intentionally created within an ultimately naturalistic base reality."
        ),
        make_callout(
            "Verdict.",
            "Incorporating naturalistic simulation does not overturn the Revision IX ranking of ultimate worldviews—naturalism still leads at 43.13% and an ultimate intelligent foundation (Q2) stands at 39.76% (41.75% with the biological split). What it overturns is the assumption that intentional creation of our observable universe and an ultimate divine ground are the same question. Under strong Bostromian demographic priors or generous simulation likelihoods, Q1 crosses 50% even while Q2 remains a minority hypothesis."
        ),
        make_para(
            "Run python simulation_model.py and python rev10_figures.py in the Revision X replication directory to reproduce Tables 65b–65d, Figures 1b, 1c, 1e, 5 and 6, outputs/rev10_branches.csv and outputs/rev10_summary.json.",
            lead_bold="Replication. ",
        ),
        make_heading2("9.23 Shannon log-odds bit-ledger and the 2D trade-off frontier", page_break=True),
        make_para(
            "Bayesian percentages are transparent, but percentages have two well-known perceptual flaws. First, they compress large odds ratios near the tails: the gap between 1.25% and 0.60% looks smaller than the gap between 44% and 42%, even though the first is more than a two-to-one shift while the second is near noise. Second, displaying only final posteriors hides how much of a worldview’s standing comes from its starting prior versus its fit to the public evidence."
        ),
        make_para(
            "Following the Turing–Good–Jaynes measurement of evidence in additive bits (Good 1950; Jaynes 2003) and drawing conceptual inspiration from Minimum Description Length (Solomonoff 1964; Rissanen 1978; Grünwald 2007; Li and Vitányi 2008), we can express the exact Bayesian ledger of Table 65b on an additive bit scale where one bit equals a two-to-one odds ratio and 3.32 bits equal ten-to-one. Up to a shared normalization constant (−log₂ Z), each hypothesis’s total Shannon–Bayes bit cost is L_total(H) = L_prior(H) + L_surp(E | H), where L_prior = −log₂(π_H) and L_surp = −log₂(L_H) relative to unsimulated physicalism (0.00 bits). Crucially, L_prior here is an exact Shannon log-odds transformation of the stipulated priors in Table 65b rather than an independent Kolmogorov program length; its value lies in making the trade-off between prior weight and evidential fit visually transparent. The whole ledger is a transform of the same priors and likelihoods, so it adds no evidence of its own: every bit total below follows from Table 65b, and the bit ranking matches that table’s posterior ranking."
        ),
        make_heading3("9.23.1 Upfront ontology and retroactive auxiliary hypotheses"),
        make_para(
            "Philosophers of science have long noted that not all theoretical complexity is equal. Richard Swinburne (1997, 2004) argues that classical theism pays a very small upfront ontological price because an unlimited mind requires fewer arbitrary numerical constants than a physical universe. Imre Lakatos (1978), by contrast, warned that a research program becomes degenerating when it survives awkward observations only by accumulating post-hoc auxiliary hypotheses. To make both pressures visible at once, Table 65e pairs the exact Shannon–Bayes bit-ledger (L_prior, L_surp, L_total and ΔL from the leader) with a plain list of the main auxiliary hypotheses each worldview adds after confronting the public evidence. Earlier revisions also gave each worldview a numerical Patch Debt score. No written rule produced those numbers, so a reader could not reproduce them, and the score has been removed. The list is descriptive and enters no calculation."
        ),
        make_caption_title("TABLE  65e     /     The bit-ledger and main auxiliary hypotheses of worldviews"),
        make_table(
            ["Worldview / Tradition", "L_prior", "L_surp", "L_total", "ΔL (bits)", "Main auxiliary hypotheses required"],
            [
                ["Unsimulated physicalism", "1.89", "0.00",  "1.89", "0.00", "Brute constants/initial entropy; identity or emergence for qualia"],
                ["Perfect theism (all)",    "1.84", "+0.71", "2.54", "0.65", "Theodicies for animal/human suffering + hiddenness defenses"],
                ["Russellian naturalism",   "3.84", "−0.43", "3.40", "1.51", "Intrinsic phenomenal properties + combination problem"],
                ["Limited cosmic mind",     "3.84", "−0.17", "3.67", "1.78", "Post-hoc tuning of power/goodness limits to match world"],
                ["Deism",                   "3.84", "−0.15", "3.68", "1.80", "Arbitrary creator indifference / non-intervention boundary"],
                ["Idealism incl. Advaita",  "4.06", "−0.10", "3.96", "2.07", "Local brain-damage dependence of consciousness"],
                ["Naturalistic simulation", "4.64", "+0.60", "5.24", "3.35", "Base fine-tuning + substrate independence + lazy-rendering hiding"],
                ["Traditional Buddhism",    "5.64", "+0.10", "5.74", "3.85", "Causal continuity without verified cross-life memory mechanism"],
                ["Judaism (together)",      "4.90", "+1.05", "5.95", "4.06", "Perfect-theism patches + Exodus/conquest archaeological gap"],
                ["Axiarchism",              "5.64", "+0.48", "6.12", "4.23", "Creative efficacy of abstract value + severe suffering tension"],
                ["Nicene Christianity",     "5.80", "+0.67", "6.47", "4.58", "Perfect-theism patches + Trinity/incarnation + textual harmonization"],
                ["Islam",                   "4.90", "+1.62", "6.51", "4.62", "Perfect-theism patches + Q 4:157 crucifixion tension"],
                ["Theistic Vedānta",        "5.48", "+1.03", "6.51", "4.62", "Perfect-theism patches + avatāra history + continuity"],
                ["Jainism",                 "6.64", "+0.18", "6.83", "4.94", "Surviving-subject continuity + traditional cosmology"],
            ],
            [2050, 680, 680, 680, 720, 4493],
        ),
        make_how_to_read(
            "L_prior = −log₂(prior), L_surp = −log₂(average family likelihood ratio), L_total = L_prior + L_surp, and ΔL = L_total − 1.89 (1 bit = 2:1 odds). Negative L_surp denotes net predictive compression relative to unsimulated physicalism. The last column is descriptive and enters no calculation. Full output is written by mdl_model.py to outputs/mdl_ledger.csv."
        ),
        make_heading3("9.23.2 The 2D Epistemic Pareto Frontier"),
        make_para(
            "Because reasonable philosophers disagree about how much weight to place on upfront simplicity versus predictive fit, Figure 7 plots the ten mutually exclusive top-level metaphysical families directly on two axes—Upfront Complexity Cost (L_prior) versus Predictive Surprise (L_surp). Every marker in Panel A has the same size. A worldview lies on the Epistemic Pareto Frontier if no rival is simultaneously simpler upfront and less surprised by the evidence."
        ),
        make_image_para("rId106", 106, "fig7_pareto_mdl.png", new_images[5][3]),
        make_caption_title("Figure 7   /   The epistemic Pareto frontier and total bit-cost gap"),
        make_how_to_read(
            "Panel A plots the ten mutually exclusive metaphysical families by upfront specification cost (horizontal) and predictive surprise (vertical); diagonal dotted lines mark equal total bit cost (L_prior + L_surp). Only three families (copper) are Pareto-optimal: Perfect theism, Unsimulated physicalism and Russellian naturalism. Panel B ranks major families and revealed traditions by ΔL, the bit gap from the overall compression leader."
        ),
        make_para(
            "Two structural results stand out immediately on the bit scale. First, under the baseline priors, only three of the ten exclusive metaphysical families sit on the 2D trade-off frontier: Perfect theism (1.84 bits upfront, +0.71 bits surprise), Unsimulated physicalism (1.89 bits upfront, 0.00 bits surprise, overall leader), and Russellian naturalism (3.84 bits upfront, −0.43 bits surprise). Readers should note how sensitive this frontier is to small prior shifts: Perfect theism’s frontier edge over Unsimulated physicalism rests on a 0.05-bit prior margin created by splitting 0.04 off physicalism for simulation, and under equal macro-family priors or a combination-problem penalty on Russellian naturalism the frontier membership shifts. Second, the macro bit-gaps calibrate epistemic humility: the entire aggregate contest between Naturalism and a Purposive ultimate foundation is separated by only 0.25 bits (a quarter of a coin flip), No-Q1 versus Q1 by 0.41 bits, and No-Q2 versus Q2 by 0.60 bits—whereas the gap between Perfect theism as a whole and Nicene Christianity is 3.93 bits (roughly 15 to 1)."
        ),
        make_callout(
            "Finding.",
            "Measuring worldviews in bits exposes why the top-level debate remains genuinely close (0.25–0.60 bits across the macro questions) while specific revealed traditions pay 4 to 5 full bits of combined specification and surprise cost. Only unsimulated physicalism, perfect theism and Russellian naturalism sit on the baseline Epistemic Pareto Frontier."
        ),
    ]
    for offset, el in enumerate(sim_ch9_elems):
        body.insert(idx_ch10 + offset, el)

    # --- CHAPTER 10: NEW §10.15 STRUCTURAL FAIRNESS AUDIT & §10.16 PASCAL'S WAGER (AVOIDING DUPLICATE §10.14) ---
    idx_ch11 = find_idx("CHAPTER  11")
    fairness_elems = [
        make_heading2("10.15 Structural fairness audit: testing the monograph’s own framing", page_break=True),
        make_para(
            "A method can apply every rule consistently inside its own framework and still tilt the playing field through the framework itself. To test whether this study’s conclusions are artifacts of its own design choices, this section audits four structural asymmetries that a hostile but fair reviewer could still press against the entire project."
        ),
        make_para(
            "First, the public-evidence filter (§1.1) restricts the ledger to third-person, publicly inspectable evidence. That restriction is principled—an outsider cannot borrow someone else’s private mystical warrant—yet it structurally favors worldviews whose core mechanisms are third-person and repeatable (naturalism) over traditions whose primary warrant is contemplative, relational or first-person. Formally, an individual who possesses a genuinely discriminating private religious or contemplative experience E_priv may update their own posterior by an additional personal likelihood ratio L(E_priv) without contradicting the public ledger; this study measures only what public evidence warrants before private experience enters.",
            lead_bold="1. The public-evidence filter. ",
        ),
        make_para(
            "Second, prior partitioning strongly affects top-level shares. In the baseline model, Naturalism starts at 0.38 (physicalism 0.27, simulation 0.04, Russellian 0.07) while Perfect theism starts at 0.28 and Purposive ultimate views together start at 0.42 (higher than naturalism as a macro-group, though individual perfect theism trails naturalism). To test partition sensitivity without giving Naturalism three separate slots, Table 65f reports three symmetry tests computed by mdl_model.py: an Equal-5-Macro-Families test giving exactly 1/5 of the known 91% mass (18.20%) to each of Naturalism, Perfect theism, Deism/Limited mind, Impersonal non-naturalism (Idealism + Axiarchism) and Eastern non-theistic views; an Equal-9-Families test (which gives Naturalism three sub-slots); and an Equal-3-Macro-Families test.",
            lead_bold="2. Prior-partition symmetry. ",
        ),
        make_caption_title("TABLE  65f     /     Structural fairness audit: prior-partition symmetry tests"),
        make_table(
            ["Prior regime", "Naturalism", "Purposive ult.", "Perfect theism", "Q1 (created)", "Q2 (ult. mind)", "Q3 (excl.)", "Q3* (incl.)"],
            [
                ["Revision X baseline",    "43.13%", "36.18%", "18.92%", "42.96%", "39.76%", "43.09%", "46.30%"],
                ["Equal 5 macro (1/5)",    "20.10%", "33.81%", "11.97%", "38.64%", "37.15%", "56.83%", "58.33%"],
                ["Equal 9 families (1/9)", "32.00%", "30.26%", "6.51%",  "40.98%", "33.26%", "43.96%", "51.68%"],
                ["Equal 3 macro (1/3)",    "33.76%", "25.62%", "13.40%", "30.66%", "28.16%", "37.17%", "39.68%"],
            ],
            [2150, 1020, 1120, 1080, 1020, 1040, 930, 943],
        ),
        make_how_to_read(
            "Equal 5 macro assigns 0.91/5 = 18.20% each to Naturalism, Perfect theism, Deism + Limited mind, Idealism + Axiarchism, and Buddhism + Jainism (eliminating the 3-slots-for-naturalism distortion of Equal-9). Equal 3 macro assigns 0.91/3 = 30.33% each to Naturalism, Purposive ultimate reality and Non-naturalistic impersonal/Eastern views. Computed by mdl_model.py."
        ),
        make_para(
            "Under Equal-5-Macro-Families, Naturalism drops from 43.13% to 20.10% while Purposive ultimate reality stands at 33.81% and Q3 (which includes Eastern finite gods) rises to 56.83%—demonstrating how strongly the choice of macro-family grouping controls the headline numbers. Under Equal-3-Macro, Naturalism stands at 33.76%, Non-naturalistic impersonal/Eastern at 31.62% and Purposive ultimate at 25.62%. In every neutral prior regime, no single complete worldview achieves a majority."
        ),
        make_para(
            "Third, East–West depth parity remains imperfect: Christianity, Islam and naturalism received full multi-brief adjudications, whereas Judaism, Hindu traditions and Buddhism received shorter chapters and Sikhism, Bahá’í and LDS shorter sections still. Shorter coverage tends to pull likelihood ratios toward neutrality (1.0), which can shield a less-studied tradition from detailed historical penalties while also depriving it of its deepest internal philosophical case. Fourth, diffuseness must be distinguished from falsification: generic theism and deism lose modest ground partly because a creator’s intentions are diffuse across many possible worlds, whereas strict literalist historical claims lose sharply because specific assertions collide with public evidence. Keeping those two failure modes distinct prevents rhetorical overstatement in either direction.",
            lead_bold="3–4. Depth parity and diffuseness versus falsification. ",
        ),
        make_callout(
            "Audit conclusion.",
            "Top-level family rankings are genuinely sensitive to how prior families are partitioned: Naturalism leads at 43.13% in the baseline and 33.76% under Equal-3-Macro, while Purposive ultimate reality leads Naturalism (33.81% to 20.10%) under Equal-5-Macro. Intellectual honesty therefore requires holding any single ranking provisionally."
        ),
        make_heading2("10.16 Decision theory, Pascal’s wager and the many-gods objection", page_break=True),
        make_para(
            "Chapter 1 restricted this inquiry to epistemic truth—which worldview the public evidence makes least surprising—rather than practical or prudential value. Yet the most famous mathematical argument in the philosophy of religion, Blaise Pascal’s Wager (Pascal 1670/1995, §418), raises an immediate challenge to any Bayesian synthesis: even if a particular salvific religion receives only a small posterior probability (such as Nicene Christianity at 1.25% or Islam at 1.21%), does an infinite afterlife payoff compel rational belief?"
        ),
        make_heading3("10.16.1 Epistemic probability versus expected utility"),
        make_para(
            "Decision theory separates two distinct questions. Epistemic rationality asks what credence P(H_i | E) is warranted by the evidence. Practical rationality asks which action a maximizes expected utility, E[U(a)] = Σ P(H_i | E) · U(a, H_i). If only two states existed—Christian theism with positive probability p > 0 yielding infinite bliss (+∞) for belief and finite loss for unbelief, versus naturalism yielding finite utility either way—then p · (+∞) = +∞ would dominate every finite alternative regardless of how small p is. Crucially, even if that wager succeeded practically, it would change how one ought to act, not the epistemic probability that the religion is true."
        ),
        make_heading3("10.16.2 The many-gods objection and the simulation wager"),
        make_para(
            "As Alan Hájek (2003) and Jeff Jordan (2006) demonstrate, Pascal’s simple two-row matrix breaks down once the full partition of Chapter 9 is respected. Multiple mutually exclusive traditions offer infinite rewards and warn against rival worship: Nicene Christianity (~1.25%) and Islam (~1.21%) sit at virtually identical posterior probabilities, while a morally serious deity who rewards honest epistemic proportioning over strategic self-interested wagering (a “skeptic-friendly” or generic classical God, ~9.84% for unspecified revelation) penalizes calculated belief adopted against one’s assessment of the evidence. Once two or more incompatible hypotheses assign +∞ to different actions—or assign −∞ to worshipping the wrong deity—expected utility collapses into mathematically undefined ∞ − ∞ indeterminacy (though modern hyperreal or finite-but-vast utility formulations remain an active topic of decision-theoretic debate)."
        ),
        make_para(
            "An identical structure arises in simulation ethics (Greene 2020): a “simulation wager” arguing that we should avoid testing the simulation hypothesis lest programmers terminate our universe depends entirely on unverified assumptions about simulator motives (curious programmers might equally reward discovery). Decision-theoretic wagers therefore cannot rescue a low-probability worldview from the public-evidence ledger, though they legitimately remind readers that existential stakes remain a separate, deeply personal dimension of human choice."
        ),
        make_warning_callout(
            "Reader Note — Speculative Secular Thought Experiment (Roko’s Basilisk).",
            "Content note: this short boxed aside is strictly optional—it is not imperative and does not add evidential weight to the paper’s core argument, and is included simply because the author finds it an interesting decision-theoretic thought experiment. Because it touches on a speculative internet scenario that can feel unsettling to readers sensitive to existential anxiety, feel free to skip this box completely without missing anything essential. In modern secular decision theory, the closest cousin to Pascal’s Wager is Roko’s Basilisk (originating on the LessWrong forum in 2010), which imagines a future superintelligent AI that retroactively punishes simulations of people who knew about it and chose not to help bring it into existence. Crucially, Roko’s Basilisk is not a metaphysical worldview about the origin of reality—it carries no branch in Chapter 9—and it collapses under the exact same symmetry as the Many-Gods Objection: for every hypothetical Basilisk that punishes non-helpers, an equally conceivable “Anti-Basilisk” superintelligence punishes anyone who does help build it, canceling the threatened dominance completely. Even without religion, infinite-threat wagers defeat themselves."
        ),
        make_callout(
            "Finding.",
            "Pascal’s Wager addresses practical action under infinite stakes, not epistemic truth. Inside a multi-tradition probability space where competing exclusive religions hold nearly identical posteriors (~1.2%) alongside a much larger generic-theism share (~9.8%), the Many-Gods Objection renders classical infinite expected-utility dominance mathematically indeterminate."
        ),
    ]
    for offset, el in enumerate(fairness_elems):
        body.insert(idx_ch11 + offset, el)

    # --- CHAPTER 11 UPDATES (SYNC STALE REV IX NUMBERS IN §11.1) ---
    idx_11_nat = find_idx("Naturalism receives 43.9% and perfect theism 18.6%.")
    replace_para_text(
        body[idx_11_nat],
        "Naturalism receives 43.9% and perfect theism 18.6%. The physicalist component alone receives 33.6%.",
        "In the unified Revision X ledger (§9.22), naturalism receives about 43% (about 30% unsimulated physicalism, 3% naturalistic simulation and 10% Russellian naturalism) and perfect theism about 19%, almost the same as in Revision IX before simulation was split off. Across the eight simulation scenarios of §9.22, naturalism stays between about 40% and 45%.",
    )
    idx_11_purp = find_idx("Theism, deism and a limited creator together receive 35.6%.")
    replace_para_text(
        body[idx_11_purp],
        "Theism, deism and a limited creator together receive 35.6%. This purposive family overtakes naturalism in one cell of §9.8.3.",
        "Theism, deism and a limited creator together receive about 36%, about 7 points behind naturalism. By the standard in §3.2.6 this is a slight lead, because reasonable changes to central assumptions reverse it: doubling the theistic prior (Table 45), the cell A = 3, B = 1.5 of §9.8.3, five equal macro-families as starting priors (§10.15, about 34% against 20%) and, in the engine, a suffering factor of 0.70 instead of 0.50 for perfect theism (about 41% against 39%). Other reasonable changes widen it, such as doubling the naturalist prior (Table 45) or a suffering factor of 0.25 (about 50% against 27%).",
    )
    idx_11_nic = find_idx("Nicene Christianity receives 1.23%.")
    replace_para_text(body[idx_11_nic], "Nicene Christianity receives 1.23%.", "Nicene Christianity receives about 1%.")
    idx_11_isl = find_idx("Islam and theistic Vedānta each receive 1.19%.")
    replace_para_text(body[idx_11_isl], "Islam and theistic Vedānta each receive 1.19%.", "Islam and theistic Vedānta each receive about 1%.")
    idx_11_jud = find_idx("Judaism receives 1.76% together")
    replace_para_text(body[idx_11_jud], "Judaism receives 1.76% together, with moderate Judaism at 0.99% and classical Judaism at 0.77%.", "Judaism receives about 2% together, with moderate and classical Judaism about 1% each.")
    idx_11_bud = find_idx("Traditional Buddhism receives 2.03% and Jainism 0.96%.")
    replace_para_text(body[idx_11_bud], "Traditional Buddhism receives 2.03% and Jainism 0.96%.", "Traditional Buddhism receives about 2% and Jainism about 1%.")

    idx_11_4_god = find_idx("Does any god exist? The reference answer is about 42%")
    replace_para_text(
        body[idx_11_4_god],
        "The reference answer is about 42% for at least one and 58% for none. Keeping the named classifications fixed and varying just the unresolved 9% puts the first figure between 38.6% and 47.6%.",
        "The reference answer is about 43% for at least one and 57% for none (§9.22). Keeping the named classifications fixed and varying just the unresolved 9% puts the first figure between about 39% and 48%.",
    )
    replace_para_text(
        body[idx_11_4_god],
        "Perfect theism is a narrower claim at 18.6%.",
        "Perfect theism is a narrower claim at about 19%. Once naturalistic simulation is separated in §9.22, the question splits into three: observable universe intentionally created (Q1: about 43%, or 45% with the biological split), ultimate reality grounded in intelligence (Q2: about 40%, or 42%), and at least one deity (Q3: about 43% excluding simulators, or 46% if simulators count as creator-deities). Under the correlated uncertainty analysis of Appendix I each answer has a wide 10%–90% band, about 15% to 87% for Q1 (Table 86).",
    )

    idx_app_a = find_idx("APPENDIX A")
    ch11_add = [
        make_heading2("11.12 Revision X synthesis: simulated creation and the three ultimate questions"),
        make_para(
            "The tenth revision closes a major conceptual gap in the earlier editions by examining the simulation hypothesis (§4.27) and expanding the visual treatment of cosmic-to-personal rarity (§§4.14–4.15). Two overarching lessons emerge. First, the staggering small numbers of human existence—from vacuum energy (10⁻¹²⁰) and Penrose’s initial-entropy ratio (10⁻¹⁰¹²³) to ten-generation pedigrees (10⁻¹⁴⁸⁹⁹)—belong to distinct reference classes and cannot be collapsed into a single argument; retrospective personal specificity cancels out of the likelihood ratio entirely, while independently specified cosmic preconditions remain live but measure-sensitive."
        ),
        make_para(
            "Second, simulated existence exposes an architectural distinction between local cosmic creation and ultimate metaphysics. Even if decisive evidence tomorrow proved that our observable universe was deliberately programmed, that discovery would resolve Q1 (intentional creation of our universe) while leaving Q2 (whether ultimate base reality has an intelligent foundation) open. Separating Q1 (about 43%), Q2 (about 40%) and Q3 (about 43% excluding simulators, 46% including them) prevents a single percentage from concealing how much of the verdict depends on base-level metaphysics versus local cosmic engineering."
        ),
        make_heading2("11.13 Reasonable disagreement and its limits"),
        make_para(
            "The sensitivity results of this study illustrate one further conclusion, although they cannot prove it. On the question that divides naturalism from a purposive foundation of reality, careful and honest readers can reasonably reach either answer. The two families stand about 7 points apart, and the reasonable changes listed in §11.1 reverse that order: doubling the theistic prior, grouping the starting priors into five equal macro-families, or weighing suffering less heavily. On the bit scale of §9.23 the gap is about a quarter of a bit, where a single bit would merely double the odds. Most of the findings in §11.2 hold whichever answer a reader prefers, so the disagreement is narrower than the labels suggest."
        ),
        make_para(
            "This is not relativism. Naturalism and theism make incompatible claims, so both cannot be true, and a close contest means only that the public evidence separates them weakly. The latitude also stops at that top-level question. Each particular revealed tradition receives about 1% to 2% in the reference distribution (§11.1), and on the bit scale these traditions sit about 4 to 5 bits behind the leading single family, against a quarter of a bit between the two leading families (§9.23, Table 65e). Claims that conflict with the secure findings of §11.2 carry real penalties whichever worldview makes them."
        ),
        make_para(
            "What follows for readers is a matter of practice, and the model does not produce it. When the evidence on the central question is this close, someone who weighs it differently has usually made a different defensible judgment about suffering, starting priors or the nature of a necessary ground (§11.3), and has not simply reasoned badly. That is a reason for each side to hold its view with some humility and to engage the other side’s strongest case, as §11.7 asks of readers in each tradition. The stakes do not change this. Section 10.16 found that wagers on infinite rewards break down once rival traditions are counted, and that even a successful wager would change how a person acts while leaving the evidence where it was."
        ),
        make_para("God bless you all. — Jack Broda"),
    ]
    for offset, el in enumerate(ch11_add):
        body.insert(idx_app_a + offset, el)

    # --- APPENDIX A: ADD PROPOSITIONS 63–66 TO TABLE 67 ---
    idx_t67_title = find_idx("TABLE  67     /     Register of propositions")
    t67 = body[idx_t67_title + 1]
    assert t67.tag == w("tbl")
    new_props = [
        ("63", "Our observable universe is a naturalistic computer simulation (§4.27, §9.22)", "Plausible but disfavored on reference inputs (~2.92%); highly sensitive to Bostromian demographic priors and substrate independence."),
        ("64", "Conscious experience can be instantiated on non-biological digital hardware (§4.27.2)", "Plausible but inconclusive; required for pure digital ancestor simulations, contested by biological naturalism and Russellian monism."),
        ("65", "Current physical observations confirm a discrete-lattice or lazy-rendered simulation (§4.27.3, §4.27.6)", "Disfavored; seamless deep-time cosmological and biological consistency fits unsimulated local laws better, though Planck-scale lattices remain untested."),
        ("66", "Discovering that our universe is simulated would settle whether ultimate reality has an intelligent Creator (§4.27.7, §9.22.2)", "Refuted conceptually; simulation relocates contingency, fine-tuning and origin questions to base reality, separating Q1 from Q2."),
        ("67", "On the baseline MDL bit-scale, only unsimulated physicalism, perfect theism and Russellian naturalism sit on the Epistemic Pareto Frontier (§9.23)", "Established within the baseline inputs; all other seven exclusive metaphysical families are Pareto-dominated on upfront cost versus predictive surprise."),
        ("68", "Naturalism retains a decisive majority once its initial prior advantage is removed (§10.15)", "Refuted; under equal nine-family priors naturalism drops to 32.00% beside purposive ultimate reality at 30.26%, confirming that no worldview commands a neutral-prior majority."),
        ("69", "Quantum wave-function collapse provides clean evidence of observer-driven lazy rendering (§4.27.10)", "Disfavored; environmental decoherence, Bell non-locality and early-universe CMB consistency undermine the video-game occlusion-culling analogy."),
        ("70", "Process panentheism, pantheism, classical Chinese cosmology and African high-god traditions fall outside the Chapter 9 partition (§7.9)", "Refuted; each maps cleanly onto existing branches (Limited cosmic mind, Russellian naturalism/Idealism, Axiarchism, Deism or Generic theism) without double-counting."),
        ("71", "Pascal’s Wager mathematically compels belief in a specific low-probability religion despite the Many-Gods Objection (§10.16)", "Disfavored; competing mutually exclusive infinite-utility claims and a larger generic-theism share create indeterminate ∞ − ∞ decision matrices and do not alter epistemic truth."),
    ]
    for p_idx, (num, prop, verd) in enumerate(new_props):
        tr = ET.SubElement(t67, w("tr"))
        trPr = ET.SubElement(tr, w("trPr"))
        ET.SubElement(trPr, w("cantSplit"))
        shaded = (p_idx % 2 == 1)
        for val, cw in zip((num, prop, verd), (722, 3368, 5213)):
            tc = ET.SubElement(tr, w("tc"))
            tcPr = ET.SubElement(tc, w("tcPr"))
            tcW = ET.SubElement(tcPr, w("tcW"))
            tcW.set(w("type"), "dxa")
            tcW.set(w("w"), str(cw))
            va = ET.SubElement(tcPr, w("vAlign"))
            va.set(w("val"), "center")
            if shaded:
                shd = ET.SubElement(tcPr, w("shd"))
                shd.set(w("fill"), "F3F6F8")
            p = ET.SubElement(tc, w("p"))
            pPr = ET.SubElement(p, w("pPr"))
            ET.SubElement(pPr, w("keepLines"))
            ET.SubElement(pPr, w("widowControl"))
            sp = ET.SubElement(pPr, w("spacing"))
            sp.set(w("before"), "25")
            sp.set(w("after"), "25")
            sp.set(w("line"), "240")
            sp.set(w("lineRule"), "auto")
            p.append(make_run(val, font="Calibri", sz="18", color="202C38", bold=False))

    # --- APPENDIX E: ADD REVISION X & XI SUMMARIES ---
    idx_app_f = find_idx("APPENDIX F")
    body.insert(
        idx_app_f,
        make_para(
            "The tenth revision adds a comprehensive analysis of the simulation hypothesis (§4.27), four multi-panel diagrams illustrating the cosmic-to-personal scale of human existence (§§4.14–4.15, Figures 1b–1e), global metaphysical mapping (§7.9), a revised Bayesian extension splitting physicalist naturalism into unsimulated physicalism and naturalistic simulation (§9.22, Tables 65b–65d, Figures 5–6), an explicit separation of three ultimate probability questions (Q1, Q2 and Q3), a Shannon log-odds bit-ledger and 2D trade-off frontier (§9.23, Table 65e, Figure 7), a Structural Fairness Audit (§10.15, Table 65f), Pascal’s Wager (§10.16), and Appendix I (Worldview Probability Engine). Appendix A adds propositions 63–71, Appendix H.9 documents the replication scripts, and the Bibliography adds thirty-three verified scholarly references.",
            lead_bold="Tenth revision. ",
        ),
    )
    body.insert(
        idx_app_f + 1,
        make_para(
            "The eleventh revision incorporates all nine objective corrections identified by the Round 3 adversarial AI peer-review panel (three AI reviewer personas playing specialist roles, recorded in full with the panel’s independent recalculation in Appendix H.10): renumbering duplicate §§7.8 and 10.14 cleanly to §§7.9, 10.15 and 10.16; removing all raw Markdown asterisks and double-numbering; correcting the 10,000-dot grid of the human-scale figure (now Figure 1d) and ~10³⁰× observable-universe scale; correcting §4.27.8–4.27.10 on Kipping (2020b), solar-mass Margolus–Levitin limits (~10⁸¹ ops/sec), reversible/quantum computing and CMB coarse-graining; reframing §9.23 honestly as a Shannon log-odds ledger; fixing Table 85’s subset memberships; adding the Equal-5-Macro-Families fairness test and realistic correlated 100,000-run Monte Carlo (ρ = 0.55); and synchronizing Chapter 11, Mills et al. (2025) and the Table of Contents. Chapter 11 also gained §11.13, on reasonable disagreement and its limits. Section 8.12.5 now reads the passages that §8.12.2 judges in their historical, literary and audience context for all nine traditions, admired and troubling alike. That reading raises the illustrative Confucian moral total from 17 to 18 and changes no number in Chapter 9.",
            lead_bold="Eleventh revision. ",
        ),
    )

    # --- APPENDIX H: ADD H.9 AND APPENDIX I (WORLDVIEW PROBABILITY ENGINE) ---
    idx_refs = find_idx("REFERENCES")
    h9_elems = [
        make_heading2("H.9 Simulation hypothesis, MDL bit-scale, fairness audit and Revision X replication"),
        make_para(
            "Revision X introduces seven self-contained Python scripts in the Revision X replication directory: simulation_model.py, mdl_model.py, engine_analysis.py, rev10_figures.py, fig1d_human_scale.py, fig7_pareto_mdl.py and quantum_benchmark.py, plus the interactive 8-tab browser application engine/index.html (built by engine/build_engine.py) and the interactive Visual Atlas atlas/index.html (built by atlas/build_atlas.py). Note on earlier Revision IX scripts: the four scripts cited in earlier sections (model.py, biology.py, deity.py and joint.py) and the CSV files they wrote were never published. simulation_model.py reproduces the Revision IX baseline figures given in the next sentence. Revision XII adds rev9_reproduce.py, which rebuilds the printed results of the deity, biology and joint grids (§§9.13, 9.14 and 9.20), every row of Table 45 and the §4.14 existence checks from the published inputs; all match the text (§9.24.5). Revision XII also adds robustness_model.py for the tests of §9.24. Running python simulation_model.py verifies exact reproduction of Revision IX’s baseline (U = 0.9213822, Naturalism = 43.90%, Perfect theism = 18.62%, Any deity = 42.39%, biological central split = 44.27%), evaluates the 23-branch Revision X partition and all eight sensitivity scenarios, and writes outputs/rev10_branches.csv and outputs/rev10_summary.json. Running python mdl_model.py computes the exact Shannon–Bayes bit-ledger, the 2D Epistemic Pareto Frontier and the Equal-9-Families, Equal-5-Macro-Families and Equal-3-Macro-Families fairness tests (§§9.23, 10.15). Running python engine_analysis.py extracts all 71 Appendix A propositions to engine/propositions.json, evaluates the Nine-Level Proposition Ladder, runs the 100,000-draw Monte Carlo simulation and generates Figure 8. Running python fig1d_human_scale.py generates Figure 1d, and running python quantum_benchmark.py reproduces the optional bonus demonstration in Appendix I.4 (Table 88 and Figure 9)."
        ),
        make_para(
            "Running python rev10_figures.py, python fig7_pareto_mdl.py and python engine_analysis.py generates all seven 300-DPI figures added in Revision X: fig1b_existence_cascade.png (Figure 1b), fig1c_pedigree_collapse.png (Figure 1c), fig1e_many_sites_and_targets.png (Figure 1e), fig5_three_questions.png (Figure 5), fig6_simulation_sensitivity.png (Figure 6), fig7_pareto_mdl.png (Figure 7) and fig8_monte_carlo_and_ladder.png (Figure 8). All twenty-one bibliographic entries added in Revision X were verified against primary publication records."
        ),
        make_heading2("H.10 Round 3 hostile peer review: full panel critique, recalculation and Revision XI response"),
        make_para(
            "After Revision X was compiled, it was subjected to a Round 3 adversarial AI peer-review panel—three AI reviewer personas prompted to play hostile-but-fair specialist roles rather than three human referees (Reviewer 1 persona: analytic philosopher of religion and Bayesian epistemologist; Reviewer 2 persona: theoretical physicist and evolutionary biologist; Reviewer 3 persona: historian of ancient Christianity, early Islam and comparative global religions)—auditing both the compiled PDF and the Python replication code. Table 83 records every major critique and the Revision XI disposition; Table 84 preserves the AI panel’s independent recalculation alongside the baseline."
        ),
        make_caption_title("TABLE  83     /     Point-by-point response to the Round 3 adversarial AI peer-review panel"),
        make_table(
            ["Panel critique", "Disposition in Revision XI", "Where"],
            [
                ["Duplicate §§7.8 and 10.14; 9 raw Markdown asterisks; double-numbered Q1/Q2 labels; missing Figure 1d (then numbered 1e) on p. 3", "Accepted in full. Renumbered to §§7.9, 10.15 and 10.16; stripped all raw asterisks; cleaned labels; automated audit now blocks regressions.", "p. 3, §§4.27, 7.9, 9.22, 10.15–16"],
                ["Figure 1d (then numbered 1e) Panel A2 plotted 50×50 (2,500) dots for 1 in 10,000; Panel A3 off by 10⁵ (10³⁵× vs ~10³⁰×)", "Accepted in full. Upgraded Panel A2 to a true 100×100 (10,000-dot) grid and corrected Panel A3 to ~10³⁰× the observable universe.", "§4.14.8, Fig. 1d"],
                ["§4.27.8–4.27.10 misstated Kipping (2020b), solar-mass Margolus–Levitin (~10⁸¹ ops/sec vs planetary 10³³–10⁴²), reversible compute and CMB coarse-graining", "Accepted in full. Rewrote §§4.27.8–4.27.10 with exact Kipping nulliparous-stack framing, ~10⁸¹ vs 10³³–10⁴² distinction, unitary/reversible compute and CMB caveat.", "§§4.27.8–4.27.10"],
                ["§9.23 presented −log₂(π) as independent Kolmogorov/MDL complexity and hid Perfect theism’s 0.05-bit frontier sensitivity", "Accepted in full. Reframed §9.23 honestly as a Shannon log-odds representation of Table 65b, noted Patch Debt is qualitative, and disclosed the 0.05-bit frontier margin.", "§9.23"],
                ["Table 85 misclassified Russellian naturalism, Buddhism and Jainism inside Level 1 and omitted Russellian naturalism from Mind-fundamental", "Accepted in full. Removed contingent/non-ground views from non-brute ground, added Russellian naturalism to Proposition 1, and reframed Table 85 as overlapping propositions.", "App. I, Table 85"],
                ["Equal-9-Families gave Naturalism 3 full slots (30.33%) vs 1 slot for Perfect theism; prose misstated 0.38 vs 0.42 prior direction", "Accepted in full. Added Equal-5-Macro-Families (1/5 each) as the clean symmetry test (Naturalism 20.10%, Purposive 33.81%) and corrected the prior-direction prose.", "§10.15, Table 65f"],
                ["Tight independent Monte Carlo manufactured 0.000% tail probability above 95% or below 5%", "Accepted in full. Added realistic correlated wide-uncertainty 100,000-run Monte Carlo (ρ = 0.55, σ = 0.30–0.60) yielding ~2.7%–3.1% >95% tails alongside the tight baseline.", "App. I, Table 86, Fig. 8"],
                ["Stale Revision IX numbers in Chapter 11 (§11.1), missing Mills et al. (2025) in Bibliography, and shifted TOC page numbers", "Accepted in full. Synchronized §11.1, added Mills et al. (2025) to the Bibliography (38 new verified entries), and resynced the Table of Contents.", "p. 2, §11.1, Bib."],
                ["Panel preferred harsher Pain LR (0.25–0.35), 85/15 Q 4:157 weighting, Buddhism Mech = 0.75, and Russellian combination penalty", "Recorded as contested philosophical judgments. Baseline retained for continuity with Revisions VI–X; panel’s full independent recalculation preserved in Table 84.", "App. H.10, Table 84"],
            ],
            [3300, 4400, 1603],
        ),
        make_how_to_read(
            "Nine objective mathematical, physical, structural and bibliographic issues were fixed immediately; contested philosophical likelihood judgments are preserved transparently alongside the baseline in Table 84."
        ),
        make_caption_title("TABLE  84     /     Revision XI baseline versus Round 3 adversarial AI panel independent recalculation"),
        make_table(
            ["Metric / Proposition", "Revision XI Baseline", "Round 3 Panel Consensus", "Main drivers of divergence"],
            [
                ["Q1: Observable universe created", "42.96%", "38% – 46% (~42%)", "Higher simulation (~5–7%) offsets lower perfect theism"],
                ["Q2: Ultimate intelligent foundation", "39.76%", "31% – 39% (~35%)", "Harsher evidential suffering (Pain 0.25–0.35)"],
                ["Q3: At least one deity (excl. sim)", "43.09%", "33% – 41% (~37%)", "Lower perfect theism + Buddhism rebirth Mech penalty"],
                ["Q3*: At least one deity (incl. sim)", "46.30%", "40% – 48% (~44%)", "Higher simulation share partially offsets lower theism"],
                ["Naturalism (all three branches)", "43.13%", "47% – 54% (~50%)", "Stronger historical induction + harsher suffering cost"],
                ["Perfect theism (all 13 branches)", "18.92%", "12% – 17% (~14.5%)", "Evidential suffering penalty (0.25–0.35 vs 0.50)"],
                ["Specific religions (top four)", "Bud. 2.06% / Jud. 1.79% / Nic. 1.25% / Isl. 1.21%", "Nic. 1.1–1.5% / Jud. 1.1–1.4% / Bud. 0.9–1.2% / Isl. 0.5–0.7%", "Buddhism Mech = 0.75; Q 4:157 weighted 85/15 denial"],
            ],
            [2300, 1850, 2150, 3003],
        ),
        make_how_to_read(
            "Preserving the panel’s independent recalculation illustrates that reasonable, disciplined evaluators working from the same public evidence still diverge by 5–10 percentage points on ultimate metaphysics and reverse the ranking among specific religions."
        ),
        make_para(
            "Agreement among AI reviewers is not independent confirmation. The reviewers in this appendix were language models trained on largely overlapping public text and prompted within the same project, so they can share the same blind spots. Where they agree, their agreement counts for less than the same agreement among human specialists working separately. Where they differ, the difference is informative. Under the Round 3 panel the order of the specific religions changed: the baseline ranks traditional Buddhism, Judaism, Nicene Christianity and Islam in that order, while the panel ranks Nicene Christianity and Judaism ahead of traditional Buddhism, with Islam last (Table 84). That change shows how much the ranking of particular religions depends on contestable judgments."
        ),
        make_heading2("Appendix I. The Worldview Probability Engine", page_break=True),
        make_para(
            "To make every assumption in this study independently challengeable by atheists, agnostics and believers alike, Revision X is accompanied by a standalone, zero-dependency interactive software application—the Worldview Probability Engine (engine/index.html)—backed by the exact 23-branch mathematical core of Chapters 4, 9 and 10. Its purpose is not to manufacture false mathematical certainty, but to test whether cumulative public evidence becomes overwhelming for either an intelligent Creator or philosophical naturalism once competing explanations are granted their strongest defensible assumptions."
        ),
        make_heading3("I.1 Nine Overlapping Propositions"),
        make_para(
            "Revision X’s three headline questions (Q1, Q2 and Q3 in §9.22) can be unpacked into nine overlapping metaphysical propositions—from whether consciousness is fundamental down to whether a specific revealed religion is true. Table 85 reports the exact comparative-scale share for each proposition under both the Revision X reference model and the Equal-9-Families test (note that these propositions overlap and are not strictly nested)."
        ),
        make_caption_title("TABLE  85     /     Nine Overlapping Propositions (Revision X vs. Equal-9-Families)"),
        make_table(
            ["#", "Proposition", "Rev. X Ref.", "Equal-9 Audit"],
            [
                ["1", "Mind or consciousness is fundamental (incl. Russellian naturalism)", "58.99%", "61.51%"],
                ["2", "A necessary, value-based or mental non-brute ground exists", "49.27%", "54.13%"],
                ["3", "Non-naturalistic mind is fundamental to ultimate reality", "47.53%", "45.74%"],
                ["4", "Our observable universe was intentionally created (Q1)", "42.96%", "40.98%"],
                ["5", "At least one deity exists (Q3 excl. / Q3* incl. simulator)", "43.09% / 46.30%", "43.96% / 51.68%"],
                ["6", "Ultimate reality has an intelligent Creator foundation (Q2)", "39.76%", "33.26%"],
                ["7", "An omnipotent, omniscient, perfectly good God exists", "20.79%", "7.16%"],
                ["8", "God sent specific propositional revelation (excl. vindication only)", "8.01%", "2.76%"],
                ["9", "A particular major religion is true (Nicene / Islam / Jud. / Bud.)", "1.37% (Nicene)", "0.47% (Nicene)"],
            ],
            [600, 5700, 1500, 1503],
        ),
        make_how_to_read(
            "All values use proportional residual allocation (named posterior divided by 0.91). Propositions overlap and are not strictly nested: Proposition 1 includes Russellian naturalism; Proposition 2 excludes contingent physicalism, Russellian naturalism, Buddhism and Jainism; Proposition 4 (Q1) includes naturalistic simulation while Proposition 6 (Q2) excludes it. Computed by engine_analysis.py."
        ),
        make_heading3("I.2 100,000-Run Monte Carlo Uncertainty (Independent vs. Correlated) and Flip Thresholds"),
        make_para(
            "Single point estimates can mislead readers into mistaking illustrative precision for objective measurement. The Worldview Probability Engine therefore runs two 100,000-draw Monte Carlo analyses (engine_analysis.py): (a) a tight independent perturbation around the Revision X baseline (σ = 0.18–0.35), which keeps Q1–Q3 inside a narrow 30%–63% middle band with 0.000% tail mass, and (b) a realistic correlated wide-uncertainty model (cross-parameter correlation ρ = 0.55, σ = 0.30–0.60, h ~ Uniform(0, 1)), capturing the real-world fact that worldview priors and likelihood judgments correlate across thinkers. Table 86 reports the correlated wide Monte Carlo alongside exact additional independent Bayes factors required from the baseline to reach 50%, 95%, 99% or <5%."
        ),
        make_caption_title("TABLE  86     /     100,000-run correlated Monte Carlo (ρ = 0.55) and adversarial flip thresholds"),
        make_table(
            ["Question", "MC Median", "10%–90% Band", "P(>50%)", "P(>95%) / P(<5%)", "BF to 50% / 95% / 99%", "BF against → <5%"],
            [
                ["Q1: Universe created",       "45.76%", "[15.19%, 86.50%]", "45.18%", "2.89% / 0.46%",  "1.33× / 25.2× / 131.4×", "14.3×"],
                ["Q2: Ultimate Creator",       "42.26%", "[10.50%, 85.63%]", "41.98%", "2.66% / 2.90%",  "1.52× / 28.8× / 150.0×", "12.5×"],
                ["Q3: Any deity (excl. sim)",  "45.45%", "[15.42%, 86.42%]", "44.91%", "2.88% / 0.00%",  "1.32× / 25.1× / 130.7×", "14.4×"],
                ["Q3*: Any deity (incl. sim)", "48.96%", "[20.10%, 87.29%]", "48.74%", "3.12% / 0.00%",  "1.16× / 22.0× / 114.8×", "16.4×"],
                ["Perfect theism (named)",     "20.24%", "[2.63%, 59.82%]",  "17.15%", "0.00% / 18.09%", "—",                      "—"],
                ["Naturalistic simulation",    "1.90%",  "[0.32%, 6.54%]",   "0.00%",  "0.00% / 83.15%", "—",                      "—"],
            ],
            [2050, 880, 1450, 820, 1280, 1780, 1043],
        ),
        make_how_to_read(
            "Under realistic cross-parameter correlation (ρ = 0.55) and wider expert uncertainty, the 10%–90% credible band widens substantially (~15%–87% for Q1) and ~2.7%–3.1% of extreme correlated combinations exceed 95% (while tight independent draws yield 0.000% above 95%)."
        ),
        make_image_para("rId107", 107, "fig8_monte_carlo_and_ladder.png", new_images[6][3]),
        make_caption_title("Figure 8   /   The Nine-Level Proposition Ladder and 100,000-run correlated Monte Carlo uncertainty"),
        make_how_to_read(
            "Panel A compares all nine proposition levels under the Revision X reference model (teal) and the Equal-9-Families fairness audit (copper). Panel B displays the 100,000-run correlated wide-uncertainty Monte Carlo posterior density distributions (ρ = 0.55) for Q1, Q2 and Q3 (excluding simulators): all three curves span the 50% parity line broadly (10%–90% band ~15%–87% for Q1), with 2.89% of Q1 draws (2.66% Q2; 2.88% Q3) exceeding 95% (whereas the 0.000% extreme-tail result applies strictly to the narrower independent baseline run)."
        ),
        make_heading3("I.3 Software Architecture, Anti-Double-Counting Discipline and Deductive Auditor"),
        make_para(
            "A common pitfall in ambitious worldview calculators is multiplying likelihood ratios across hundreds of individually listed propositions, which inflates correlated evidence into artificial 99.99% certainty. The Worldview Probability Engine (engine/index.html) enforces cluster-capped aggregation: all 71 Appendix A propositions are searchable and inspectable in the Evidence Library, but Bayesian updating operates strictly through conditionally independent parent clusters (Order, Mind, Suffering, Hiddenness, Mechanisms, History and Simulation). Table 87 summarizes its eight interactive modules, including a formal Deductive Logic Auditor evaluating both §11.10 (the Argument from Dependence and Choice) and Kurt Gödel’s machine-verified S5 modal ontological proof (Benzmüller and Woltzenlogel Paleo 2014)."
        ),
        make_caption_title("TABLE  87     /     Architecture of the interactive Worldview Probability Engine (engine/index.html)"),
        make_table(
            ["Tab", "Module", "Interactive Function & Safeguards"],
            [
                ["1", "Dashboard", "Live 9-Level Proposition Ladder, 23-branch posteriors, MDL bit-ledger and real-time 2D Epistemic Pareto Frontier."],
                ["2", "Evidence Library", "Searchable database of all 71 Appendix A propositions mapped to parent clusters to prevent double-counting."],
                ["3", "Cosmic Origins", "Live fine-tuning and multiverse denominator collapse calculator (§4.15.2) plus cosmic rarity benchmarks."],
                ["4", "Origins of Humanity", "15-stage observer cascade, live Poisson saturation P(≥1) = 1 − (1 − p)ᴺ and ancestral pedigree-collapse simulator."],
                ["5", "Consciousness", "Interactive trade-off explorer for Physicalism, Russellian Monism, Idealism and Computational Functionalism."],
                ["6", "Simulation Theory", "Live Bostrom prior, ethical-filter and lazy-rendering sliders driving a real-time Q1 vs. Q2 vs. Q3* divergence plot."],
                ["7", "Monte Carlo & Adversarial", "25,000-run in-browser Monte Carlo histogram, Equal-9-Families toggle, adversarial presets and 50%/95%/99% flip solver."],
                ["8", "Deductive Auditor & Export", "Premise-by-premise formal logic checkers (§11.10 & Gödel’s S5 ontological proof) plus reproducible JSON/CSV export."],
            ],
            [600, 2100, 6603],
        ),
        make_how_to_read(
            "Open engine/index.html directly in any modern web browser (no internet connection or server required) to challenge every assumption in this book and export reproducible JSON or CSV snapshots."
        ),
        make_callout(
            "Engine Verdict.",
            "Across 100,000 tight independent Monte Carlo runs, the public evidence leaves Q1 (44.81% median), Q2 (41.48%) and Q3 (44.71% / 48.06%) squarely in the contested middle—crossing 50% in 26% to 43% of defensible scenarios while reaching dogmatic >95% or <5% certainty in 0.000% of draws. Under realistic cross-parameter correlation (ρ = 0.55), the medians stay in the middle (45.76%, 42.26% and 45.45% / 48.96%), but 42% to 49% of draws cross 50% and about 2.7% to 3.1% exceed 95%. Achieving >95% certainty for creation from the baseline requires an additional independent Bayes factor of 22× to 29×; pushing below 5% requires 12.5× to 16.4× against."
        ),
        make_heading3("I.4 Bonus empirical demonstration (strictly extra): hitting the quantum simulation wall on a home PC"),
        make_callout(
            "Just-for-Fun Extra — Not Part of the Formal Argument.",
            "This closing mini-section is strictly an optional bonus demonstration added out of sheer curiosity. None of its numbers enter the Bayesian ledger in Chapter 9, the Shannon log-odds accounting in §9.23, or the Monte Carlo distributions in Table 86. Readers who want only the formal philosophical and statistical argument can skip §I.4 completely without missing a single premise."
        ),
        make_para(
            "In §4.27.9 we noted that simulating an arbitrary quantum system by storing its full dense statevector on a classical computer runs into an exponential memory wall: representing a general N-qubit state explicitly uses 2ᴺ complex probability amplitudes, doubling every single time you add one more qubit. Rather than leaving that scaling as pure textbook arithmetic, we ran a live dense-statevector benchmark (quantum_benchmark.py) right on the author’s home PC to watch that particular method’s runtime cost arrive in real time."
        ),
        make_para(
            "Experiment 1 (Dense Full-Statevector Scaling): For each system size from N = 4 up to N = 24 qubits, the script allocates a full dense double-precision complex statevector (calculated exact array size 16 × 2ᴺ bytes), initializes a Greenberger–Horne–Zeilinger (GHZ) state (Greenberger, Horne, and Zeilinger 1989), applies a global rotation gate across every pair of entries, and measures the live wall-clock gate time. An important technical clarification: the specific GHZ state used here actually has only two nonzero amplitudes, and specialized stabilizer, sparse or tensor-network simulators can represent GHZ states efficiently without storing all 2ᴺ zeros. What Table 88 illustrates is therefore the memory cost of one standard general-purpose simulation method—dense full-statevector storage, which is required for arbitrary non-Clifford, high-entanglement quantum states—not a universal lower bound on every quantum state or simulation algorithm. Up to 16 qubits, a home PC handles the 1 MB dense vector in 2.2 milliseconds. Adding just 8 more qubits (to N = 24) expands the dense array to 16,777,216 entries (256 MB) and 578 milliseconds for a single gate. Only 6 qubits further (N = 30) fills 16 GB of desktop RAM; N = 50 exhausts a 16-petabyte national supercomputer; at N ≈ 262 qubits the calculated byte count (~1.19 × 10⁸⁰ bytes) crosses the ~10⁸⁰ atoms in the observable universe; and at N ≈ 266 qubits the number of amplitudes itself (~1.19 × 10⁸⁰) crosses 10⁸⁰."
        ),
        make_caption_title("TABLE  88     /     Bonus dense-statevector quantum benchmark on a home PC (quantum_benchmark.py — strictly extra)"),
        make_table(
            ["Qubits (N)", "Dense Vector Entries (2ᴺ)", "Calculated Array Size (16 × 2ᴺ)", "Measured Gate Time", "Physical Scale Comparison"],
            [
                ["4",   "16",            "0.0002 MB", "1.14 ms",   "Trivial (fits in CPU cache)"],
                ["8",   "256",           "0.0039 MB", "0.05 ms",   "Trivial (tiny fraction of 1 KB)"],
                ["12",  "4,096",         "0.0625 MB", "0.20 ms",   "Size of a small text file"],
                ["16",  "65,536",        "1.00 MB",   "2.18 ms",   "One compressed photo"],
                ["18",  "262,144",       "4.00 MB",   "8.72 ms",   "One MP3 song"],
                ["20",  "1,048,576",     "16.00 MB",  "47.28 ms",  "Over 1 million entries"],
                ["22",  "4,194,304",     "64.00 MB",  "138.26 ms", "Noticeable pause per gate"],
                ["24",  "16,777,216",    "256.00 MB", "578.30 ms", "Over half a second for one gate"],
                ["30*", "1.07 × 10⁹",    "16 GB",     "Extrapolated", "Fills a standard home PC"],
                ["50*", "1.13 × 10¹⁵",   "16 PB",     "Extrapolated", "Fills a national supercomputer"],
                ["262*","7.4 × 10⁷⁸",    "1.19 × 10⁸⁰ B", "Extrapolated", "Bytes exceed ~10⁸⁰ observable-universe atoms"],
                ["266*","1.19 × 10⁸⁰",   "1.90 × 10⁸¹ B", "Extrapolated", "Amplitudes themselves exceed 10⁸⁰"],
            ],
            [1150, 1650, 1750, 1400, 3353],
        ),
        make_how_to_read(
            "Array sizes are exact calculated dense-vector allocations (16 × 2ᴺ bytes); gate times for N = 4–24 are live wall-clock measurements from quantum_benchmark.py on the author’s PC; starred rows (30*, 50*, 262*, 266*) are exact extrapolations. Strictly an optional bonus illustration—not entered into Chapter 9."
        ),
        make_math_para([
            "Experiment 2 (2-Qubit Statevector CHSH Bell Test): To illustrate quantum non-locality directly from linear algebra, quantum_benchmark.py constructs the entangled 2-qubit Bell state |Φ⁺⟩ = (|00⟩ + |11⟩)/√2, rotates it explicitly using the 4 × 4 tensor-product unitary matrix ",
            [("sub", "R", "y"), "(−", ("sub", "θ", "A"), ") ⊗ ", ("sub", "R", "y"), "(−", ("sub", "θ", "B"), ")"],
            " across the four optimal Clauser–Horne–Shimony–Holt (CHSH) detector angle pairs (Bell 1964; Clauser et al. 1969), computes exact Born probabilities ",
            ["|", ("sub", "ψ", "k"), ("sup", "|", "2")],
            ", and draws 100,000 random measurement shots per angle pair. The live simulation scores S = 2.825—decisively above the local hidden-variable ceiling (S = 2.000) and matching the quantum Tsirelson bound of 2√2 ≈ 2.828 (Tsirelson 1980). Figure 9 displays both results side by side. Notice carefully what this does and does not show about simulation theory: a centralized cosmic simulator with global memory access to both detectors can trivially exceed S = 2.000, so Bell violation does not rule out a simulator using global state sharing (nor a native quantum computer in base reality). What Bell’s theorem rules out is strictly a purely local independent-particle architecture—a local hidden-variable cellular automaton in which separated particles update from pre-agreed local rules alone without non-local state coupling.",
        ]),
        make_image_para("rId109", 109, "fig9_quantum_wall.png", new_images[8][3]),
        make_caption_title("Figure 9   /   Bonus demonstration (extra): dense 2ᴺ statevector scaling and 100,000-shot 2-qubit CHSH Bell test"),
        make_how_to_read(
            "Panel A plots calculated dense-statevector array sizes (16 × 2ᴺ bytes) for the timed N = 4–24 runs (copper dots) along the exact scaling line (teal), reaching desktop RAM (N = 30), supercomputer capacity (N = 50), 10⁸⁰ bytes (N ≈ 262) and 10⁸⁰ amplitudes (N ≈ 266); because the demo’s GHZ state has only two nonzero amplitudes, this reflects one general simulation method rather than a universal lower bound. Panel B shows the 100,000-shot 2-qubit statevector CHSH Bell test (S = 2.825), exceeding the local hidden-variable ceiling (2.000) and matching Tsirelson’s quantum bound (2√2 ≈ 2.828). Strictly an extra illustration."
        ),
    ]
    for offset, el in enumerate(h9_elems):
        body.insert(idx_refs + offset, el)

    # --- BIBLIOGRAPHY: INSERT 40 VERIFIED ENTRIES IN ALPHABETICAL ORDER ---
    new_bib_entries = [
        "Beane, Silas R., Zohreh Davoudi, and Martin J. Savage. 2014. “Constraints on the Universe as a Numerical Simulation.” European Physical Journal A 50 (9): 148.",
        "Bekenstein, Jacob D. 1981. “Universal Upper Bound on the Entropy-to-Energy Ratio for Bounded Systems.” Physical Review D 23 (2): 287–298.",
        "Bell, John S. 1964. “On the Einstein Podolsky Rosen Paradox.” Physics Physique Fizika 1 (3): 195–200.",
        "Benzmüller, Christoph, and Bruno Woltzenlogel Paleo. 2014. “Automating Gödel’s Ontological Proof of God’s Existence with Higher-Order Automated Theorem Provers.” In ECAI 2014: 21st European Conference on Artificial Intelligence, edited by Torsten Schaub, Gerhard Friedrich, and Barry O’Sullivan, 93–98. Amsterdam: IOS Press.",
        "Bostrom, Nick. 2002. Anthropic Bias: Observation Selection Effects in Science and Philosophy. New York: Routledge.",
        "Bostrom, Nick. 2003. “Are You Living in a Computer Simulation?” Philosophical Quarterly 53 (211): 243–255.",
        "Campbell, Tom, Houman Owhadi, Joe Sauvageau, and David Watkinson. 2017. “On Testing the Simulation Theory.” International Journal of Quantum Foundations 3 (3): 78–99.",
        "Chalmers, David J. 2022. Reality+: Virtual Worlds and the Problems of Philosophy. New York: W. W. Norton & Company.",
        "Clauser, John F., Michael A. Horne, Abner Shimony, and Richard A. Holt. 1969. “Proposed Experiment to Test Local Hidden-Variable Theories.” Physical Review Letters 23 (15): 880–884.",
        "Descartes, René. 1641/1996. Meditations on First Philosophy. Translated and edited by John Cottingham. Revised ed. Cambridge: Cambridge University Press.",
        "Good, I. J. 1950. Probability and the Weighing of Evidence. London: Charles Griffin.",
        "Greenberger, Daniel M., Michael A. Horne, and Anton Zeilinger. 1989. “Going Beyond Bell’s Theorem.” In Bell’s Theorem, Quantum Theory and Conceptions of the Universe, edited by Menas Kafatos, 69–72. Dordrecht: Kluwer.",
        "Greene, Preston. 2020. “The Termination Risks of Simulation Science.” Erkenntnis 85 (2): 489–509.",
        "Grünwald, Peter D. 2007. The Minimum Description Length Principle. Cambridge, MA: MIT Press.",
        "Hájek, Alan. 2003. “Waging War on Pascal’s Wager.” Philosophical Review 112 (1): 27–56.",
        "Hartshorne, Charles. 1948. The Divine Relativity: A Social Conception of God. New Haven: Yale University Press.",
        "Idowu, E. Bolaji. 1962. Olódùmarè: God in Yoruba Belief. London: Longmans.",
        "Jaynes, E. T. 2003. Probability Theory: The Logic of Science. Edited by G. Larry Bretthorst. Cambridge: Cambridge University Press.",
        "Jordan, Jeff. 2006. Pascal’s Wager: Pragmatic Arguments and Belief in God. Oxford: Clarendon Press.",
        "Kallosh, Renata, and Andrei Linde. 2002. “M-theory, Cosmological Constant and Anthropic Principle.” arXiv:hep-th/0208157. Published as Physical Review D 67: 023510 (2003).",
        "Kipping, David. 2020a. “An Objective Bayesian Analysis of Life’s Early Start and Our Late Arrival.” Proceedings of the National Academy of Sciences 117 (22): 11995–12003.",
        "Kipping, David. 2020b. “A Bayesian Approach to the Simulation Argument.” Universe 6 (8): 109.",
        "Lakatos, Imre. 1978. The Methodology of Scientific Research Programmes: Philosophical Papers, Volume 1. Edited by John Worrall and Gregory Currie. Cambridge: Cambridge University Press.",
        "Landauer, Rolf. 1961. “Irreversibility and Heat Generation in the Computing Process.” IBM Journal of Research and Development 5 (3): 183–191.",
        "Li, Ming, and Paul Vitányi. 2008. An Introduction to Kolmogorov Complexity and Its Applications. 3rd ed. New York: Springer.",
        "Margolus, Norman, and Lev B. Levitin. 1998. “The Maximum Speed of Dynamical Evolution.” Physica D: Nonlinear Phenomena 120 (1–2): 188–195.",
        "Mills, Daniel B., Jennifer L. Macalady, Adam Frank, and Jason T. Wright. 2025. “A Reassessment of the ‘Hard-Steps’ Model for the Evolution of Intelligent Life.” Science Advances 11 (7): eads5698.",
        "Putnam, Hilary. 1981. Reason, Truth and History. Cambridge: Cambridge University Press.",
        "Rissanen, Jorma. 1978. “Modeling by Shortest Data Description.” Automatica 14 (5): 465–471.",
        "Roko. 2010. “Solutions to the Altruist’s Burden: The Quantum Billionaire Trick.” LessWrong (July 23, 2010; archived forum post introducing the decision-theoretic thought experiment later termed Roko’s Basilisk).",
        "Schwitzgebel, Eric. 2024. The Weirdness of the World. Princeton: Princeton University Press.",
        "Searle, John R. 1980. “Minds, Brains, and Programs.” Behavioral and Brain Sciences 3 (3): 417–424.",
        "Solomonoff, Ray J. 1964. “A Formal Theory of Inductive Inference, Parts I and II.” Information and Control 7 (1–2): 1–22, 224–254.",
        "Spinoza, Baruch. 1677/1985. Ethics. In The Collected Works of Spinoza, Vol. 1, edited and translated by Edwin Curley. Princeton: Princeton University Press.",
        "Swinburne, Richard. 1997. Simplicity as Evidence of Truth. Milwaukee: Marquette University Press.",
        "Tsirelson (Cirel’son), Boris S. 1980. “Quantum Generalizations of Bell’s Inequality.” Letters in Mathematical Physics 4 (2): 93–100.",
        "Wang, Richard J., Samer I. Al-Saffar, Jeffrey Rogers, and Matthew W. Hahn. 2023. “Human Generation Times across the Past 250,000 Years.” Science Advances 9 (1): eabm7047.",
        "Whitehead, Alfred North. 1929/1978. Process and Reality: An Essay in Cosmology. Corrected ed., edited by David Ray Griffin and Donald W. Sherburne. New York: Free Press.",
        "Wiredu, Kwasi. 1998. “Toward Decolonizing African Philosophy and Religion.” African Studies Quarterly 1 (4): 17–46.",
        "Zurek, Wojciech Hubert. 2003. “Decoherence, Einselection, and the Quantum Origins of the Classical.” Reviews of Modern Physics 75 (3): 715–775.",
    ]

    idx_bib_start = find_idx("Abbott, B. P., et al.")
    # Find end of alphabetical secondary bibliography (before "Primary and classical sources" or end of body)
    idx_bib_end = len(body) - 1
    for i in range(idx_bib_start, len(body)):
        txt = elem_text(body[i])
        if txt.startswith("Primary ") or txt.startswith("Hume, David. An Enquiry"):
            idx_bib_end = i
            break

    for entry in new_bib_entries:
        key = entry.split(".")[0].lower()
        insert_pos = idx_bib_end
        for i in range(idx_bib_start, idx_bib_end):
            cur = elem_text(body[i]).strip().lower()
            if cur and cur > key:
                insert_pos = i
                break
        body.insert(insert_pos, make_bib_para(entry))
        idx_bib_end += 1

    # --- REVISION XI REVIEW FIXES (FINAL PASS OVER ALL PARAGRAPHS) ---
    apply_rev11_text_fixes(body)

    # --- §6.3.2: THE BURNING OF RIVAL COPIES AND THE RECORD OF VARIATION ---
    add_uthman_burning(body)
    apply_context_moral_revisions(body)
    apply_rev12_fixes(body)
    add_robustness_section(body)
    from divine_profiles import insert_profiles
    insert_profiles(body, make_para)
    from hiddenness_context import insert_hiddenness
    insert_hiddenness(body, make_para, make_heading3, elem_text)
    from source_context import docx_parts as _source_context_parts, add_relationships as _source_context_links
    context_paras, context_links = _source_context_parts(make_para, make_heading2, make_heading3, make_run)
    context_at = find_idx("APPENDIX G")
    for offset, el in enumerate(context_paras):
        body.insert(context_at + offset, el)
    rel_name = "word/_rels/document.xml.rels"
    files[rel_name] = _source_context_links(files[rel_name], context_links)
    body.insert(find_idx('Applying the Job principle changes the argument in two ways.'), make_para('A modern analogy illustrates this limit. Engineers can build and train a language model, understand much about how it works, and still be unable to explain why it produced one particular answer. Even knowing how a system came to exist does not guarantee that we can trace everything that happens within it. If there were a creator with a vastly wider grasp of reality than ours, we would likewise have reason to expect our understanding to be partial. The analogy concerns the limits of understanding, not a likeness between God and a language model. It gives no evidence that a creator exists or that any particular suffering has a good purpose. Partial understanding is not the same as having no grounds for judgment.'))
    body.insert(find_idx("1.3 "), make_para('This book is not an invitation to join or leave a religion, or to adopt a different worldview. Its aim is to help readers understand why others see the same evidence differently and to apply the same standards to their own beliefs that they apply to others. You do not have to change your mind for that exercise to be worthwhile.'))

    # Expand the Chapter 7 comparison without changing any model inputs.
    madhyamaka_at = find_idx("7.6.6 ")
    madhyamaka_exchange = [
        ('Does a world of dependent things need a foundation? ',
         'The dispute is about what counts as a complete explanation, not whether the universe had a first moment. Even an eternal universe could depend on something more basic. But it does not follow, simply because each thing depends on conditions, that the whole order depends on one further thing that exists in its own right. That inference is the point at issue.'),
        ('The Madhyamaka challenge. ',
         'Nāgārjuna links dependent arising to emptiness: things lack an intrinsic nature by which they exist independently (Garfield 1995, ch. 24; Westerhoff 2009, ch. 2). This does not deny ordinary causes. A seed, soil and rain still explain why a plant grows. It denies that such explanations must end in something that explains other things by possessing the very independence denied to everything else. Emptiness is not that final thing under another name.'),
        ('The reply from contingency. ',
         'The defender of a necessary foundation can grant every ordinary explanation and still ask why any such order exists. Explaining this plant by those conditions answers a different question from why there is a world with those conditions at all. But the defender owes a further argument: why does answering the larger question require an independently existing ground, rather than a different kind of explanation? Even an argument for a necessary ground would not yet show that it is intelligent.'),
        ('What this changes. ',
         'Hold the evidence about order, consciousness and suffering fixed. Would the case for an ultimate ground still seem compelling if dependence by itself did not count in its favor? A reader who accepts the Madhyamaka challenge has reason to withhold that part of the case for a necessary ground, not to discount the rest of the evidence. A reader who rejects it should say why the existence of the whole order calls for an explanation of that kind. Neither answer settles rebirth or karma, and this comparison does not assign a new score.'),
    ]
    for offset, (lead, argument) in enumerate(madhyamaka_exchange):
        body.insert(madhyamaka_at + offset, make_para(argument, lead_bold=lead))

    # --- COHESIVE CHAPTER OPENING ART PLATES (CH. 1–11) & 5 ESSENTIAL DIAGRAMS ---
    for ch_num in range(1, 12):
        ch_label = f"CHAPTER  {ch_num:02d}"
        idx_c = find_idx(ch_label)
        # Insert chapter art plate directly below the chapter's Heading1 title (idx_c + 2)
        rid = f"rId{109 + ch_num}"
        img_name = f"art_ch{ch_num:02d}.png"
        body.insert(idx_c + 2, make_image_para(rid, 109 + ch_num, img_name, os.path.join(FIG_DIR, img_name)))

    # Figure 0 (Ch. 3, §3.2): Cluster-Capped Bayesian Updating Flow
    idx_32 = find_idx("3.2 ")
    fig0_elems = [
        make_image_para("rId121", 121, "fig0_bayesian_flow.png", os.path.join(FIG_DIR, "fig0_bayesian_flow.png")),
        make_caption_title("Figure 0   /   How the book weighs worldviews: cluster-capped Bayesian updating"),
        make_how_to_read(
            "Starting priors across 23 mutually exclusive branches are updated strictly through six conditionally independent evidence clusters—preventing double-counting across the 71 documented Appendix A propositions—before stress-testing via Equal-5 priors (§10.15) and 100,000 Monte Carlo runs."
        ),
    ]
    for off, el in enumerate(fig0_elems):
        body.insert(idx_32 + 2 + off, el)

    # Figure 1f (Ch. 5): Early Christian Source Timeline & Nested C0–C4 Tree
    idx_52 = find_idx("5.2 ")
    fig1f_elems = [
        make_image_para("rId122", 122, "fig1f_christian_timeline.png", os.path.join(FIG_DIR, "fig1f_christian_timeline.png")),
        make_caption_title("Figure 1f   /   Early Christian written attestation window and nested C0–C4 sub-branches"),
        make_how_to_read(
            "Panel A maps the approximate dates of the earliest Christian written witnesses from the crucifixion (~30–33 CE) through the 1 Corinthians 15 creed, Paul’s letters, and the four Gospels. Panel B shows how Christianity’s 3.36% starting prior is partitioned across five nested sub-branches (C0–C4), explaining why Nicene Christianity (C2–C4 combined) carries a 1.79% starting prior."
        ),
    ]
    for off, el in enumerate(fig1f_elems):
        body.insert(idx_52 + off, el)

    # Figure 1g (Ch. 6, §6.3.2): Early Qur'anic Transmission & Manuscript Timeline
    idx_632_uth = find_idx("Bukhārī 4987")
    fig1g_elems = [
        make_image_para("rId123", 123, "fig1g_quran_timeline.png", os.path.join(FIG_DIR, "fig1g_quran_timeline.png")),
        make_caption_title("Figure 1g   /   Early Qur’anic transmission, ʿUthmānic standardization and surviving manuscripts"),
        make_how_to_read(
            "Maps the progression from oral proclamation (610–632 CE) and early Companion codices through the ~650 CE ʿUthmānic standardization bottleneck (shaded copper) to the Birmingham, Sana’a, Tübingen and Topkapı manuscripts, illustrating what standardization preserves and what earlier variation it conceals (§6.3.2)."
        ),
    ]
    for off, el in enumerate(fig1g_elems):
        body.insert(idx_632_uth + 1 + off, el)

    # Figure 1h (Ch. 8, §8.12.3): Moral Rubric Profiles Across Nine Traditions
    idx_t40_htr = find_idx("All columns reward higher scores.")
    fig1h_elems = [
        make_image_para("rId124", 124, "fig1h_moral_profiles.png", os.path.join(FIG_DIR, "fig1h_moral_profiles.png")),
        make_caption_title("Figure 1h   /   Illustrative moral rubric totals across nine traditions (Table 40 visualized)"),
        make_how_to_read(
            "Visualizes the 8-criterion textual rubric totals from Table 40 (max 24; not entered as a multiplier in Chapter 9). As §8.12.4 and §8.12.5 show, small shifts in criterion weights or historical-contextual reading reverse several rankings."
        ),
    ]
    for off, el in enumerate(fig1h_elems):
        body.insert(idx_t40_htr + 1 + off, el)

    # Figure 7b (Ch. 10, §10.15): The Five-Family Ranking Reversal at a Glance
    idx_t65f = find_idx("TABLE  65f")
    fig7b_elems = [
        make_image_para("rId125", 125, "fig7b_five_family_flip.png", os.path.join(FIG_DIR, "fig7b_five_family_flip.png")),
        make_caption_title("Figure 7b   /   The Structural Fairness Audit: how grouping starting priors flips who leads"),
        make_how_to_read(
            "Compares Naturalism (navy) against Purposive Ultimate Reality (copper) across four prior groupings from Table 65f. Under Equal-5-Macro-Families, Naturalism drops from 43.1% to 20.1% while Purposive Ultimate Reality overtakes it at 33.8% (+13.7 points)—demonstrating visually that how starting priors are grouped can reverse the headline winner."
        ),
    ]
    for off, el in enumerate(fig7b_elems):
        body.insert(idx_t65f + 3 + off, el)

    # --- AUTOMATIC CONTENTS (TOC FIELD BUILT FROM THE HEADINGS) ---
    make_contents_automatic(body)
    files["word/styles.xml"] = add_contents_styles(files["word/styles.xml"])
    files["word/settings.xml"] = add_update_fields_setting(files["word/settings.xml"])

    # 3. Serialize word/document.xml and write Weighing_Worldviews_X.docx
    files["word/document.xml"] = ET.tostring(doc_root, encoding="utf-8", xml_declaration=True)
    with zipfile.ZipFile(OUT_DOCX, "w", compression=zipfile.ZIP_DEFLATED) as zout:
        for name, data in files.items():
            zout.writestr(name, data)

    print("Successfully built:", OUT_DOCX)
    print("File size:", os.path.getsize(OUT_DOCX), "bytes")


if __name__ == "__main__":
    build()
