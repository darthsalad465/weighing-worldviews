"""Export Weighing_Worldviews_X.pdf with an up-to-date Contents page.

The Contents page in Weighing_Worldviews_X.docx is a real table of contents
field. LibreOffice does not refresh that field on its own when it opens a
.docx or converts it with --convert-to, so a plain export would show blank
page numbers. This script opens the book in LibreOffice, refreshes every
table of contents, checks each Contents line against the page its heading
is really on, and only then writes the PDF.

Run it with the Python that ships with LibreOffice, from the repository folder:

    Windows:  "C:\\Program Files\\LibreOffice\\program\\python.exe" export_pdf.py
    macOS:    /Applications/LibreOffice.app/Contents/Resources/python export_pdf.py
    Linux:    python3 export_pdf.py      (needs the python3-uno package)

Options:  export_pdf.py [input.docx] [output.pdf] [--soffice PATH]

It uses a throwaway LibreOffice profile, so it works even while LibreOffice
is open, and it never changes the .docx. It stops with an error, and writes
no PDF, if any Contents page number does not match its heading.
"""
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import time

try:
    import uno
    from com.sun.star.beans import PropertyValue
except ImportError:
    sys.exit("This script needs LibreOffice's Python (see the top of export_pdf.py).")

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_IN = os.path.join(HERE, "Weighing_Worldviews_X.docx")
DEFAULT_OUT = os.path.join(HERE, "Weighing_Worldviews_X.pdf")
PAGE_NUMBER_STYLE = "TOC Page Number"   # character style defined by build_rev10.py


def pv(name, value):
    p = PropertyValue()
    p.Name = name
    p.Value = value
    return p


def find_soffice(explicit):
    if explicit:
        return explicit
    prog = os.path.dirname(os.path.realpath(uno.__file__))
    for name in ("soffice.exe", "soffice.bin", "soffice"):
        cand = os.path.join(prog, name)
        if os.path.isfile(cand) and name != "soffice.bin":
            return cand
    found = shutil.which("soffice") or shutil.which("libreoffice")
    if found:
        return found
    sys.exit("Could not find soffice. Pass its path with --soffice.")


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def style_contents(doc, ix):
    """Match the book's Contents look: no dot leaders, copper page numbers."""
    char_styles = doc.StyleFamilies.getByName("CharacterStyles")
    num_style = PAGE_NUMBER_STYLE if char_styles.hasByName(PAGE_NUMBER_STYLE) else ""
    fmt = ix.LevelFormat
    for level in range(1, fmt.getCount()):
        tokens = []
        for tok in fmt.getByIndex(level):
            props = {p.Name: p.Value for p in tok}
            if props.get("TokenType") == "TokenTabStop":
                props["TabStopFillCharacter"] = " "
            if props.get("TokenType") == "TokenPageNumber" and num_style:
                props["CharacterStyleName"] = num_style
            tokens.append(tuple(pv(k, v) for k, v in props.items()))
        uno.invoke(fmt, "replaceByIndex",
                   (level, uno.Any("[][]com.sun.star.beans.PropertyValue", tuple(tokens))))
    ix.LevelFormat = fmt


def check_contents(doc, ix):
    """Compare each Contents line's number with the page its heading is on."""
    vc = doc.getCurrentController().getViewCursor()
    actual = {}
    for mark in ix.DocumentIndexMarks:
        name = mark.AlternativeText or mark.getAnchor().getString()
        vc.gotoRange(mark.getAnchor().getStart(), False)
        actual[name.strip()] = vc.getPage()
    lines = [l for l in ix.getAnchor().getString().splitlines() if "\t" in l]
    problems = []
    for line in lines:
        text, _, num = line.rpartition("\t")
        text = text.strip()
        if text not in actual:
            problems.append(f"no heading found for Contents line {text!r}")
        elif not num.strip().isdigit() or int(num) != actual[text]:
            problems.append(f"{text!r}: Contents says {num.strip() or 'nothing'}, heading is on page {actual[text]}")
    if len(lines) != len(actual):
        problems.append(f"Contents has {len(lines)} lines but the book has {len(actual)} headings marked for it")
    return lines, problems


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    soffice = None
    if "--soffice" in argv:
        soffice = argv[argv.index("--soffice") + 1]
        args.remove(soffice)
    src = os.path.abspath(args[0]) if len(args) > 0 else DEFAULT_IN
    out = os.path.abspath(args[1]) if len(args) > 1 else DEFAULT_OUT

    profile = tempfile.mkdtemp(prefix="ww_lo_profile_")
    port = free_port()
    proc = subprocess.Popen(
        [find_soffice(soffice), "--headless", "--invisible", "--norestore", "--nologo",
         "-env:UserInstallation=" + uno.systemPathToFileUrl(profile),
         f"--accept=socket,host=127.0.0.1,port={port};urp;"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    desktop = doc = None
    try:
        local = uno.getComponentContext()
        resolver = local.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver", local)
        ctx = None
        for _ in range(120):
            try:
                ctx = resolver.resolve(f"uno:socket,host=127.0.0.1,port={port};urp;StarOffice.ComponentContext")
                break
            except Exception:
                if proc.poll() not in (None, 0):
                    sys.exit("LibreOffice stopped before it was ready.")
                time.sleep(1)
        if ctx is None:
            sys.exit("Could not connect to LibreOffice.")
        desktop = ctx.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop", ctx)
        print("Opening", os.path.basename(src))
        doc = desktop.loadComponentFromURL(uno.systemPathToFileUrl(src), "_blank", 0, (pv("Hidden", True),))
        if doc is None:
            sys.exit("LibreOffice could not open " + src)

        indexes = doc.getDocumentIndexes()
        if indexes.getCount() == 0:
            sys.exit("No table of contents field found. Rebuild the .docx with build_rev10.py.")
        for i in range(indexes.getCount()):
            style_contents(doc, indexes.getByIndex(i))
        doc.getTextFields().refresh()
        # Twice: the first pass fills the numbers, the second catches any
        # page shift the first pass caused.
        for _ in range(2):
            for i in range(indexes.getCount()):
                indexes.getByIndex(i).update()

        all_problems = []
        for i in range(indexes.getCount()):
            lines, problems = check_contents(doc, indexes.getByIndex(i))
            print(f"Contents refreshed: {len(lines)} lines")
            all_problems += problems
        if all_problems:
            print("Contents page numbers do not match the headings:")
            for p in all_problems:
                print("  -", p)
            sys.exit("No PDF written.")
        print("Every Contents page number matches its heading.")

        doc.storeToURL(uno.systemPathToFileUrl(out), (pv("FilterName", "writer_pdf_Export"),))
        print("Wrote", out)
    finally:
        if doc is not None:
            try:
                doc.close(True)
            except Exception:
                pass
        if desktop is not None:
            try:
                desktop.terminate()
            except Exception:
                pass
        try:
            proc.wait(timeout=60)
        except Exception:
            proc.kill()
        shutil.rmtree(profile, ignore_errors=True)


if __name__ == "__main__":
    main(sys.argv[1:])
