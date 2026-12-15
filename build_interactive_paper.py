"""
Builds the Unified Interactive HTML Edition of Weighing Worldviews (Revision X):
  Weighing_Worldviews_X_Interactive.html

Converts the entire 135,320-word Weighing_Worldviews_X.docx (all 11 chapters,
8+1 appendices, 91 tables, 12 embedded 300-DPI figures, equations, callout boxes,
and bibliography) into a single, 100% self-contained, offline-ready digital monograph
featuring:
  - Collapsible Chapter/Section Table of Contents sidebar
  - Instant full-text search across the entire 135k-word monograph
  - Academic Light / Warm Sepia / Dark reading themes
  - Live interactive 8-Tab Worldview Probability Engine embedded directly inside
    Appendix I AND accessible as a one-click modal drawer from any chapter!
"""

import base64
import html
import os
import re
import zipfile
import xml.etree.ElementTree as ET

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOCX_PATH = os.path.join(BASE_DIR, "Weighing_Worldviews_X.docx")
ENGINE_HTML_PATH = os.path.join(BASE_DIR, "engine", "index.html")
OUT_HTML = os.path.join(BASE_DIR, "Weighing_Worldviews_X_Interactive.html")

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
M = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"


# Private-use markers for Office Math subscripts/superscripts. They pass through
# html.escape unchanged and become <sub>/<sup> tags once the page is assembled.
SUB_OPEN, SUB_CLOSE, SUP_OPEN, SUP_CLOSE = "\ue000", "\ue001", "\ue002", "\ue003"
MATH_MARKUP = {SUB_OPEN: "<sub>", SUB_CLOSE: "</sub>", SUP_OPEN: "<sup>", SUP_CLOSE: "</sup>"}


def extract_text_with_math(elem):
    """Extract clean text including Office Math (m:t) and runs (w:t)."""
    parts = []

    def walk(node):
        if node.tag in (f"{M}sSub", f"{M}sSup"):
            sub = node.tag == f"{M}sSub"
            base = node.find(f"{M}e")
            script = node.find(f"{M}sub" if sub else f"{M}sup")
            if base is not None:
                walk(base)
            parts.append(SUB_OPEN if sub else SUP_OPEN)
            if script is not None:
                walk(script)
            parts.append(SUB_CLOSE if sub else SUP_CLOSE)
            return
        if node.tag in (f"{W}t", f"{M}t") and node.text:
            parts.append(node.text)
        elif node.tag == f"{W}br":
            parts.append("\n")
        for child in node:
            walk(child)

    walk(elem)
    return "".join(parts)


def build_interactive_html():
    with open(ENGINE_HTML_PATH, encoding="utf-8") as f:
        engine_raw = f.read()
    engine_srcdoc = html.escape(engine_raw, quote=True)
    engine_js_literal = json.dumps(engine_raw).replace("</script>", "<\\/script>")

    def _b64_png(path):
        with open(path, "rb") as fp:
            return "data:image/png;base64," + base64.b64encode(fp.read()).decode("ascii")

    cover_light_b64 = _b64_png(os.path.join(BASE_DIR, "figures", "cover_perfected.png"))
    cover_sepia_b64 = _b64_png(os.path.join(BASE_DIR, "figures", "cover_sepia.png"))
    cover_dark_b64  = _b64_png(os.path.join(BASE_DIR, "figures", "cover_dark.png"))

    with zipfile.ZipFile(DOCX_PATH, "r") as z:
        doc = ET.fromstring(z.read("word/document.xml"))
        rels = ET.fromstring(z.read("word/_rels/document.xml.rels"))
        rid_to_b64 = {}
        for rel in rels:
            if rel.attrib.get("Type", "").endswith("/image"):
                rid = rel.attrib["Id"]
                tgt = "word/" + rel.attrib["Target"]
                if tgt in z.namelist():
                    b64 = base64.b64encode(z.read(tgt)).decode("ascii")
                    rid_to_b64[rid] = f"data:image/png;base64,{b64}"

    body = doc.find(f"{W}body")
    html_blocks = []
    toc_items = []
    sec_counter = 0
    in_cover = True
    engine_embedded_in_app_i = False
    in_word_toc = False
    toc_done = False

    for idx, el in enumerate(body):
        tag = el.tag.split("}")[-1]

        if tag == "p":
            txt = extract_text_with_math(el).strip()
            ps = el.find(f"{W}pPr/{W}pStyle")
            style = ps.attrib.get(f"{W}val", "") if ps is not None else ""
            blip = el.find(f".//{A}blip")

            # Skip the Word Contents list (from "Contents" up to "READING PATHS");
            # the sidebar builds its own table of contents from the headings.
            if txt == "Contents" and not in_word_toc and toc_done is False:
                in_word_toc = True
                continue
            if in_word_toc:
                if txt == "READING PATHS":
                    in_word_toc = False
                    toc_done = True
                else:
                    continue

            if blip is not None:
                rid = blip.attrib.get(f"{R}embed")
                if rid in rid_to_b64:
                    if idx < 10:
                        html_blocks.append(
                            f'<div class="img-wrap cover-themed">'
                            f'<img class="cover-img cov-light" src="{cover_light_b64}" alt="Cover illustration (Light theme)">'
                            f'<img class="cover-img cov-sepia" src="{cover_sepia_b64}" alt="Cover illustration (Warm Sepia theme)">'
                            f'<img class="cover-img cov-dark" src="{cover_dark_b64}" alt="Cover illustration (Dark theme)">'
                            f'</div>'
                        )
                    elif rid in {f"rId{109 + n}" for n in range(1, 12)}:
                        html_blocks.append(f'<div class="img-wrap ch-art-wrap"><img class="ch-art" src="{rid_to_b64[rid]}" alt="Chapter illustration" loading="lazy"></div>')
                    else:
                        html_blocks.append(f'<div class="img-wrap"><img class="fig-img" src="{rid_to_b64[rid]}" alt="Figure" loading="lazy"></div>')
                continue

            if not txt:
                continue

            # Cover elements
            if idx == 0:
                html_blocks.append(f'<div class="cover-author">{html.escape(txt)}</div>')
                continue
            if idx == 1:
                html_blocks.append(f'<h1 class="cover-title">Weighing Worldviews</h1>')
                continue
            if idx == 2:
                html_blocks.append(f'<div class="cover-sub">{html.escape(txt)}</div>')
                continue
            if idx == 4:
                html_blocks.append(f'<div class="cover-rev">{html.escape(txt)}</div>')
                html_blocks.append(
                    '<div class="cover-actions">'
                    '<button class="launch-btn" onclick="openEngineModal()">Launch Live Worldview Probability Engine</button>'
                    '<a class="jump-btn" href="#app-i-engine">Jump to Appendix I (Embedded Engine)</a>'
                    '</div><hr class="cover-rule">'
                )
                continue

            # Headings
            if style == "Heading1":
                sec_counter += 1
                hid = f"sec-{sec_counter}"
                toc_items.append((1, hid, txt))
                html_blocks.append(f'<h1 id="{hid}" class="ch-h1">{html.escape(txt)}</h1>')
                continue

            if style == "Heading2":
                sec_counter += 1
                hid = "app-i-engine" if txt.startswith("Appendix I.") else f"sec-{sec_counter}"
                # Add major Revision X & Chapter headings to TOC
                if any(txt.startswith(p) for p in ("4.14 ", "4.15 ", "4.27 ", "9.12 ", "9.13 ", "9.22 ", "9.23 ", "10.14 ", "11.1 ", "11.10 ", "11.12 ", "11.13 ", "H.9 ", "Appendix I.")):
                    toc_items.append((2, hid, txt))
                html_blocks.append(f'<h2 id="{hid}" class="ch-h2">{html.escape(txt)}</h2>')
                # Embed the live interactive engine right under Appendix I's opening!
                if txt.startswith("Appendix I.") and not engine_embedded_in_app_i:
                    engine_embedded_in_app_i = True
                    html_blocks.append(
                        '<div class="embedded-engine-box">'
                        '<div class="embedded-engine-bar">'
                        '<span><strong>LIVE INTERACTIVE ENGINE</strong> — Adjust any assumption, run 25,000 Monte Carlo draws, explore the 9-level ladder, or audit deductive proofs right inside the paper.</span>'
                        '<button class="launch-btn small" onclick="openEngineModal()">Full-Screen Mode</button>'
                        '</div>'
                        f'<iframe class="engine-frame" srcdoc="{engine_srcdoc}" title="Worldview Probability Engine"></iframe>'
                        '</div>'
                    )
                continue

            if style == "Heading3":
                html_blocks.append(f'<h3 class="ch-h3">{html.escape(txt)}</h3>')
                continue

            # Styled special paragraphs (labels, captions, callouts, yellow warning boxes, bibliography)
            shd = el.find(f"{W}pPr/{W}shd")
            if shd is not None and shd.attrib.get(f"{W}fill") == "EDF3F2":
                html_blocks.append(f'<div class="callout">{html.escape(txt)}</div>')
                continue
            if shd is not None and shd.attrib.get(f"{W}fill") == "FFF8E6":
                html_blocks.append(f'<div class="warning-callout">{html.escape(txt)}</div>')
                continue

            if txt.startswith("TABLE  ") or txt.startswith("Figure "):
                html_blocks.append(f'<div class="cap-title">{html.escape(txt)}</div>')
                continue

            if txt.startswith("How to read this"):
                rest = txt[len("How to read this"):].strip()
                html_blocks.append(f'<div class="how-to-read"><strong>How to read this</strong> — {html.escape(rest)}</div>')
                continue

            if re.match(r"^(CHAPTER\s+\d+|APPENDIX\s+[A-Z]|PRELIMINARIES|REFERENCES|READING PATHS)$", txt):
                html_blocks.append(f'<div class="kicker">{html.escape(txt)}</div>')
                continue

            # Regular paragraph
            html_blocks.append(f'<p>{html.escape(txt)}</p>')

        elif tag == "tbl":
            rows = el.findall(f"{W}tr")
            if not rows:
                continue
            t_html = ['<div class="tbl-scroll"><table>']
            for r_i, tr in enumerate(rows):
                cells = [extract_text_with_math(tc).strip() for tc in tr.findall(f"{W}tc")]
                if r_i == 0:
                    t_html.append("<thead><tr>" + "".join(f"<th>{html.escape(c)}</th>" for c in cells) + "</tr></thead><tbody>")
                else:
                    t_html.append("<tr>" + "".join(f"<td>{html.escape(c)}</td>" for c in cells) + "</tr>")
            t_html.append("</tbody></table></div>")
            html_blocks.append("".join(t_html))

    toc_html = "\n".join(
        f'<a class="toc-l{lvl}" href="#{hid}" onclick="closeSidebarMobile()">{html.escape(lbl)}</a>'
        for lvl, hid, lbl in toc_items
    )
    content_html = "\n".join(html_blocks)
    for marker, tag in MATH_MARKUP.items():
        content_html = content_html.replace(marker, tag)
        toc_html = toc_html.replace(marker, "")

    with open(os.path.join(BASE_DIR, "reader", "studio.js"), encoding="utf-8") as sf:
        studio_js = sf.read()

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Weighing Worldviews (Eleventh Revision) — Unified Interactive Edition</title>
<style>
  :root {{
    --bg: #FCFDFE;
    --paper: #FFFFFF;
    --sidebar: #F4F7FA;
    --navy: #0F2437;
    --teal: #226E6A;
    --teal-bg: #EDF3F2;
    --copper: #9B572E;
    --text: #202C38;
    --muted: #4E6070;
    --border: #D9E2EC;
  }}
  body.theme-sepia {{
    --bg: #F6F1E7; --paper: #FBF7EF; --sidebar: #EFE8DA;
    --text: #2C241B; --muted: #655747; --border: #DDD2C0; --teal-bg: #EAE4D7;
  }}
  body.theme-dark {{
    --bg: #0D1721; --paper: #12202E; --sidebar: #0A131C;
    --navy: #E6EFF7; --teal: #4FB3AC; --teal-bg: #172B3A;
    --copper: #E09866; --text: #D7E2EC; --muted: #8FA3B5; --border: #24384B;
  }}
  * {{ box-sizing: border-box; }}
  html {{ scroll-behavior: smooth; }}
  body {{
    margin: 0; background: var(--bg); color: var(--text);
    font-family: Constantia, Georgia, "Times New Roman", serif;
    line-height: 1.72; font-size: 17px;
  }}
  .topbar {{
    position: fixed; top: 0; left: 0; right: 0; height: 54px; z-index: 100;
    background: #0F2437; color: #fff; border-bottom: 3px solid #B36E3B;
    display: flex; align-items: center; justify-content: space-between;
    padding: 0 16px; gap: 10px; font-family: "Segoe UI", system-ui, sans-serif;
  }}
  .topbar-left {{ display: flex; align-items: center; gap: 10px; }}
  .topbar-title {{ font-weight: 700; font-size: 0.95rem; letter-spacing: 0.3px; }}
  .topbar-right {{ display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }}
  .tb-btn {{
    background: rgba(255,255,255,0.12); color: #fff; border: 1px solid rgba(255,255,255,0.25);
    padding: 5px 10px; border-radius: 6px; font-size: 0.8rem; cursor: pointer;
  }}
  .tb-btn:hover {{ background: #B36E3B; border-color: #B36E3B; }}
  .tb-btn.accent {{ background: #226E6A; border-color: #226E6A; font-weight: 600; }}
  .tb-btn.accent:hover {{ background: #B36E3B; border-color: #B36E3B; }}
  #search-box {{
    padding: 5px 10px; border-radius: 6px; border: 1px solid rgba(255,255,255,0.25);
    background: rgba(255,255,255,0.12); color: #fff; font-size: 0.82rem; width: 190px;
  }}
  #search-box::placeholder {{ color: #C5D3E0; }}
  #search-count {{ font-size: 0.76rem; color: #E8B084; }}

  .layout {{ display: flex; padding-top: 54px; min-height: 100vh; }}
  aside.sidebar {{
    width: 290px; flex-shrink: 0; background: var(--sidebar);
    border-right: 1px solid var(--border); padding: 18px 14px 40px;
    position: fixed; top: 54px; bottom: 0; overflow-y: auto;
    font-family: "Segoe UI", system-ui, sans-serif;
  }}
  aside.sidebar.hidden {{ display: none; }}
  .toc-hdr {{
    font-size: 0.74rem; font-weight: 700; text-transform: uppercase;
    letter-spacing: 0.8px; color: var(--muted); margin: 0 0 10px 6px;
  }}
  aside.sidebar a {{
    display: block; text-decoration: none; color: var(--text);
    padding: 5px 8px; border-radius: 5px; font-size: 0.82rem; line-height: 1.35;
  }}
  aside.sidebar a:hover {{ background: var(--teal-bg); color: var(--teal); }}
  aside.sidebar a.toc-l1 {{ font-weight: 700; margin-top: 6px; color: var(--navy); }}
  aside.sidebar a.toc-l2 {{ padding-left: 18px; color: var(--muted); font-size: 0.79rem; }}

  article.monograph {{
    margin-left: 290px; flex: 1; max-width: 920px;
    background: var(--paper); padding: 48px 56px 90px;
    box-shadow: 0 1px 12px rgba(15,36,55,0.06);
  }}
  article.monograph.wide {{ margin-left: auto; margin-right: auto; }}

  .cover-author {{
    letter-spacing: 4px; font-size: 0.88rem; color: var(--muted);
    font-family: "Segoe UI", sans-serif; margin-bottom: 10px;
  }}
  .cover-title {{ font-size: 2.8rem; margin: 0 0 10px; color: var(--navy); line-height: 1.15; }}
  .cover-sub {{ font-size: 1.18rem; color: var(--muted); margin-bottom: 22px; }}
  .cover-rev {{
    font-family: "Segoe UI", sans-serif; font-weight: 700; letter-spacing: 2px;
    color: var(--copper); font-size: 0.88rem; margin: 16px 0 22px;
  }}
  .cover-actions {{ display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 24px; }}
  .launch-btn {{
    background: #226E6A; color: #fff; border: none; padding: 10px 18px;
    border-radius: 7px; font-family: "Segoe UI", sans-serif; font-weight: 700;
    font-size: 0.9rem; cursor: pointer;
  }}
  .launch-btn:hover {{ background: #B36E3B; }}
  .launch-btn.small {{ padding: 6px 12px; font-size: 0.8rem; }}
  .jump-btn {{
    display: inline-block; padding: 9px 16px; border-radius: 7px;
    border: 1px solid var(--border); color: var(--navy); text-decoration: none;
    font-family: "Segoe UI", sans-serif; font-weight: 600; font-size: 0.88rem;
  }}
  .jump-btn:hover {{ border-color: var(--teal); background: var(--teal-bg); }}
  .cover-rule {{ border: none; border-top: 2px solid var(--border); margin: 28px 0 36px; }}

  .kicker {{
    font-family: "Segoe UI", sans-serif; font-size: 0.78rem; font-weight: 700;
    letter-spacing: 2px; color: var(--copper); margin-top: 48px; text-transform: uppercase;
  }}
  h1.ch-h1 {{
    font-size: 2.05rem; color: var(--navy); margin: 8px 0 20px;
    padding-bottom: 10px; border-bottom: 2px solid var(--border); line-height: 1.2;
  }}
  h2.ch-h2 {{ font-size: 1.48rem; color: var(--navy); margin: 36px 0 12px; line-height: 1.25; }}
  h3.ch-h3 {{ font-size: 1.12rem; color: var(--teal); margin: 24px 0 8px; }}
  p {{ margin: 0 0 14px; }}

  .callout {{
    background: var(--teal-bg); border-left: 4px solid var(--teal);
    padding: 14px 18px; margin: 18px 0 22px; border-radius: 0 6px 6px 0;
    color: var(--navy);
  }}
  .warning-callout {{
    background: #FFF8E6; border: 1px solid #F0D599; border-left: 5px solid #C98A2B;
    padding: 14px 18px; margin: 18px 0 22px; border-radius: 0 6px 6px 0;
    color: #2A2215;
  }}
  body.theme-dark .warning-callout {{
    background: #2C2414; border-color: #6B501D; border-left-color: #E0A646; color: #F2E6CE;
  }}
  .cap-title {{
    font-family: "Segoe UI", sans-serif; font-weight: 700; color: var(--copper);
    font-size: 0.92rem; margin: 22px 0 6px;
  }}
  .how-to-read {{
    font-family: "Segoe UI", sans-serif; font-size: 0.85rem; color: var(--muted);
    margin: 6px 0 22px; line-height: 1.5;
  }}
  .how-to-read strong {{ color: var(--teal); }}

  .img-wrap {{ margin: 18px 0 8px; text-align: center; }}
  .fig-img {{ max-width: 100%; height: auto; border: 1px solid var(--border); border-radius: 6px; background: #fff; }}
  .cover-img {{ max-width: 100%; height: auto; }}

  .tbl-scroll {{ overflow-x: auto; margin: 8px 0 10px; }}
  table {{
    width: 100%; border-collapse: collapse; font-family: "Segoe UI", sans-serif;
    font-size: 0.84rem;
  }}
  th {{ background: #142F48; color: #fff; text-align: left; padding: 8px 10px; font-weight: 600; }}
  td {{ padding: 7px 10px; border-bottom: 1px solid var(--border); vertical-align: top; }}
  tr:nth-child(even) td {{ background: rgba(15,36,55,0.03); }}

  .embedded-engine-box {{
    margin: 22px 0 28px; border: 2px solid #226E6A; border-radius: 10px; overflow: hidden;
    box-shadow: 0 6px 24px rgba(15,36,55,0.12);
  }}
  .embedded-engine-bar {{
    background: #0F2437; color: #fff; padding: 10px 16px;
    display: flex; justify-content: space-between; align-items: center; gap: 12px;
    font-family: "Segoe UI", sans-serif; font-size: 0.84rem;
  }}
  .engine-frame {{ width: 100%; height: 820px; border: none; display: block; background: #F6F8FA; }}

  /* Full-screen Engine Modal */
  .modal-backdrop {{
    display: none; position: fixed; inset: 0; background: rgba(10, 20, 32, 0.78);
    z-index: 500; padding: 18px;
  }}
  .modal-backdrop.open {{ display: flex; flex-direction: column; }}
  .modal-box {{
    flex: 1; background: #fff; border-radius: 10px; overflow: hidden;
    display: flex; flex-direction: column; box-shadow: 0 12px 40px rgba(0,0,0,0.45);
  }}
  .modal-hdr {{
    background: #0F2437; color: #fff; padding: 10px 18px;
    display: flex; justify-content: space-between; align-items: center;
    font-family: "Segoe UI", sans-serif;
  }}
  .modal-frame {{ flex: 1; width: 100%; border: none; }}
  .cover-themed .cov-sepia, .cover-themed .cov-dark {{ display: none; }}
  body.theme-sepia .cover-themed .cov-light {{ display: none; }}
  body.theme-sepia .cover-themed .cov-sepia {{ display: block; border-radius: 6px; }}
  body.theme-dark .cover-themed .cov-light {{ display: none; }}
  body.theme-dark .cover-themed .cov-dark {{ display: block; border-radius: 8px; }}
  .ch-art-wrap {{ margin: 14px 0 22px; }}
  .ch-art {{ max-width: 100%; height: auto; display: block; margin: 0 auto; border-radius: 4px; }}
  body.theme-sepia .ch-art {{ mix-blend-mode: multiply; filter: sepia(0.35) hue-rotate(-12deg) saturate(1.12) contrast(1.06); border-top: 1px solid rgba(181,133,42,0.35); border-bottom: 1px solid rgba(181,133,42,0.35); padding: 8px 0; }}
  body.theme-dark .ch-art {{ filter: invert(1) hue-rotate(180deg) saturate(1.32) brightness(1.08); mix-blend-mode: lighten; }}
  body.theme-sepia .fig-img {{ mix-blend-mode: multiply; }}
  body.theme-dark .fig-img {{ filter: brightness(0.94) contrast(1.04); border-radius: 6px; }}
  mark.hl {{ background: #FDE68A; color: #0F2437; padding: 0 2px; border-radius: 2px; }}
  .tts-s {{ border-radius: 4px; transition: background 0.16s ease, box-shadow 0.16s ease; }}
  .tts-s.speaking {{ background: rgba(226, 164, 91, 0.34); box-shadow: 0 0 0 3px rgba(226, 164, 91, 0.22); }}
  .bf {{ font-weight: 700; color: var(--heading); }}
  .audio-bar {{
    position: fixed; left: 50%; bottom: 16px; transform: translateX(-50%); z-index: 420;
    display: none; flex-wrap: wrap; align-items: center; gap: 7px;
    background: #0F2437; color: #fff; padding: 9px 14px; border-radius: 14px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.35); font-family: "Segoe UI", system-ui, sans-serif;
    max-width: calc(100vw - 24px);
  }}
  .audio-bar.open {{ display: flex; }}
  .audio-bar .ab {{
    background: rgba(255,255,255,0.12); color: #fff; border: 1px solid rgba(255,255,255,0.22);
    border-radius: 8px; padding: 5px 10px; font-size: 0.8rem; font-weight: 600; cursor: pointer;
  }}
  .audio-bar .ab.pri {{ background: #B36E3B; border-color: #B36E3B; }}
  .audio-bar select {{
    background: rgba(255,255,255,0.12); color: #fff; border: 1px solid rgba(255,255,255,0.24);
    border-radius: 8px; padding: 4px 8px; font-size: 0.78rem; max-width: 175px;
  }}
  .audio-bar select option {{ color: #0F2437; background: #fff; }}
  .audio-bar .abadge {{ background: rgba(179,110,59,0.28); color: #F5D5B0; border: 1px solid rgba(245,213,176,0.35); border-radius: 999px; padding: 3px 10px; font-size: 0.74rem; font-weight: 700; white-space: nowrap; }}
  .audio-bar .astat {{ font-size: 0.76rem; color: #CBD5E1; margin-left: 4px; font-variant-numeric: tabular-nums; }}
  .tb-btn.on {{ background: #226E6A; border-color: #226E6A; color: #fff; }}

  @media (max-width: 960px) {{
    aside.sidebar {{ width: 250px; z-index: 200; }}
    article.monograph {{ margin-left: 0; padding: 28px 20px 60px; }}
  }}
  @media print {{
    .topbar, aside.sidebar, .cover-actions, .embedded-engine-box, .modal-backdrop {{ display: none !important; }}
    .layout {{ padding-top: 0; }}
    article.monograph {{ margin: 0; max-width: 100%; box-shadow: none; padding: 0; }}
  }}
</style>
</head>
<body>

<div class="topbar">
  <div class="topbar-left">
    <button class="tb-btn" onclick="toggleSidebar()">☰ Contents</button>
    <span class="topbar-title">Weighing Worldviews — Revision XI</span>
  </div>
  <div class="topbar-right">
    <input type="text" id="search-box" placeholder="Search 135k words (Enter)..." onkeydown="if(event.key==='Enter') runSearch()">
    <span id="search-count"></span>
    <button class="tb-btn" id="btn-listen" onclick="toggleAudioBar()" title="Listen aloud with live highlighting">🔊 Listen</button>
    <button class="tb-btn" id="btn-focus" onclick="toggleFocusReading()" title="ADHD / Neurodivergent Focus Mode: bold word starts + word-by-word audio spotlight"><b>B</b> Focus</button>
    <button class="tb-btn" onclick="WWStudio.openStudio()" title="Translate into 12 languages &amp; customize every color">🌐🎨</button>
    <button class="tb-btn" onclick="WWStudio.openNotes()" title="Highlights &amp; Comments">📝 Notes</button>
    <a class="tb-btn" href="guide.html" style="text-decoration:none" title="15-minute accessible companion booklet">📖 Guide</a>
    <button class="tb-btn" onclick="cycleTheme()">Theme</button>
    <button class="tb-btn accent" onclick="openEngineModal()">⚡ Live Engine</button>
  </div>
</div>

<div class="audio-bar" id="audio-bar">
  <button class="ab" onclick="stepSentence(-1)" title="Previous sentence">⏮</button>
  <button class="ab pri" id="ab-play" onclick="toggleAudioPlay()">▶ Play</button>
  <button class="ab" onclick="stepSentence(1)" title="Next sentence">⏭</button>
  <select id="ab-rate" onchange="onAudioRateChange()" title="Reading speed">
    <option value="0.85">0.85×</option>
    <option value="1" selected>1.0×</option>
    <option value="1.15">1.15×</option>
    <option value="1.3">1.3×</option>
    <option value="1.5">1.5×</option>
  </select>
  <span class="abadge" id="ab-badge" style="display:none"></span>
  <select id="ab-voice" onchange="onAudioVoiceChange()" title="Voice"></select>
  <span class="astat" id="ab-stat">Ready</span>
  <button class="ab" onclick="closeAudioBar()" title="Close audio">✕</button>
</div>

<div class="layout">
  <aside class="sidebar" id="sidebar">
    <div class="toc-hdr">Contents &amp; Key Sections</div>
    {toc_html}
  </aside>
  <article class="monograph" id="monograph">
    {content_html}
  </article>
</div>

<div class="modal-backdrop" id="engine-modal">
  <div class="modal-box">
    <div class="modal-hdr">
      <span><strong>Worldview Probability Engine</strong> — Interactive Full-Screen Mode</span>
      <button class="tb-btn" onclick="closeEngineModal()">✕ Close &amp; Return to Paper</button>
    </div>
    <iframe class="modal-frame" id="modal-frame" title="Worldview Probability Engine Fullscreen"></iframe>
  </div>
</div>

<script>
const ENGINE_SRCDOC = {engine_js_literal};
let modalLoaded = false;
function openEngineModal() {{
  if (!modalLoaded) {{
    document.getElementById('modal-frame').srcdoc = ENGINE_SRCDOC;
    modalLoaded = true;
  }}
  document.getElementById('engine-modal').classList.add('open');
}}
function closeEngineModal() {{
  document.getElementById('engine-modal').classList.remove('open');
}}
function toggleSidebar() {{
  const sb = document.getElementById('sidebar');
  const art = document.getElementById('monograph');
  sb.classList.toggle('hidden');
  art.classList.toggle('wide');
}}
function closeSidebarMobile() {{
  if (window.innerWidth <= 960) toggleSidebar();
}}
const THEMES = ['', 'theme-sepia', 'theme-dark'];
let themeIdx = 0;
function cycleTheme() {{
  themeIdx = (themeIdx + 1) % THEMES.length;
  document.body.className = THEMES[themeIdx];
}}
let lastMatches = [];
let matchCursor = 0;
function runSearch() {{
  const q = document.getElementById('search-box').value.trim().toLowerCase();
  const cnt = document.getElementById('search-count');
  if (!q) {{ cnt.textContent = ''; return; }}
  const paras = Array.from(document.querySelectorAll('#monograph p, #monograph h1, #monograph h2, #monograph h3, #monograph td, #monograph .callout'));
  const hits = paras.filter(el => el.textContent.toLowerCase().includes(q));
  if (hits.length === 0) {{ cnt.textContent = '0 matches'; return; }}
  if (lastMatches.length !== hits.length || lastMatches[0] !== hits[0]) {{
    lastMatches = hits; matchCursor = 0;
  }} else {{
    matchCursor = (matchCursor + 1) % hits.length;
  }}
  hits[matchCursor].scrollIntoView({{ behavior: 'smooth', block: 'center' }});
  cnt.textContent = `${{matchCursor + 1}} / ${{hits.length}}`;
}}

// --- OPTIONAL FOCUS READING (LAZY BOLD-START AID) ---
let focusOn = false, focusIO = null;
function applyFocusEl(el) {{
  if (!el || el.dataset.bfDone) return;
  const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, {{
    acceptNode(node) {{
      const p = node.parentElement;
      if (!p || !node.data.trim()) return NodeFilter.FILTER_REJECT;
      if (p.closest('code,pre,script,style,.bf,button,.embedded-engine-box')) return NodeFilter.FILTER_REJECT;
      return NodeFilter.FILTER_ACCEPT;
    }}
  }});
  const nodes = [];
  while (walker.nextNode()) nodes.push(walker.currentNode);
  for (const tn of nodes) {{
    const parts = tn.data.split(/(\p{{L}}+)/u);
    if (parts.length <= 1) continue;
    const frag = document.createDocumentFragment();
    for (const part of parts) {{
      if (!part) continue;
      if (/^\p{{L}}+$/u.test(part)) {{
        const k = part.length <= 1 ? 1 : part.length <= 3 ? 1 : Math.ceil(part.length * 0.42);
        const s = document.createElement('span'); s.className = 'bf'; s.textContent = part.slice(0, k);
        frag.append(s);
        if (k < part.length) frag.append(document.createTextNode(part.slice(k)));
      }} else frag.append(document.createTextNode(part));
    }}
    tn.replaceWith(frag);
  }}
  el.dataset.bfDone = '1';
}}
function clearFocusAll() {{
  if (focusIO) {{ focusIO.disconnect(); focusIO = null; }}
  document.querySelectorAll('#monograph span.bf').forEach(s => s.replaceWith(document.createTextNode(s.textContent)));
  document.querySelectorAll('#monograph [data-bf-done]').forEach(el => {{ el.normalize(); delete el.dataset.bfDone; }});
}}
function toggleFocusReading() {{
  focusOn = !focusOn;
  document.getElementById('btn-focus').classList.toggle('on', focusOn);
  try {{ localStorage.setItem('ww-book-focus', focusOn ? '1' : '0'); }} catch (e) {{}}
  if (!focusOn) {{ clearFocusAll(); return; }}
  const targets = document.querySelectorAll('#monograph p, #monograph .callout, #monograph h2, #monograph h3');
  focusIO = new IntersectionObserver(entries => {{
    entries.forEach(en => {{ if (en.isIntersecting) {{ applyFocusEl(en.target); focusIO.unobserve(en.target); }} }});
  }}, {{ rootMargin: '800px 0px' }});
  targets.forEach(el => focusIO.observe(el));
}}
if (localStorage.getItem('ww-book-focus') === '1') toggleFocusReading();

// --- HUMAN NEURAL AUDIOBOOK + BROWSER FALLBACK WITH LIVE SENTENCE HIGHLIGHTING ---
let audioBlocks = [], blkIdx = 0, curSents = [], sentIdx = 0, curWrappedBlk = null;
let audioPlaying = false, audioPaused = false, audioVoices = [], audioGen = 0;
let neuralAudio = null, neuralCues = null, neuralTimeline = null, neuralMode = false, neuralTimer = null, activeTimelineEls = null;
let chapBlocks = [], chapSents = [], chapTotalChars = 1;
const bookCueCache = {{}};
const normLen = s => (s.toLowerCase().replace(/[^a-z0-9]/g, '').length || 1);
const fmtTime = sec => {{
  if (!isFinite(sec) || sec < 0) return '0:00';
  const m = Math.floor(sec / 60), s = Math.floor(sec % 60);
  return m + ':' + (s < 10 ? '0' : '') + s;
}};

function mapHeadingToCid(text) {{
  const t = text.trim().toLowerCase();
  const titles = [
    'authorship and use of this work', 'abstract', 'how to read this book',
    'introduction', 'the debates this work draws on', 'method',
    'existence, order, mind and value', 'christianity: jesus, the resurrection and the material evidence',
    'islam: muhammad, the qur’an and the claim of revelation',
    'judaism, hindu traditions and buddhism', 'naturalism tested, and the case against theism',
    'synthesis: combining the evidence and testing the result',
    'can worldviews be weighed? objections to the method', 'conclusions'
  ];
  const idx = titles.indexOf(t);
  if (idx >= 0) return 'c' + String(idx).padStart(2, '0');
  if (/^appendix i\.\s+the worldview probability engine$/.test(t)) return 'c22';
  return null;
}}
function getChapterRangeForBlock(bIdx) {{
  const boundary = el => el.tagName === 'H1' || el.id === 'app-i-engine';
  let start = bIdx;
  while (start >= 0 && !boundary(audioBlocks[start])) start--;
  if (start < 0) return null;
  const cid = mapHeadingToCid(audioBlocks[start].textContent);
  if (!cid) return null;
  let end = start + 1;
  while (end < audioBlocks.length && !boundary(audioBlocks[end])) end++;
  return {{ cid, start, end }};
}}
async function fetchBookCues(cid) {{
  if (cid in bookCueCache) return bookCueCache[cid];
  try {{
    const r = await fetch('reader/audio/' + cid + '.json');
    if (!r.ok) {{ bookCueCache[cid] = null; return null; }}
    const d = await r.json();
    bookCueCache[cid] = d;
    return d;
  }} catch (e) {{ bookCueCache[cid] = null; return null; }}
}}

function rankVoice(v) {{
  const n = (v.name + ' ' + v.voiceURI).toLowerCase();
  let sc = 0;
  if (/^en[-_]/i.test(v.lang)) sc += 50;
  if (/natural|neural|online|enhanced|premium|wavenet|studio/i.test(n)) sc += 65;
  if (/andrew|aria|jenny|guy|brian|ava|samantha|daniel|allison|google us english|google uk english/i.test(n)) sc += 35;
  if (/en[-_]us/i.test(v.lang)) sc += 10;
  if (/david|zira|mark|hazel|george|susan|espeak|compact|robot/i.test(n)) sc -= 55;
  return sc;
}}
function populateVoices() {{
  if (!('speechSynthesis' in window)) return;
  const lang = window.WWStudio ? WWStudio.getLang() : {{ code: 'en', bcp47: 'en-US' }};
  const base = lang.bcp47.split('-')[0].toLowerCase();
  let raw = speechSynthesis.getVoices().filter(v => v.lang.toLowerCase().startsWith(base));
  if (!raw.length) raw = speechSynthesis.getVoices();
  if (!raw.length) return;
  audioVoices = raw.sort((a, b) => rankVoice(b) - rankVoice(a));
  const sel = document.getElementById('ab-voice');
  const saved = localStorage.getItem('ww-book-voice') || '';
  sel.innerHTML = audioVoices.slice(0, 20).map((v, i) =>
    `<option value="${{i}}">${{v.name.replace(/Microsoft |Google |Apple /g, '').slice(0, 26)}}</option>`
  ).join('');
  const idx = saved && lang.code === 'en' ? audioVoices.findIndex(v => v.name === saved) : 0;
  sel.value = String(idx >= 0 && idx < 20 ? idx : 0);
}}
if ('speechSynthesis' in window) {{ populateVoices(); speechSynthesis.onvoiceschanged = populateVoices; }}

function unwrapCurrentBlock() {{
  if (!curWrappedBlk) return;
  const hadFocus = !!curWrappedBlk.dataset.bfDone;
  if (hadFocus) {{
    curWrappedBlk.querySelectorAll('span.bf').forEach(s => s.replaceWith(document.createTextNode(s.textContent)));
    delete curWrappedBlk.dataset.bfDone;
  }}
  curWrappedBlk.querySelectorAll('span.tts-s').forEach(s => s.replaceWith(document.createTextNode(s.textContent)));
  curWrappedBlk.normalize();
  if (focusOn) applyFocusEl(curWrappedBlk);
  curWrappedBlk = null; curSents = [];
}}
function wrapBlockSentences(el) {{
  unwrapCurrentBlock();
  if (el.dataset.bfDone) {{
    el.querySelectorAll('span.bf').forEach(s => s.replaceWith(document.createTextNode(s.textContent)));
    el.normalize(); delete el.dataset.bfDone;
  }}
  const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, {{
    acceptNode(n) {{
      if (!n.data.trim() || n.parentElement.closest('code,script,style,button')) return NodeFilter.FILTER_REJECT;
      return NodeFilter.FILTER_ACCEPT;
    }}
  }});
  const tnodes = [];
  while (walker.nextNode()) tnodes.push(walker.currentNode);
  for (const tn of tnodes) {{
    const segs = tn.data.match(/[^.!?]+(?:[.!?]+["”’)\]]*|$)/g);
    if (!segs) continue;
    const merged = [];
    for (const seg of segs) {{
      if (merged.length && /(?:§\d+|Dr|Mr|Mrs|Ms|St|Prof|vs|cf|e\.g|i\.e|al|Vol|No|Fig|Ch|App|\d)\.\s*$/i.test(merged[merged.length - 1])) {{
        merged[merged.length - 1] += seg;
      }} else merged.push(seg);
    }}
    const frag = document.createDocumentFragment();
    for (const s of merged) {{
      if (!s.trim()) {{ frag.append(document.createTextNode(s)); continue; }}
      const sp = document.createElement('span'); sp.className = 'tts-s'; sp.textContent = s;
      frag.append(sp);
    }}
    tn.replaceWith(frag);
  }}
  curWrappedBlk = el;
  curSents = Array.from(el.querySelectorAll('span.tts-s'));
  if (focusOn) applyFocusEl(el);
  return curSents;
}}
function neuralCharToTime(targetC) {{
  if (!neuralCues) return 0;
  const scaled = (targetC / chapTotalChars) * neuralCues.totalChars;
  const cues = neuralCues.cues;
  for (let k = 0; k < cues.length; k++) {{
    const [t0, t1, c0, c1] = cues[k];
    if (scaled <= c1 || k === cues.length - 1) {{
      const frac = Math.max(0, Math.min(1, (scaled - c0) / Math.max(1, c1 - c0)));
      return t0 + frac * (t1 - t0);
    }}
  }}
  return 0;
}}
function syncBookNeuralHighlight() {{
  if (!neuralMode || !neuralAudio || !neuralCues) return;
  const t = neuralAudio.currentTime;
  const dur = neuralAudio.duration || neuralCues.duration || 0;
  document.getElementById('ab-stat').textContent = fmtTime(t) + ' / ' + fmtTime(dur);

  if (neuralTimeline && window.WWStudio) {{
    const hit = WWStudio.findTimelineAt(neuralTimeline, t);
    const dom = hit?.dom;
    if (dom && dom.sentIdx !== sentIdx) {{
      sentIdx = dom.sentIdx;
      dom.sentEl.scrollIntoView({{ behavior: 'smooth', block: 'center' }});
    }}
    activeTimelineEls = WWStudio.updateTimelineHighlight(activeTimelineEls, hit, focusOn);
    return;
  }}
  if (!chapBlocks.length) return;
  const cues = neuralCues.cues;
  let cue = cues[cues.length - 1];
  for (let k = 0; k < cues.length; k++) {{
    if (t < cues[k][1] || k === cues.length - 1) {{ cue = cues[k]; break; }}
  }}
  const [t0, t1, c0, c1] = cue;
  const frac = Math.max(0, Math.min(1, (t - t0) / Math.max(0.05, t1 - t0)));
  const charPos = ((c0 + frac * (c1 - c0)) / Math.max(1, neuralCues.totalChars)) * chapTotalChars;
  let bFound = chapBlocks[chapBlocks.length - 1];
  for (const b of chapBlocks) {{ if (charPos < b.c1) {{ bFound = b; break; }} }}
  if (curWrappedBlk !== bFound.el) {{
    blkIdx = bFound.globalIdx;
    wrapBlockSentences(bFound.el);
  }}
  let acc = bFound.c0, sIdx = Math.max(0, curSents.length - 1), sC0 = bFound.c0, sC1 = bFound.c1;
  for (let i = 0; i < curSents.length; i++) {{
    const sl = normLen(curSents[i].textContent);
    if (charPos < acc + sl || i === curSents.length - 1) {{ sIdx = i; sC0 = acc; sC1 = acc + sl; break; }}
    acc += sl;
  }}
  const el = curSents[sIdx];
  if (sIdx !== sentIdx) {{
    curSents.forEach(s => s.classList.remove('speaking'));
    if (window.WWStudio) WWStudio.clearWordHighlights(curWrappedBlk);
    sentIdx = sIdx;
    if (el) el.scrollIntoView({{ behavior: 'smooth', block: 'center' }});
  }}
  if (el) {{
    if (focusOn && window.WWStudio) {{
      el.classList.remove('speaking');
      const sFrac = Math.max(0, Math.min(1, (charPos - sC0) / Math.max(1, sC1 - sC0)));
      WWStudio.highlightWordAtFraction(el, sFrac);
    }} else {{
      if (window.WWStudio) WWStudio.clearWordHighlights(curWrappedBlk);
      el.classList.add('speaking');
    }}
  }}
}}
function speakCurrent() {{
  if (!('speechSynthesis' in window)) {{ document.getElementById('ab-stat').textContent = 'No voice'; return; }}
  audioGen++;
  const myGen = audioGen;
  speechSynthesis.cancel();
  while (blkIdx < audioBlocks.length && (!curSents.length || sentIdx >= curSents.length)) {{
    if (sentIdx >= curSents.length && curWrappedBlk) {{ blkIdx++; sentIdx = 0; }}
    if (blkIdx >= audioBlocks.length) {{
      unwrapCurrentBlock(); audioPlaying = false; audioPaused = false;
      document.getElementById('ab-play').textContent = '▶ Play';
      document.getElementById('ab-stat').textContent = 'Finished';
      return;
    }}
    wrapBlockSentences(audioBlocks[blkIdx]);
    if (!curSents.length) blkIdx++;
  }}
  curSents.forEach(s => s.classList.remove('speaking'));
  if (window.WWStudio) WWStudio.clearWordHighlights(curWrappedBlk);
  const el = curSents[sentIdx];
  if (!el) return;
  audioPlaying = true; audioPaused = false;
  if (focusOn && window.WWStudio) WWStudio.highlightWordByCharIndex(el, 0);
  else el.classList.add('speaking');
  el.scrollIntoView({{ behavior: 'smooth', block: 'center' }});
  document.getElementById('ab-play').textContent = '⏸ Pause';
  document.getElementById('ab-stat').textContent = `Para ${{blkIdx + 1}} / ${{audioBlocks.length}}`;
  const u = new SpeechSynthesisUtterance(el.textContent.replace(/\s+/g, ' ').trim());
  const v = audioVoices[+document.getElementById('ab-voice').value || 0];
  if (v) u.voice = v;
  u.lang = v ? v.lang : (window.WWStudio ? WWStudio.getLang().bcp47 : 'en-US');
  u.rate = parseFloat(document.getElementById('ab-rate').value) || 1.0;
  u.onboundary = ev => {{ if (myGen === audioGen && focusOn && window.WWStudio && ev.name === 'word') WWStudio.highlightWordByCharIndex(el, ev.charIndex); }};
  u.onend = () => {{ if (myGen === audioGen && audioPlaying) {{ sentIdx++; speakCurrent(); }} }};
  u.onerror = () => {{ if (myGen === audioGen) {{ audioPlaying = false; document.getElementById('ab-play').textContent = '▶ Play'; }} }};
  speechSynthesis.speak(u);
}}
async function toggleAudioBar() {{
  const bar = document.getElementById('audio-bar');
  if (bar.classList.contains('open')) {{ closeAudioBar(); return; }}
  populateVoices();
  audioBlocks = Array.from(document.querySelectorAll('#monograph h1, #monograph h2, #monograph h3, #monograph p, #monograph .callout'))
    .filter(el => !el.closest('table,.embedded-engine-box') && el.textContent.trim().length > 2);
  blkIdx = audioBlocks.findIndex(el => el.getBoundingClientRect().bottom > 70);
  if (blkIdx < 0) blkIdx = 0;
  sentIdx = 0; curSents = [];
  bar.classList.add('open');
  document.getElementById('btn-listen').classList.add('on');
  document.getElementById('ab-stat').textContent = 'Loading…';

  const rng = getChapterRangeForBlock(blkIdx);
  const isEn = !window.WWStudio || WWStudio.getLang().code === 'en';
  const cues = (isEn && rng) ? await fetchBookCues(rng.cid) : null;
  if (cues && cues.cues && cues.cues.length) {{
    neuralMode = true; neuralCues = cues; activeTimelineEls = null;
    chapBlocks = []; chapSents = []; let acc = 0;
    let startSentIdx = 0;
    for (let i = rng.start; i < rng.end; i++) {{
      const el = audioBlocks[i];
      const n = normLen(el.textContent);
      chapBlocks.push({{ el, globalIdx: i, c0: acc, c1: acc + n }});
      acc += n;
      if (i === blkIdx) startSentIdx = chapSents.length;
      if (cues.words && cues.words.length) {{
        // Wrap chapter block sentences cleanly for exact word-boundary alignment
        if (el.dataset.bfDone) {{
          el.querySelectorAll('span.bf').forEach(s => s.replaceWith(document.createTextNode(s.textContent)));
          el.normalize(); delete el.dataset.bfDone;
        }}
        const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, {{
          acceptNode(nd) {{ if (!nd.data.trim() || nd.parentElement.closest('code,script,style,button,.tts-s')) return NodeFilter.FILTER_REJECT; return NodeFilter.FILTER_ACCEPT; }}
        }});
        const tns = []; while (w.nextNode()) tns.push(w.currentNode);
        for (const tn of tns) {{
          const segs = tn.data.match(/[^.!?]+(?:[.!?]+["”’)\\]]*|$)/g);
          if (!segs) continue;
          const frag = document.createDocumentFragment();
          for (const s of segs) {{
            if (!s.trim()) {{ frag.append(document.createTextNode(s)); continue; }}
            const sp = document.createElement('span'); sp.className = 'tts-s'; sp.textContent = s;
            frag.append(sp); chapSents.push(sp);
          }}
          tn.replaceWith(frag);
        }}
      }}
    }}
    chapTotalChars = Math.max(1, acc);
    neuralTimeline = (cues.words && cues.words.length && window.WWStudio) ? WWStudio.buildWordTimeline(chapSents, cues.words) : null;
    if (focusOn) chapBlocks.forEach(b => applyFocusEl(b.el));
    const startBlk = chapBlocks.find(b => b.globalIdx === blkIdx) || chapBlocks[0];
    document.getElementById('ab-voice').style.display = 'none';
    const badge = document.getElementById('ab-badge');
    badge.style.display = 'inline-flex';
    badge.textContent = '🎙 ' + (cues.voice || 'Neural Audio');
    neuralAudio = new Audio('reader/audio/' + rng.cid + '.mp3');
    neuralAudio.preload = 'auto';
    neuralAudio.playbackRate = parseFloat(document.getElementById('ab-rate').value) || 1.0;
    neuralAudio.currentTime = (neuralTimeline && neuralTimeline.sentTimes[startSentIdx] != null) ? neuralTimeline.sentTimes[startSentIdx] : neuralCharToTime(startBlk.c0);
    neuralAudio.addEventListener('timeupdate', syncBookNeuralHighlight);
    neuralAudio.addEventListener('seeked', syncBookNeuralHighlight);
    neuralAudio.addEventListener('ended', () => {{
      if (window.WWStudio) activeTimelineEls = WWStudio.updateTimelineHighlight(activeTimelineEls, null, false);
      audioPlaying = false; audioPaused = false;
      document.getElementById('ab-play').textContent = '▶ Play';
      document.getElementById('ab-stat').textContent = 'Chapter done';
    }});
    const onAudioFrame = () => {{
      if (!neuralAudio) return;
      if (audioPlaying && !audioPaused) syncBookNeuralHighlight();
      neuralTimer = requestAnimationFrame(onAudioFrame);
    }};
    neuralTimer = requestAnimationFrame(onAudioFrame);
    audioPlaying = true; audioPaused = false;
    document.getElementById('ab-play').textContent = '⏸ Pause';
    neuralAudio.play().catch(() => {{}});
    syncBookNeuralHighlight();
  }} else {{
    neuralMode = false; neuralCues = null; neuralTimeline = null;
    document.getElementById('ab-badge').style.display = 'none';
    document.getElementById('ab-voice').style.display = '';
    speakCurrent();
  }}
}}
function toggleAudioPlay() {{
  if (neuralMode && neuralAudio) {{
    if (audioPlaying && !audioPaused) {{ neuralAudio.pause(); audioPaused = true; document.getElementById('ab-play').textContent = '▶ Resume'; }}
    else if (audioPaused) {{ neuralAudio.play().catch(() => {{}}); audioPaused = false; document.getElementById('ab-play').textContent = '⏸ Pause'; }}
    else {{ neuralAudio.play().catch(() => {{}}); audioPlaying = true; audioPaused = false; document.getElementById('ab-play').textContent = '⏸ Pause'; }}
    return;
  }}
  if (audioPlaying && !audioPaused) {{ speechSynthesis.pause(); audioPaused = true; document.getElementById('ab-play').textContent = '▶ Resume'; }}
  else if (audioPaused) {{ speechSynthesis.resume(); audioPaused = false; document.getElementById('ab-play').textContent = '⏸ Pause'; }}
  else speakCurrent();
}}
function stepSentence(delta) {{
  if (neuralMode && neuralAudio && neuralCues) {{
    const t = neuralAudio.currentTime;
    const cues = neuralCues.cues;
    let ci = 0;
    for (let k = 0; k < cues.length; k++) {{ if (t < cues[k][1]) {{ ci = k; break; }} ci = k; }}
    const next = Math.max(0, Math.min(cues.length - 1, ci + delta));
    neuralAudio.currentTime = cues[next][0];
    syncBookNeuralHighlight();
    return;
  }}
  if (!audioBlocks.length) return;
  if (delta < 0) {{
    if (sentIdx > 0) {{ sentIdx--; speakCurrent(); }}
    else if (blkIdx > 0) {{ blkIdx--; wrapBlockSentences(audioBlocks[blkIdx]); sentIdx = Math.max(0, curSents.length - 1); speakCurrent(); }}
  }} else {{
    sentIdx++; speakCurrent();
  }}
}}
function onAudioRateChange() {{
  const r = parseFloat(document.getElementById('ab-rate').value) || 1.0;
  if (neuralMode && neuralAudio) {{ neuralAudio.playbackRate = r; }}
  else if (audioPlaying) speakCurrent();
}}
function onAudioVoiceChange() {{
  const v = audioVoices[+document.getElementById('ab-voice').value || 0];
  if (v) {{ try {{ localStorage.setItem('ww-book-voice', v.name); }} catch (e) {{}} }}
  if (audioPlaying && !neuralMode) speakCurrent();
}}
function closeAudioBar() {{
  audioGen++; audioPlaying = false; audioPaused = false;
  if (neuralTimer) {{ cancelAnimationFrame(neuralTimer); neuralTimer = null; }}
  if (neuralAudio) {{ try {{ neuralAudio.pause(); neuralAudio.src = ''; }} catch (e) {{}} neuralAudio = null; }}
  neuralMode = false; neuralCues = null; neuralTimeline = null; activeTimelineEls = null;
  if (chapBlocks.length) {{
    for (const b of chapBlocks) {{
      b.el.querySelectorAll('.tts-w').forEach(w => w.replaceWith(document.createTextNode(w.textContent)));
      b.el.querySelectorAll('.tts-s').forEach(s => s.replaceWith(document.createTextNode(s.textContent)));
      b.el.normalize();
    }}
    chapBlocks = []; chapSents = [];
  }}
  if ('speechSynthesis' in window) speechSynthesis.cancel();
  unwrapCurrentBlock();
  document.getElementById('audio-bar').classList.remove('open');
  document.getElementById('btn-listen').classList.remove('on');
  document.getElementById('ab-play').textContent = '▶ Play';
}}
</script>
<script>
{studio_js}
if (window.WWStudio) {{
  WWStudio.init({{
    rootSelector: '#monograph',
    scopeId: 'full-monograph',
    getScopeLabel: () => 'Full Monograph',
    onLangChange: () => {{ closeAudioBar(); populateVoices(); }}
  }});
}}
</script>
</body>
</html>
"""
    with open(OUT_HTML, "w", encoding="utf-8") as f:
        f.write(page)
    print("Built:", OUT_HTML)
    print("Size:", f"{os.path.getsize(OUT_HTML) / (1024*1024):.2f} MB")
    print("TOC items:", len(toc_items), "| Embedded images:", len(rid_to_b64))


if __name__ == "__main__":
    import json
    build_interactive_html()
