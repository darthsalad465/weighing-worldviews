"""Convert Weighing_Worldviews_X.docx into a phone reader: out/index.html shell
(written separately) + out/c/*.json chapters + out/img/*.webp + out/refs.json."""
import html, io, json, os, re, sys, zipfile
import xml.etree.ElementTree as ET
from PIL import Image

DOCX = sys.argv[1]
OUT = sys.argv[2]
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
M = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
esc = lambda s: html.escape(s, quote=False)

z = zipfile.ZipFile(DOCX)
body = ET.fromstring(z.read("word/document.xml")).find(W + "body")
rels = {r.get("Id"): r for r in ET.fromstring(z.read("word/_rels/document.xml.rels"))}
EL = [e for e in body if e.tag in (W + "p", W + "tbl")]

os.makedirs(OUT + "/c", exist_ok=True)
os.makedirs(OUT + "/img", exist_ok=True)


def plain(e):
    return "".join(t.text or "" for t in e.iter() if t.tag in (W + "t", M + "t"))


def pstyle(p):
    s = p.find(f"{W}pPr/{W}pStyle")
    return s.get(W + "val") if s is not None else ""


def pshd(p):
    s = p.find(f"{W}pPr/{W}shd")
    return s.get(W + "fill") if s is not None else ""


def rinfo(r):
    rp = r.find(W + "rPr")
    if rp is None:
        return False, "", ""
    b = rp.find(W + "b")
    c = rp.find(W + "color")
    s = rp.find(W + "sz")
    return (b is not None and b.get(W + "val") != "0",
            c.get(W + "val") if c is not None else "",
            s.get(W + "val") if s is not None else "")


def text_runs(p):
    return [r for r in p.iter(W + "r") if "".join(t.text or "" for t in r.iter(W + "t"))]


# ---------------------------------------------------------------- pass 1: anchors
SECNUM = re.compile(r"^((?:\d+|[A-I])(?:\.\d+)+)\s")
anchors = {}        # key -> element id ; chapter of each id filled in pass 2
chap_of_id = {}


def sec_id(num):
    return "s-" + num.replace(".", "-")


# ---------------------------------------------------------------- bibliography index
YEAR = re.compile(r"\b(1[0-9]{3}|20[0-9]{2})([a-z])?\b")
bib = {}            # (surname-lastword lower, year+suffix) -> [entry html]
bib_started = False
for e in EL:
    if e.tag == W + "p" and pstyle(e) == "Heading1" and plain(e) == "Bibliography":
        bib_started = True
        continue
    if not bib_started or e.tag != W + "p":
        continue
    ind = e.find(f"{W}pPr/{W}ind")
    if ind is None or ind.get(W + "hanging") is None:
        continue
    t = plain(e)
    m = YEAR.search(t)
    if not m:
        continue
    head = t[:m.start()]
    sur = head.split(",")[0].strip().rstrip(".").strip()
    sur = re.sub(r"\s*\(.*$", "", sur)
    words = re.findall(r"[^\W\d_][\w’'\-]*", sur)
    if not words or len(head) > 160:
        continue
    key = (words[-1].lower(), m.group(1) + (m.group(2) or ""))
    bib.setdefault(key, []).append(t)
BIBYEARS = {}
for (s, y) in bib:
    BIBYEARS.setdefault(y, set()).add(s)

# ---------------------------------------------------------------- linkify
LINKRE = re.compile(
    r"(?P<sec>§§?\s?(?P<secn>(?:\d+|[A-I])(?:\.\d+)*))"
    r"|(?P<secw>\b[Ss]ections?\s(?P<secwn>(?:\d+|[A-I])\.\d+(?:\.\d+)*))"
    r"|(?P<app>\bAppendix\s(?P<appl>[A-I])(?:\.(?P<appn>\d+(?:\.\d+)*))?\b)"
    r"|(?P<ch>\bChapters?\s(?P<chn>\d{1,2})\b)"
    r"|(?P<tab>\bTables?\s(?P<tabn>\d{1,3}[a-z]?)\b)"
    r"|(?P<fig>\bFigures?\s(?P<fign>\d{1,2}[a-z]?)\b)"
)
CAPWORD = re.compile(r"[A-ZÀ-Þ][\w’'\-]*")


def resolve_sec(num):
    parts = num.split(".")
    while parts:
        k = "s:" + ".".join(parts)
        if k in anchors:
            return k
        parts = parts[:-1]
        if len(parts) == 1:
            break
    return None


def linkify(t):
    spans = []
    for m in LINKRE.finditer(t):
        key = None
        if m.group("sec"):
            n = m.group("secn")
            key = resolve_sec(n) if "." in n else ("c:" + n if "c:" + n in anchors else None)
            if key is None and re.fullmatch(r"[A-I]", n):
                key = "a:" + n
        elif m.group("secw"):
            key = resolve_sec(m.group("secwn"))
        elif m.group("app"):
            if m.group("appn"):
                key = resolve_sec(m.group("appl") + "." + m.group("appn"))
            if key is None:
                key = "a:" + m.group("appl")
        elif m.group("ch"):
            key = "c:" + m.group("chn")
        elif m.group("tab"):
            key = "t:" + m.group("tabn").lstrip("0")
        elif m.group("fig"):
            key = "f:" + m.group("fign")
        if key and key in anchors:
            spans.append((m.start(), m.end(), "x", key))
    # citations
    for m in YEAR.finditer(t):
        y = m.group(1) + (m.group(2) or "")
        if y not in BIBYEARS:
            continue
        if any(s <= m.start() < e for s, e, _, _ in spans):
            continue
        lo = max(0, m.start() - 70)
        win = t[lo:m.start()]
        best = None
        for w in CAPWORD.finditer(win):
            if w.group(0).lower() in BIBYEARS[y]:
                best = (lo + w.start(), w.group(0).lower())
        if best is None:
            continue
        start = best[0]
        prev_end = max([e for s, e, _, _ in spans if e <= m.start()] or [0])
        if start < prev_end or re.search(r"[.;:!?]\s", t[start:m.start()]) or YEAR.search(t[start:m.start()]):
            start = m.start()
        spans.append((start, m.end(), "r", best[1] + "|" + y))
    spans.sort()
    out, pos = [], 0
    for s, e, kind, key in spans:
        if s < pos:
            continue
        out.append(esc(t[pos:s]))
        cls = "xr" if kind == "x" else "ci"
        out.append(f'<a class="{cls}" data-k="{esc(key)}">{esc(t[s:e])}</a>')
        pos = e
    out.append(esc(t[pos:]))
    return "".join(out)


# ---------------------------------------------------------------- inline rendering
def math_html(om):
    def node(n):
        tag = n.tag
        if tag == M + "r":
            return "<mtext>" + esc("".join(x.text or "" for x in n.iter(M + "t"))) + "</mtext>"
        if tag == M + "f":
            return ("<mfrac><mrow>" + kids(n.find(M + "num")) + "</mrow><mrow>"
                    + kids(n.find(M + "den")) + "</mrow></mfrac>")
        if tag == M + "sSup":
            return ("<msup><mrow>" + kids(n.find(M + "e")) + "</mrow><mrow>"
                    + kids(n.find(M + "sup")) + "</mrow></msup>")
        if tag == M + "sSub":
            return ("<msub><mrow>" + kids(n.find(M + "e")) + "</mrow><mrow>"
                    + kids(n.find(M + "sub")) + "</mrow></msub>")
        if tag in (M + "rPr", M + "fPr", M + "sSupPr", M + "sSubPr", M + "ctrlPr"):
            return ""
        raise ValueError("unhandled math " + tag)

    def kids(n):
        return "".join(node(c) for c in n) if n is not None else ""

    return "<math>" + kids(om) + "</math>"


def runs_html(p, link=True, keep_bold=True):
    out = []

    def run(r, href=None):
        b, col, sz = rinfo(r)
        buf = []
        for c in r:
            if c.tag == W + "t":
                t = c.text or ""
                buf.append(linkify(t) if (link and not href) else esc(t))
            elif c.tag == W + "tab":
                buf.append('<span class="tb">\t</span>')
            elif c.tag == W + "br":
                buf.append("<br>")
        s = "".join(buf)
        if not s:
            return
        if href:
            s = f'<a href="{esc(href)}" target="_blank" rel="noopener">{s}</a>'
        if b and keep_bold:
            s = "<b>" + s + "</b>"
        out.append(s)

    for c in p:
        if c.tag == W + "r":
            run(c)
        elif c.tag == W + "hyperlink":
            rel = rels.get(c.get(R + "id"))
            href = rel.get("Target") if rel is not None else None
            for r in c.iter(W + "r"):
                run(r, href)
        elif c.tag == M + "oMath":
            out.append(math_html(c))
        elif c.tag in (W + "pPr", W + "bookmarkStart", W + "bookmarkEnd", W + "proofErr"):
            pass
        else:
            raise ValueError("unhandled para child " + c.tag)
    return "".join(out)


# ---------------------------------------------------------------- images
img_n = 0


def save_image(p):
    global img_n
    blip = p.find(".//" + A + "blip")
    target = rels[blip.get(R + "embed")].get("Target")
    im = Image.open(io.BytesIO(z.read("word/" + target)))
    w, h = im.size
    if w > 1800:
        im = im.resize((1800, round(h * 1800 / w)), Image.LANCZOS)
    if im.mode not in ("RGB", "RGBA"):
        im = im.convert("RGBA")
    img_n += 1
    name = f"img/{img_n:02d}.webp"
    im.save(os.path.join(OUT, name), "WEBP", quality=86, method=6)
    return name, im.size


# ---------------------------------------------------------------- pass: split into chapters
KICK = re.compile(r"^(CHAPTER\s+\d+|APPENDIX\s+[A-Z]|PRELIMINARIES|REFERENCES)$")


def is_kicker(e):
    if e.tag != W + "p":
        return False
    rs = text_runs(e)
    return len(rs) == 1 and rinfo(rs[0])[1:] == ("9B572E", "22") and bool(KICK.match(plain(e).strip()))


# chapter boundaries
chapters = []   # dict(start, end, kicker, title, num)
i = 0
front_end = None
for idx, e in enumerate(EL):
    if is_kicker(e) and front_end is None:
        front_end = idx
    if e.tag == W + "p" and pstyle(e) == "Heading1":
        start = idx - 1 if idx > 0 and is_kicker(EL[idx - 1]) else idx
        chapters.append({"start": start, "title": plain(e).strip(),
                         "kicker": plain(EL[idx - 1]).strip() if start != idx else ""})
    if e.tag == W + "p" and pstyle(e) == "Heading2" and plain(e).startswith("Appendix I."):
        chapters.append({"start": idx, "title": plain(e).strip(), "kicker": "", "h2chapter": True})
for k, c in enumerate(chapters):
    c["end"] = chapters[k + 1]["start"] if k + 1 < len(chapters) else len(EL)
    c["id"] = f"c{k:02d}"
    kk = c["kicker"]
    if kk.startswith("CHAPTER"):
        c["num"] = str(int(kk.split()[-1]))
        c["group"] = "Chapters"
    elif kk.startswith("APPENDIX") or c.get("h2chapter"):
        c["num"] = kk.split()[-1] if kk else "I"
        c["group"] = "Appendices"
    elif kk == "REFERENCES":
        c["num"] = ""
        c["group"] = "References"
    else:
        c["num"] = ""
        c["group"] = "Front matter"

# anchors pass
for c in chapters:
    if c["group"] == "Chapters":
        anchors["c:" + c["num"]] = (c["id"], "top")
    if c["group"] == "Appendices":
        anchors["a:" + c["num"]] = (c["id"], "top")
    for e in EL[c["start"]:c["end"]]:
        if e.tag != W + "p":
            continue
        st = pstyle(e)
        t = plain(e).strip()
        if st in ("Heading2", "Heading3"):
            m = SECNUM.match(t + " ")
            if m:
                anchors.setdefault("s:" + m.group(1), (c["id"], sec_id(m.group(1))))
        rs = text_runs(e)
        if len(rs) == 1 and rinfo(rs[0])[1:] == ("9B572E", "20"):
            m = re.match(r"^TABLE\s+(\d+[a-z]?)\s", t)
            if m:
                anchors["t:" + m.group(1).lstrip("0")] = (c["id"], "t-" + m.group(1).lstrip("0"))
            m = re.match(r"^Figure\s+(\d+[a-z]?)\s", t)
            if m:
                anchors["f:" + m.group(1)] = (c["id"], "f-" + m.group(1))

# ---------------------------------------------------------------- render
def render_p(e, ctx):
    st = pstyle(e)
    t = plain(e)
    rs = text_runs(e)
    blip = e.find(".//" + A + "blip")
    if blip is not None:
        name, (w, h) = save_image(e)
        ctx["pending_img"] = (name, w, h)
        return None
    if not t.strip() and e.find(".//" + M + "oMath") is None:
        return ""
    if st == "Heading1":
        return f'<h1 class="ct">{esc(t.strip())}</h1>'
    if st in ("Heading2", "Heading3"):
        m = SECNUM.match(t.strip() + " ")
        hid = f' id="{sec_id(m.group(1))}"' if m and anchors.get("s:" + m.group(1), (None, None))[1] == sec_id(m.group(1)) and not ctx["seen"].get(sec_id(m.group(1))) else ""
        if hid:
            ctx["seen"][sec_id(m.group(1))] = 1
        lvl = "h2" if st == "Heading2" else "h3"
        if ctx.get("h2chapter_first"):
            ctx["h2chapter_first"] = False
            return f'<h1 class="ct">{esc(t.strip())}</h1>'
        ctx["secs"].append({"id": hid[5:-1] if hid else None, "t": t.strip(), "l": 2 if lvl == "h2" else 3})
        return f"<{lvl}{hid}>{esc(t.strip())}</{lvl}>"
    sh = pshd(e)
    if sh == "F6F1E9":
        return f'<div class="eq">{runs_html(e, link=False)}</div>'
    if sh == "EDF3F2":
        return f'<div class="call">{runs_html(e)}</div>'
    if sh == "FFF8E6":
        return f'<div class="warn">{runs_html(e)}</div>'
    if sh:
        raise ValueError("shd " + sh)
    if rs and rinfo(rs[0]) == (True, "226867", "18") and t.startswith("How to read this"):
        return f'<p class="how">{runs_html(e)}</p>'
    if len(rs) == 1 and rinfo(rs[0])[1:] in (("9B572E", "20"), ("9B572E", "22")):
        tt = t.strip()
        if rinfo(rs[0])[2] == "22" and KICK.match(tt):
            return f'<div class="kick">{esc(t)}</div>'
        m = re.match(r"^TABLE\s+(\d+[a-z]?)\s", tt)
        if m:
            ctx["pending_cap"] = (m.group(1).lstrip("0"), f'<div class="cap">{esc(t)}</div>')
            return None
        m = re.match(r"^Figure\s+(\d+[a-z]?)\s", tt)
        if m and ctx.get("pending_img"):
            name, w, h = ctx.pop("pending_img")
            return (f'<figure id="f-{m.group(1)}"><div class="fimg" data-src="{name}" style="aspect-ratio:{w}/{h}"></div>'
                    f'<figcaption class="cap">{esc(t)}</figcaption></figure>')
        return f'<div class="sub">{esc(t)}</div>'
    ind = e.find(f"{W}pPr/{W}ind")
    if ind is not None and ind.get(W + "hanging") is not None:
        return f'<p class="ref">{runs_html(e, link=False)}</p>'
    if rs and rinfo(rs[0])[0] and rinfo(rs[0])[1] == "226867" and rinfo(rs[0])[2] == "20":
        return f'<p class="src">{runs_html(e, link=False)}</p>'
    return f"<p>{runs_html(e)}</p>"


def render_tbl(e, ctx):
    num, cap = ctx.pop("pending_cap")
    rows = e.findall(W + "tr")
    h = [f'<div class="tw" id="t-{num}">', cap, '<div class="ts"><table>']
    for ri, tr in enumerate(rows):
        cells = []
        for tc in tr.findall(W + "tc"):
            ps = tc.findall(W + "p")
            inner = "<br>".join(runs_html(p) for p in ps)
            cells.append(inner)
        if ri == 0:
            h.append("<thead><tr>" + "".join(f"<th>{c}</th>" for c in cells) + "</tr></thead><tbody>")
        else:
            h.append("<tr>" + "".join(f"<td>{c}</td>" for c in cells) + "</tr>")
    h.append("</tbody></table></div></div>")
    return "".join(h)


manifest = {"chapters": [], "anchors": {}}
# front matter: cover + reading paths
front_html = []
for e in EL[:front_end]:
    if e.tag == W + "p" and pstyle(e) == "TOC1":
        continue
    t = plain(e).strip()
    if t == "Contents":
        continue
    if e.find(".//" + A + "blip") is not None:
        name, (w, h) = save_image(e)
        # Also bundle bespoke dark-theme cover illustration
        dark_cov_src = os.path.join(os.path.dirname(os.path.abspath(DOCX)), "figures", "cover_dark.png")
        if os.path.exists(dark_cov_src):
            dim = Image.open(dark_cov_src).convert("RGB")
            if dim.width > 1800:
                dim = dim.resize((1800, round(dim.height * 1800 / dim.width)), Image.LANCZOS)
            dim.save(os.path.join(OUT, "img/cover_dark.webp"), "WEBP", quality=88, method=6)
            front_html.append(
                f'<div class="fimg cover cov-l" data-src="{name}" style="aspect-ratio:{w}/{h}"></div>'
                f'<div class="fimg cover cov-d" data-src="img/cover_dark.webp" style="aspect-ratio:{dim.width}/{dim.height}"></div>'
            )
        else:
            front_html.append(f'<div class="fimg cover" data-src="{name}" style="aspect-ratio:{w}/{h}"></div>')
        continue
    if not t:
        continue
    rs = text_runs(e)
    b, col, sz = rinfo(rs[0])
    if sz == "116":
        front_html.append(f'<h1 class="bt">{runs_html(e, link=False)}</h1>')
    elif sz == "26":
        front_html.append(f'<div class="by">{esc(plain(e))}</div>')
    elif sz == "34":
        front_html.append(f'<div class="bs">{esc(plain(e))}</div>')
    elif col == "9B572E":
        front_html.append(f'<div class="kick">{esc(plain(e))}</div>')
    else:
        front_html.append(f"<p class=\"rp\">{runs_html(e)}</p>")
manifest["front"] = "".join(front_html)

total_words = 0
for c in chapters:
    ctx = {"secs": [], "seen": {}, "h2chapter_first": bool(c.get("h2chapter"))}
    blocks = []
    for e in EL[c["start"]:c["end"]]:
        if e.tag == W + "tbl":
            if ctx.get("pending_img"):
                name, w, h = ctx.pop("pending_img")
                blocks.append(f'<div class="fimg cover" data-src="{name}" style="aspect-ratio:{w}/{h}"></div>')
            blocks.append(render_tbl(e, ctx))
        else:
            # If a chapter art plate (pending_img) is NOT followed by a Figure caption, flush it cleanly
            if ctx.get("pending_img") and not re.match(r"^Figure\s+\d+[a-z]?\s", plain(e).strip()):
                name, w, h = ctx.pop("pending_img")
                blocks.append(f'<div class="fimg cover" data-src="{name}" style="aspect-ratio:{w}/{h}"></div>')
            r = render_p(e, ctx)
            if r:
                blocks.append(r)
    assert "pending_img" not in ctx and "pending_cap" not in ctx, c["title"]
    htmls = "\n".join(blocks)
    words = len(re.sub(r"<[^>]+>", " ", htmls).split())
    total_words += words
    with open(f"{OUT}/c/{c['id']}.json", "w", encoding="utf-8") as f:
        json.dump({"id": c["id"], "html": htmls}, f, ensure_ascii=False, separators=(",", ":"))
    manifest["chapters"].append({
        "id": c["id"], "kicker": c["kicker"], "title": c["title"], "num": c["num"],
        "group": c["group"], "words": words,
        "secs": ([s for s in ctx["secs"] if s["l"] == 2 and s["id"]]
                 or [s for s in ctx["secs"] if s["l"] == 3 and s["id"]]),
    })
manifest["anchors"] = {k: list(v) for k, v in anchors.items()}
manifest["words"] = total_words
manifest["tables"] = sum(len(re.findall(r'<div class=\\"tw', open(f"{OUT}/c/{c['id']}.json", encoding="utf-8").read())) for c in chapters)
manifest["figures"] = sum(len(re.findall(r"<figure", open(f"{OUT}/c/{c['id']}.json", encoding="utf-8").read())) for c in chapters)
refs = {f"{s}|{y}": v for (s, y), v in bib.items()}
with open(f"{OUT}/refs.json", "w", encoding="utf-8") as f:
    json.dump(refs, f, ensure_ascii=False, separators=(",", ":"))
shell = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "shell.html"), encoding="utf-8").read()
mj = json.dumps(manifest, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
with open(f"{OUT}/index.html", "w", encoding="utf-8") as f:
    f.write(shell.replace("__MANIFEST__", mj))
# home screen icon and web app manifest, so the page can be added to an iPhone home screen
from PIL import ImageDraw, ImageFont
ic = Image.new("RGB", (180, 180), "#142f48")
d = ImageDraw.Draw(ic)
fnt = None
for fp in ("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", "C:/Windows/Fonts/georgiab.ttf"):
    if os.path.exists(fp): fnt = ImageFont.truetype(fp, 64); break
fnt = fnt or ImageFont.load_default()
d.text((90, 84), "WW", fill="#ffffff", font=fnt, anchor="mm")
d.rectangle((40, 128, 140, 132), fill="#c98a5e")
ic.save(f"{OUT}/icon-180.png")
ic.resize((192, 192), Image.LANCZOS).save(f"{OUT}/icon-192.png")
with open(f"{OUT}/manifest.webmanifest", "w", encoding="utf-8") as f:
    json.dump({"name": "Weighing Worldviews", "short_name": "Worldviews", "start_url": "./", "scope": "./", "display": "standalone",
               "background_color": "#ffffff", "theme_color": "#142f48",
               "icons": [{"src": "icon-192.png", "sizes": "192x192", "type": "image/png"}]}, f, indent=1)
print("chapters", len(chapters), "words", total_words, "anchors", len(anchors), "bib keys", len(refs), "images", img_n)
