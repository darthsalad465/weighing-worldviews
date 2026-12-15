"""
Generates human-sounding Neural Audiobook narration (.mp3) AND exact
millisecond word-level timestamps (.json) for Weighing Worldviews chapters
using Microsoft's Neural TTS (en-US-AndrewNeural via edge-tts, WordBoundary mode).

Output per chapter in docs/reader/audio/:
  - cXX.mp3   : Crisp 32kbps mono human neural narration (fast mobile streaming)
  - cXX.json  : Exact word-level timestamps:
                {cid, voice, duration, totalChars, words: [[t0, t1, word], ...], cues: [[t0, t1, c0, c1], ...]}
  - manifest.json : List of chapters with neural audio available

Usage:
  python reader/build_audiobook.py guide c00 c01 c02 c03 c13 c22 --force
"""

import asyncio
import json
import os
import re
import subprocess
import sys
import tempfile
from html.parser import HTMLParser
import edge_tts

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
READER_DIR = os.path.join(BASE_DIR, "docs", "reader")
CH_DIR = os.path.join(READER_DIR, "c")
AUDIO_DIR = os.path.join(READER_DIR, "audio")
os.makedirs(AUDIO_DIR, exist_ok=True)

VOICE = "en-US-AndrewNeural"
VOICE_LABEL = "Andrew (Neural)"
RATE = "+0%"


class ReadableExtractor(HTMLParser):
    """Extract readable prose blocks matching shell.html wrapSentences()."""
    SKIP_TAGS = {"table", "figure", "math", "code", "script", "style", "button"}
    BLOCK_TAGS = {"h1", "h2", "h3", "p"}
    BLOCK_CLASSES = {"call", "warn"}
    SKIP_CLASSES = {"tw", "eq", "cover", "fimg"}

    def __init__(self):
        super().__init__()
        self.skip_stack = []
        self.block_stack = []
        self.cur = []
        self.blocks = []

    def handle_starttag(self, tag, attrs):
        ad = dict(attrs)
        cls = set(ad.get("class", "").split())
        if self.skip_stack:
            self.skip_stack.append(tag)
            return
        if tag in self.SKIP_TAGS or (cls & self.SKIP_CLASSES):
            self.skip_stack.append(tag)
            return
        if tag in self.BLOCK_TAGS or (cls & self.BLOCK_CLASSES):
            if self.cur:
                self._flush()
            self.block_stack.append(tag)

    def handle_endtag(self, tag):
        if self.skip_stack:
            self.skip_stack.pop()
            return
        if self.block_stack and tag == self.block_stack[-1]:
            self._flush()
            self.block_stack.pop()

    def handle_data(self, data):
        if not self.skip_stack and self.block_stack:
            self.cur.append(data)

    def _flush(self):
        txt = re.sub(r"\s+", " ", "".join(self.cur)).strip()
        self.cur = []
        if len(txt) > 1:
            self.blocks.append(txt)


def split_sentences(text):
    segs = re.findall(r'[^.!?]+(?:[.!?]+["”’)\]]*|$)', text)
    if not segs:
        return [text]
    merged = []
    abbr = re.compile(r'(?:§\d+|Dr|Mr|Mrs|Ms|St|Prof|vs|cf|e\.g|i\.e|al|Vol|No|Fig|Ch|App|\d)\.\s*$', re.I)
    for seg in segs:
        if merged and abbr.search(merged[-1]):
            merged[-1] += seg
        else:
            merged.append(seg)
    return [s.strip() for s in merged if s.strip()]


def norm_len(s):
    return len(re.sub(r"[^a-z0-9]", "", s.lower()))


def extract_guide_sentences():
    guide_path = os.path.join(BASE_DIR, "docs", "guide.html")
    html = open(guide_path, encoding="utf-8").read()
    m = re.search(r'<main class="wrap" id="guide-root">(.*?)</main>', html, re.S)
    body = m.group(1) if m else html
    body = re.sub(r'<div class="cover-links">.*?</div>', '', body, flags=re.S)
    body = re.sub(r'<figcaption>.*?</figcaption>', '', body, flags=re.S)
    body = re.sub(r'<div class="art-plate">.*?</div>', '', body, flags=re.S)

    class GuideExtractor(HTMLParser):
        BLOCK_TAGS = {"h1", "h2", "p", "li"}
        BLOCK_CLASSES = {"callout", "warn-box"}
        SKIP_TAGS = {"script", "style", "button"}

        def __init__(self):
            super().__init__()
            self.skip = []
            self.blk = []
            self.cur = []
            self.blocks = []

        def handle_starttag(self, tag, attrs):
            cls = set(dict(attrs).get("class", "").split())
            if self.skip:
                self.skip.append(tag); return
            if tag in self.SKIP_TAGS:
                self.skip.append(tag); return
            if tag in self.BLOCK_TAGS or (cls & self.BLOCK_CLASSES):
                if self.cur:
                    self._flush()
                self.blk.append(tag)

        def handle_endtag(self, tag):
            if self.skip:
                self.skip.pop(); return
            if self.blk and tag == self.blk[-1]:
                self._flush()
                self.blk.pop()

        def handle_data(self, data):
            if not self.skip and self.blk:
                self.cur.append(data)

        def _flush(self):
            t = re.sub(r"\s+", " ", "".join(self.cur)).strip()
            self.cur = []
            if len(t) > 1:
                self.blocks.append(t)

    ge = GuideExtractor()
    ge.feed(body)
    ge._flush()
    sents = []
    for blk in ge.blocks:
        sents.extend(split_sentences(blk))
    return sents


def extract_chapter_sentences(cid):
    if cid == "guide":
        return extract_guide_sentences()
    with open(os.path.join(CH_DIR, f"{cid}.json"), encoding="utf-8") as f:
        ch = json.load(f)
    p = ReadableExtractor()
    p.feed(ch["html"])
    p._flush()
    sents = []
    for blk in p.blocks:
        sents.extend(split_sentences(blk))
    return sents


def clean_for_speech(s):
    s = s.replace("§", "Section ")
    s = s.replace("—", ", ").replace("–", " to ")
    s = s.replace("×", " times ").replace("≈", " approximately ")
    s = s.replace("ρ", "rho ").replace("Λ", "Lambda ")
    s = s.replace("≤", " less than or equal to ").replace("≥", " greater than or equal to ")
    return re.sub(r"\s+", " ", s).strip()


async def synth_batch(text, retries=4):
    last_err = None
    for attempt in range(retries):
        try:
            comm = edge_tts.Communicate(text, VOICE, rate=RATE, boundary="WordBoundary")
            audio = bytearray()
            words = []
            last_end = 0.0
            async for ev in comm.stream():
                if ev["type"] == "audio":
                    audio.extend(ev["data"])
                elif ev["type"] == "WordBoundary":
                    t0 = ev["offset"] / 1e7
                    t1 = (ev["offset"] + ev["duration"]) / 1e7
                    words.append((t0, t1, ev["text"]))
                    if t1 > last_end:
                        last_end = t1
            if not audio:
                raise RuntimeError("Empty audio returned")
            dur = last_end if last_end > 0.1 else (len(audio) / 6000.0)
            return bytes(audio), dur, words
        except Exception as e:
            last_err = e
            await asyncio.sleep(1.5 * (attempt + 1))
    raise last_err


def get_mp3_duration(path):
    try:
        out = subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", path],
            stderr=subprocess.DEVNULL, text=True
        ).strip()
        return float(out)
    except Exception:
        return None


async def synth_chapter(cid):
    mp3_path = os.path.join(AUDIO_DIR, f"{cid}.mp3")
    json_path = os.path.join(AUDIO_DIR, f"{cid}.json")
    sents = extract_chapter_sentences(cid)
    if not sents:
        print(f"[{cid}] No readable text, skipping.")
        return

    batches = []
    cur_batch, cur_len = [], 0
    char_cursor = 0
    for s in sents:
        nlen = max(1, norm_len(s))
        sp = clean_for_speech(s)
        c0 = char_cursor
        c1 = char_cursor + nlen
        char_cursor = c1
        if cur_batch and cur_len + len(sp) > 1400:
            batches.append(cur_batch)
            cur_batch, cur_len = [], 0
        cur_batch.append((s, sp, c0, c1))
        cur_len += len(sp) + 1
    if cur_batch:
        batches.append(cur_batch)

    total_chars = char_cursor

    sem = asyncio.Semaphore(5)
    async def run_one(bi, batch):
        text = " ".join(sp for _, sp, _, _ in batch)
        async with sem:
            data, dur, wlist = await synth_batch(text)
            return bi, batch, data, dur, wlist

    results = await asyncio.gather(*(run_one(i, b) for i, b in enumerate(batches)))
    results.sort(key=lambda x: x[0])

    cues = []
    all_words = []
    time_offset = 0.0
    with tempfile.TemporaryDirectory() as tmp:
        list_file = os.path.join(tmp, "concat.txt")
        lines = []
        for bi, batch, data, est_dur, wlist in results:
            seg_path = os.path.join(tmp, f"seg_{bi:04d}.mp3")
            with open(seg_path, "wb") as sf:
                sf.write(data)
            real_dur = get_mp3_duration(seg_path) or est_dur
            lines.append(f"file '{seg_path.replace(os.sep, '/')}'\n")

            # Record exact millisecond WordBoundary timestamps shifted by exact MP3 segment offset!
            for wt0, wt1, wtxt in wlist:
                all_words.append([round(time_offset + wt0, 2), round(time_offset + wt1, 2), wtxt])

            total_sp = max(1, sum(len(sp) for _, sp, _, _ in batch))
            acc = 0.0
            for _, sp, c0, c1 in batch:
                sdur = real_dur * (len(sp) / total_sp)
                cues.append([round(time_offset + acc, 2), round(time_offset + acc + sdur, 2), c0, c1])
                acc += sdur
            time_offset += real_dur

        with open(list_file, "w", encoding="utf-8") as lf:
            lf.writelines(lines)

        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", list_file,
             "-ac", "1", "-ar", "24000", "-b:a", "32k", mp3_path],
            check=True
        )

    final_dur = get_mp3_duration(mp3_path) or time_offset
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump({
            "cid": cid,
            "voice": VOICE_LABEL,
            "duration": round(final_dur, 2),
            "totalChars": total_chars,
            "words": all_words,
            "cues": cues,
        }, f, separators=(",", ":"))

    mb = os.path.getsize(mp3_path) / (1024 * 1024)
    jkb = os.path.getsize(json_path) / 1024
    print(f"[{cid}] OK: {len(all_words)} exact words | {final_dur/60:.1f} min | {mb:.2f} MB mp3 | {jkb:.0f} KB json")


def write_manifest():
    avail = sorted(f[:-4] for f in os.listdir(AUDIO_DIR) if f.endswith(".mp3"))
    with open(os.path.join(AUDIO_DIR, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump({"voice": VOICE_LABEL, "chapters": avail}, f)
    print(f"Manifest updated: {len(avail)} neural audio chapters ({', '.join(avail)})")


async def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    force = "--force" in sys.argv[1:]
    if not args or "--all" in sys.argv[1:]:
        targets = sorted(f[:-5] for f in os.listdir(CH_DIR) if f.endswith(".json") and f != "c23.json")
    else:
        targets = args

    for cid in targets:
        mp3_path = os.path.join(AUDIO_DIR, f"{cid}.mp3")
        json_path = os.path.join(AUDIO_DIR, f"{cid}.json")
        if os.path.exists(mp3_path) and os.path.exists(json_path) and not force:
            print(f"[{cid}] Already exists, skipping.")
            continue
        await synth_chapter(cid)

    write_manifest()


if __name__ == "__main__":
    asyncio.run(main())
