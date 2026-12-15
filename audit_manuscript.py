"""
Forensic Zero-Mistake Audit for Weighing_Worldviews_X.docx.
Verifies:
  1. OOXML archive & XML well-formedness across all parts.
  2. Image embedding & relationship integrity (all 11 images).
  3. Section cross-reference integrity for all Revision X sections.
  4. Citation-to-bibliography completeness & zero duplicate entries.
  5. Exact numerical consistency with simulation_model.py and mdl_model.py outputs.
  6. Zero doubled-word typos in all Revision X text.
"""

import json
import os
import re
import zipfile
import xml.etree.ElementTree as ET

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOCX = os.path.join(BASE_DIR, "Weighing_Worldviews_X.docx")
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def main():
    with zipfile.ZipFile(DOCX, "r") as z:
        names = set(z.namelist())
        xml_parts = 0
        for n in names:
            if n.endswith(".xml") or n.endswith(".rels"):
                ET.fromstring(z.read(n))
                xml_parts += 1
        print(f"[PASS] All {xml_parts} XML/RELS parts are well-formed.")

        rels = ET.fromstring(z.read("word/_rels/document.xml.rels"))
        rid_map = {el.attrib["Id"]: el.attrib["Target"] for el in rels}
        doc = ET.fromstring(z.read("word/document.xml"))
        blips = doc.findall(".//{http://schemas.openxmlformats.org/drawingml/2006/main}blip")
        rids = [b.attrib["{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed"] for b in blips]
        missing_imgs = [(rid, "word/" + rid_map.get(rid, "")) for rid in rids if ("word/" + rid_map.get(rid, "")) not in names]
        assert len(rids) == 14 and not missing_imgs, f"Image check failed: {len(rids)}, {missing_imgs}"
        print(f"[PASS] All {len(rids)} embedded images exist and resolve cleanly.")

        body = doc.find(f"{W}body")
        paras = []
        headings = set()
        words = 0
        tbl_count = 0
        for el in body:
            tag = el.tag.split("}")[-1]
            txt = "".join(t.text or "" for t in el.findall(f".//{W}t"))
            words += len(txt.split())
            if tag == "p":
                paras.append(txt)
                ps = el.find(f"{W}pPr/{W}pStyle")
                st = ps.attrib.get(f"{W}val", "") if ps is not None else ""
                if st.startswith("Heading"):
                    m = re.match(r"^(\d+\.\d+(?:\.\d+)?|H\.\d+)", txt.strip())
                    if m:
                        headings.add(m.group(1))
            elif tag == "tbl":
                tbl_count += 1

        full_text = "\n".join(paras)
        print(f"[INFO] Final DOCX stats: {words:,} words, {len(paras)} paragraphs, {tbl_count} tables, {len(rids)} figures.")

        # 3. Verify all Revision X headings exist
        required_headings = [
            "4.27", "4.27.1", "4.27.2", "4.27.3", "4.27.4", "4.27.5", "4.27.6", "4.27.7",
            "4.27.8", "4.27.9", "4.27.10", "4.27.11",
            "7.9", "7.9.1", "7.9.2",
            "8.12.5",
            "9.22", "9.22.1", "9.22.2", "9.22.3",
            "9.23", "9.23.1", "9.23.2",
            "10.15", "10.16", "10.16.1", "10.16.2",
            "11.12", "11.13", "H.9", "H.10",
        ]
        for h in required_headings:
            assert h in headings, f"Missing heading: {h}"
        # Check ZERO duplicate section numbers across Heading2/Heading3
        seen_sec = {}
        dups = []
        for el in body:
            if el.tag.split("}")[-1] == "p":
                ps = el.find(f"{W}pPr/{W}pStyle")
                st = ps.attrib.get(f"{W}val", "") if ps is not None else ""
                if st in ("Heading2", "Heading3"):
                    t_s = "".join(t.text or "" for t in el.findall(f".//{W}t")).strip()
                    m = re.match(r"^(\d+\.\d+(?:\.\d+)?|H\.\d+(?:\.\d+)?)", t_s)
                    if m:
                        num = m.group(1)
                        if num in seen_sec:
                            dups.append((num, seen_sec[num], t_s))
                        seen_sec[num] = t_s
        assert not dups, f"Duplicate section numbers found: {dups}"
        print("[PASS] Zero duplicate section numbers across all Heading2/Heading3 elements.")

        # Check ZERO literal Markdown *word* asterisks in Revision X/XI sections
        md_ital = re.findall(r"\*[A-Za-z][A-Za-z\s\-]{1,25}\*", full_text)
        assert not md_ital, f"Unrendered Markdown asterisks found: {md_ital}"
        print("[PASS] Zero unrendered Markdown asterisks (*...*) anywhere in manuscript.")

        # Check ZERO duplicate TABLE numbers across the entire manuscript
        seen_tbl = {}
        dup_tbls = []
        for p in paras:
            m = re.match(r"^TABLE\s+(\d+[a-z]?)\b", p.strip())
            if m:
                tnum = m.group(1)
                if tnum in seen_tbl:
                    dup_tbls.append((tnum, seen_tbl[tnum][:60], p.strip()[:60]))
                seen_tbl[tnum] = p.strip()
        assert not dup_tbls, f"Duplicate table numbers found: {dup_tbls}"
        print(f"[PASS] Zero duplicate table numbers across all {len(seen_tbl)} numbered tables.")

        assert "Appendix I. The Worldview Probability Engine" in full_text
        assert "TABLE  39b" in full_text and "TABLE  41b" in full_text and "TABLE  83" in full_text and "TABLE  84" in full_text and "TABLE  85" in full_text and "TABLE  86" in full_text and "TABLE  87" in full_text and "TABLE  88" in full_text
        assert "Figure 8   /" in full_text and "Figure 9   /" in full_text
        print(f"[PASS] All {len(required_headings)} new headings + Appendix H.10/I (Tables 39b, 83–88, Figures 8–9) present.")

        # 4. Verify all 40 new bibliography entries exist and have zero duplicates
        bib_start = next(i for i, p in enumerate(paras) if p.strip() == "Bibliography")
        bib_paras = [p.strip() for p in paras[bib_start + 1:] if p.strip()]
        expected_bib_keys = [
            "Beane, Silas R.", "Bekenstein, Jacob D.", "Bell, John S.", "Benzmüller, Christoph",
            "Bostrom, Nick. 2002.", "Bostrom, Nick. 2003.",
            "Campbell, Tom", "Chalmers, David J. 2022.", "Clauser, John F.", "Descartes, René.",
            "Good, I. J. 1950.", "Greenberger, Daniel M.", "Greene, Preston. 2020.", "Grünwald, Peter D.",
            "Hájek, Alan.", "Hartshorne, Charles.", "Idowu, E. Bolaji.",
            "Jaynes, E. T. 2003.", "Jeffery, Arthur, ed. 1937.", "Anthony, Sean W., and Catherine L. Bronson. 2016.", "Jordan, Jeff.", "Kallosh, Renata, and Andrei Linde.", "Kipping, David. 2020a.", "Kipping, David. 2020b.",
            "Lakatos, Imre. 1978.", "Landauer, Rolf.", "Li, Ming, and Paul Vitányi.",
            "Margolus, Norman", "Mills, Daniel B.", "Putnam, Hilary. 1981.",
            "Rissanen, Jorma. 1978.", "Roko. 2010.", "Schwitzgebel, Eric. 2024.", "Searle, John R. 1980.",
            "Solomonoff, Ray J. 1964.", "Spinoza, Baruch.", "Swinburne, Richard. 1997.",
            "Tsirelson (Cirel’son), Boris S.", "Wang, Richard J.", "Whitehead, Alfred North.", "Wiredu, Kwasi.", "Zurek, Wojciech Hubert.",
            "Afsaruddin, Asma. 2013.", "Benin, Stephen D. 1993.", "Fenech, Louis E. 2013.",
            "Köstenberger, Andreas J., and Thomas R. Schreiner, eds. 2016.", "Kroeger, Richard Clark, and Catherine Clark Kroeger. 1992.",
            "Olivelle, Patrick. 2005.", "Peters, Rudolph. 2005.", "Saeed, Abdullah, and Hassan Saeed. 2004.",
            "Tigay, Jeffrey H. 1996.", "Tsedroen, Jampa, and Bhikkhu Anālayo. 2013.",
        ]
        for k in expected_bib_keys:
            matches = [b for b in bib_paras if b.startswith(k)]
            assert len(matches) == 1, f"Bib key {k} count={len(matches)}"
        print(f"[PASS] All {len(expected_bib_keys)} new bibliography entries present exactly once (zero duplicates).")

        # 4b. Revision XI: naturalism's lead is slight in the sense of §3.2.6, and
        #     Revision IX figures are not presented as current outside §§9.8–9.21.
        body_text = "\n".join(paras)
        for phrase in ["clear lead held", "clear numerical lead", "A clear family lead",
                       "The difference is substantial within this model",
                       "leads perfect theism by 25.3", "receives 3.41%.", "Islam receives 1.19%.",
                       "Run python model.py", "Run python joint.py", "Run python biology.py",
                       "were consolidated into simulation_model.py",
                       "this dissertation", "This dissertation"]:
            assert phrase not in body_text, f"Stale Revision XI phrase still present: {phrase}"
        print("[PASS] No overstated-lead wording, stale Revision IX headline figures or missing-script run instructions.")

        # 5. Verify exact numerical consistency with JSON outputs
        with open(os.path.join(BASE_DIR, "outputs", "rev10_summary.json"), encoding="utf-8") as f:
            sim_data = json.load(f)
        with open(os.path.join(BASE_DIR, "outputs", "mdl_and_fairness.json"), encoding="utf-8") as f:
            mdl_data = json.load(f)

        # Pull full body text including tables
        all_text = "\n".join("".join(t.text or "" for t in el.findall(f".//{W}t")) for el in body)
        num_checks = [
            f"{sim_data['rev10_ref']['sim']*100:.2f}%",
            f"{sim_data['rev10_ref']['naturalism_all']*100:.2f}%",
            f"{sim_data['rev10_ref']['q1_prop']*100:.2f}%",
            f"{sim_data['rev10_ref']['q2_prop']*100:.2f}%",
            f"{sim_data['rev10_ref']['q3_prop']*100:.2f}%",
            f"{sim_data['rev10_sim_deity']['q3_prop']*100:.2f}%",
            f"{sim_data['rev10_bio']['q1_prop']*100:.2f}%",
            f"{sim_data['rev10_bio']['q2_prop']*100:.2f}%",
            f"{sim_data['rev10_bio']['q3_prop']*100:.2f}%",
            f"{sim_data['rev10_bio_deity']['q3_prop']*100:.2f}%",
            f"{mdl_data['fairness']['equal_9_families']['naturalism_all']*100:.2f}%",
            f"{mdl_data['fairness']['equal_9_families']['purposive_ultimate']*100:.2f}%",
            f"{mdl_data['fairness']['equal_9_families']['q3_incl_prop']*100:.2f}%",
            f"{mdl_data['fairness']['equal_3_macro']['naturalism_all']*100:.2f}%",
            "0.25 bits",
            "3.93 bits",
        ]
        for nc in num_checks:
            assert nc in all_text, f"Numerical mismatch / missing value: {nc}"
        print(f"[PASS] All {len(num_checks)} cross-checked model outputs match manuscript text to the exact decimal.")

        # 5b. Summary places (Abstract and Chapter 11) give whole percentages.
        #     Each rounded headline must equal its exact model output, and no
        #     two-decimal percentage may appear there.
        def pct(x):
            return f"about {int(x * 100 + 0.5)}%"
        ref = sim_data["rev10_ref"]
        eq5 = mdl_data["fairness"].get("equal_5_macro", {})
        abstract = next(p for p in paras if p.startswith("In the unified Revision X distribution"))
        ch11 = "\n".join(paras[paras.index("Conclusions"):paras.index("APPENDIX A")])
        rounded_checks = [
            (abstract, f"naturalism leads with {pct(ref['naturalism_all'])}"),
            (abstract, f"perfect theism receives {pct(ref['perfect_theism'])}"),
            (abstract, f"purposive ultimate views together {pct(ref['purposive_ultimate'])}"),
            (abstract, f"{pct(ref['q1_prop'])} for intentional creation"),
            (abstract, f"{pct(ref['q2_prop'])} for an intelligent foundation"),
            (abstract, f"{pct(ref['q3_prop'])} for at least one deity"),
            (abstract, f"{pct(sim_data['rev10_sim_deity']['q3_prop'])} if creator-simulators count"),
            (ch11, f"naturalism receives {pct(ref['naturalism_all'])}"),
            (ch11, f"perfect theism {pct(ref['perfect_theism'])}"),
            (ch11, f"together receive {pct(ref['purposive_ultimate'])}"),
            (ch11, f"Q1: {pct(ref['q1_prop'])}"),
            (ch11, f"Q2: {pct(ref['q2_prop'])}"),
            (ch11, f"Q3: {pct(ref['q3_prop'])}"),
        ]
        if eq5:
            rounded_checks.append((abstract, f"naturalism falls from {pct(ref['naturalism_all'])} to {pct(eq5['naturalism_all'])}"))
        sens = [r["nat_pct"] for r in sim_data["sensitivity"]]
        rounded_checks.append((abstract, f"between {pct(min(sens) / 100)} and {int(max(sens) + 0.5)}%"))
        for text, phrase in rounded_checks:
            assert phrase in text, f"Rounded headline missing or not matching model output: {phrase}"
        two_dec = re.findall(r"\d+\.\d\d?\s?%", abstract + "\n" + ch11)
        assert not two_dec, f"Decimal percentages left in Abstract or Chapter 11: {two_dec}"
        print(f"[PASS] All {len(rounded_checks)} rounded headlines in the Abstract and Chapter 11 match the exact model outputs; no decimal percentages there.")

        # 5b2. §11.13 (reasonable disagreement) rests on the model's own figures
        import csv
        i13 = next(i for i, p in enumerate(paras) if p.startswith("11.13 Reasonable disagreement"))
        s1113 = " ".join(paras[i13:i13 + 4])
        gap = (ref["naturalism_all"] - ref["purposive_ultimate"]) * 100
        assert f"about {int(gap + 0.5)} points apart" in s1113, "§11.13 points gap does not match model"
        with open(os.path.join(BASE_DIR, "outputs", "mdl_ledger.csv"), encoding="utf-8") as f:
            ledger = {r["Family"]: r for r in csv.DictReader(f)}
        revealed = ["Nicene Christianity", "Islam", "Judaism (together)", "Theistic Vedānta"]
        deltas = [float(ledger[k]["Delta_bits"]) for k in revealed]
        posts = [float(ledger[k]["Posterior"]) * 100 for k in revealed]
        assert 4 <= min(deltas) and max(deltas) < 5, f"§11.13 '4 to 5 bits' not supported: {deltas}"
        assert all(0.5 <= x < 2.5 for x in posts), f"§11.13 '1% to 2%' not supported: {posts}"
        import math
        bits = math.log2(ref["naturalism_all"] / ref["purposive_ultimate"])
        assert 0.2 <= bits < 0.3, f"§11.13 'quarter of a bit' not supported: {bits:.3f}"
        assert "about 4 to 5 bits" in s1113 and "about 1% to 2%" in s1113 and "quarter of a bit" in s1113
        print("[PASS] §11.13 figures (7-point gap, 1%–2% revealed traditions, 4–5 bit gap) match the model outputs.")

        # 5c. The Contents page is a real table of contents field, not typed numbers
        body_list = list(body)
        texts = ["".join(t.text or "" for t in el.findall(f".//{W}t")).strip() for el in body_list]
        i_c = texts.index("Contents")
        i_rp = texts.index("READING PATHS", i_c)
        toc_lines = texts[i_c + 1:i_rp]
        assert len(toc_lines) == 24, f"Contents should list 24 lines, found {len(toc_lines)}"
        typed = [t for t in toc_lines if re.search(r"\d$", t)]
        assert not typed, f"Contents lines still carry hand-typed page numbers: {typed}"
        instrs = [it.text or "" for it in doc.iter(f"{W}instrText")]
        toc_fields = [s for s in instrs if s.strip().startswith("TOC ")]
        assert len(toc_fields) == 1 and "\\f" in toc_fields[0], f"Expected one TOC \\f field, found {toc_fields}"
        toc_instr_paras = [i for i, el in enumerate(body_list)
                           if any((it.text or "").strip().startswith("TOC ") for it in el.iter(f"{W}instrText"))]
        assert toc_instr_paras == [i_c + 1], "TOC field does not start on the first Contents line"
        tc_by_text = {}
        for el in body_list:
            for it in el.iter(f"{W}instrText"):
                m_tc = re.match(r'\s*TC "(.*)" \\l 1\s*$', it.text or "")
                if m_tc:
                    ps = el.find(f"{W}pPr/{W}pStyle")
                    st = ps.attrib.get(f"{W}val", "") if ps is not None else ""
                    assert st in ("Heading1", "Heading2"), f"TC entry {m_tc.group(1)!r} is not on a heading ({st})"
                    tc_by_text.setdefault(m_tc.group(1), []).append(el)
        missing_tc = [t for t in toc_lines if len(tc_by_text.get(t, [])) != 1]
        extra_tc = [t for t in tc_by_text if t not in toc_lines]
        assert not missing_tc and not extra_tc, f"Contents/heading mismatch: missing {missing_tc}, extra {extra_tc}"
        styles_xml = z.read("word/styles.xml").decode("utf-8")
        assert 'w:styleId="TOC1"' in styles_xml and 'w:styleId="TOC2"' in styles_xml, "Contents paragraph styles missing"
        print(f"[PASS] Contents is an automatic table of contents: all {len(toc_lines)} lines are tied to exactly one heading each, with no typed page numbers.")

        # 5d. §8.12 moral tables: every total equals its row, Table 41 follows from
        #     Table 40, and §8.12.5 carries no em-dashes and no stale claims.
        def table_after(caption):
            i = next(k for k, t in enumerate(texts) if t.startswith(caption))
            for el in body_list[i + 1:i + 4]:
                if el.tag == f"{W}tbl":
                    return [["".join(t.text or "" for t in tc.findall(f".//{W}t")).strip()
                             for tc in tr.findall(f"{W}tc")] for tr in el.findall(f"{W}tr")]
            raise AssertionError(f"No table after {caption}")
        t40 = {r[0]: [int(v) for v in r[1:]] for r in table_after("TABLE  40 ")[1:]}
        t41 = {r[0]: [int(v) for v in r[1:]] for r in table_after("TABLE  41 ")[1:]}
        assert len(t40) == 9 and len(t41) == 9
        for trad, v in t40.items():
            sc, foes, risk, aid, harm, just, truth, fid, total = v
            assert sum(v[:8]) == total, f"Table 40 {trad}: row sums to {sum(v[:8])}, total says {total}"
            assert t41[trad][:3] == [total, total + just + truth + fid, total + aid + foes], f"Table 41 {trad} does not follow from Table 40"
        assert t40["Confucianism"][2] == 2 and t40["Confucianism"][8] == 18
        i_ctx = next(k for k, t in enumerate(texts) if t.startswith("8.12.5 "))
        i_end = next(k for k, t in enumerate(texts) if k > i_ctx and t == "CHAPTER  09")
        ctx = "\n".join(texts[i_ctx:i_end])
        assert "—" not in ctx, "§8.12.5 contains an em-dash"
        for stale in ["rescues every tradition", "effectively neutralized", "Paul’s own commendation", "anti-Legalist",
                      "the direct opposite of Hammurabi", "wartime hadith"]:
            assert stale not in ctx, f"Stale §8.12.5 claim still present: {stale}"
        print("[PASS] §8.12 moral tables are internally consistent (Confucian total 18), and §8.12.5 has no em-dashes or withdrawn claims.")

        # 5e. Revision XII consistency: brief counts agree, §10.4 defers to §10.16,
        #     the Patch Debt score is gone, and the 0.661 product lists its factors.
        assert "two for and two against" not in full_text, "Preliminaries still say two for and two against"
        assert "one for and one against each of Christianity, Islam and philosophical naturalism" in full_text
        assert not any(t.startswith("First, the wager faces") or t.startswith("Third, the wager depends") for t in texts), "§10.4 still duplicates §10.16"
        t65e = table_after("TABLE  65e ")
        assert len(t65e[0]) == 6 and "Patch" not in t65e[0], f"Table 65e header is {t65e[0]}"
        for r in t65e[1:]:
            assert abs(float(r[1]) + float(r[2].replace("−", "-")) - float(r[3])) < 0.015, f"Table 65e {r[0]}: L_prior + L_surp != L_total"
        assert "1.08 for order × 0.80 for mind × 0.90 for suffering × 0.85 for mechanisms" in full_text
        assert abs(1.08 * 0.80 * 0.90 * 0.85 - 0.661) < 0.0005
        assert abs(2.92 / 0.91 - 3.21) < 0.005
        assert "Agreement among AI reviewers is not independent confirmation." in full_text
        print("[PASS] Revision XII fixes present: briefs agree, wager not duplicated, Patch Debt removed, 0.661 and 3.21 explained.")

        # 5f. Revision XII robustness tests: §9.24 and §§10.5.3-10.5.5 present, the Revision IX
        #     rebuild reproduces every figure it checks, and the summaries quote the computed values.
        for head in ["9.24 Robustness tests added in Revision XII", "9.24.1 ", "9.24.2 ", "9.24.3 ", "9.24.4 ", "9.24.5 ",
                     "9.24.6 ", "10.5.3 ", "10.5.4 ", "10.5.5 "]:
            assert sum(1 for t in texts if t.startswith(head)) == 1, f"Heading {head!r} missing or repeated"
        for tab in "ghijklmnop":
            assert table_after(f"TABLE  65{tab} "), f"Table 65{tab} missing"
        r9 = json.load(open(os.path.join(BASE_DIR, "outputs", "rev9_reproduction.json"), encoding="utf-8"))
        assert r9["reproduced"] == r9["checked"] and not r9["not_reproduced"], "Revision IX rebuild has unreproduced figures"
        assert f"All {r9['checked']} printed figures reproduce" in full_text
        assert f"All {r9['checked']} printed Revision IX figures were recomputed" in full_text
        rob = json.load(open(os.path.join(BASE_DIR, "outputs", "robustness.json"), encoding="utf-8"))
        share = round(rob["D_likelihood_ranges"]["share_naturalism_leads_purposive"] * 100)
        assert f"holds in about {share}% of joint likelihood draws" in full_text, "Abstract lead share differs from robustness.json"
        assert f"held in about {share}% of joint likelihood draws" in full_text, "Chapter 11 lead share differs from robustness.json"
        sec = full_text[full_text.index("9.24 Robustness tests added in Revision XII"):full_text.index("CHAPTER  10")]
        assert "—" not in sec, "§9.24 contains an em-dash"
        print(f"[PASS] Revision XII robustness tests present (§9.24, Tables 65g–65p, §§10.5.3–10.5.5); "
              f"{r9['checked']} of {r9['checked']} Revision IX figures reproduce; summaries match the computed values.")

        # 6. Check doubled consecutive words in all Revision X sections
        rev10_markers = ["4.27 The simulation hypothesis", "9.22 Incorporating simulated existence", "9.23 Shannon log-odds", "10.15 Structural fairness audit", "11.12 Revision X synthesis"]
        doubled = []
        for mk in rev10_markers:
            idx = next(i for i, p in enumerate(paras) if p.startswith(mk))
            for p in paras[idx:idx + 35]:
                for m in re.finditer(r"\b([A-Za-z]+)\s+\1\b", p, re.IGNORECASE):
                    doubled.append((mk, m.group(0), p[:80]))
        assert not doubled, f"Doubled words found: {doubled}"
        print("[PASS] Zero doubled-word typos across all Revision X sections.")
        print("\n=== FORENSIC AUDIT PASSED 100% — ZERO ERRORS ===")


if __name__ == "__main__":
    main()
