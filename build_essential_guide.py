"""
Builds Weighing Worldviews: The Essential Guide (Accessible Companion & Printable Booklet)
Output:
  - docs/guide.html
  - Weighing_Worldviews_Essential_Guide.html (standalone with embedded artwork)

Features:
  - All 11 museum-grade chapter artworks + theme-reactive Light/Sepia/Dark cover centerpiece
  - Key explanatory diagrams (Bayesian flow, Human-scale cosmic odds, Timelines, Five-Family Flip, etc.)
  - Faithful, plain-English ~15-minute companion faithful to Revision XII
  - Human Neural Audiobook (reader/audio/guide.mp3 + guide.json) with Focus Mode word-by-word highlight
  - 12-language live translation, persistent Highlights & Comments, Custom Color Studio, Print Booklet mode
"""

import base64
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FIG_DIR = os.path.join(BASE_DIR, "figures")
DOCS_DIR = os.path.join(BASE_DIR, "docs")
STUDIO_JS_PATH = os.path.join(BASE_DIR, "reader", "studio.js")


def img_b64(fname):
    p = os.path.join(FIG_DIR, fname)
    with open(p, "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode("ascii")


def art_plate(fname, alt):
    return f'<div class="art-plate"><img src="{img_b64(fname)}" alt="{alt}" loading="lazy"></div>'


def diagram_fig(fname, caption):
    return f'<figure class="diag"><img src="{img_b64(fname)}" alt="{caption}" loading="lazy"><figcaption>{caption}</figcaption></figure>'


def build():
    with open(STUDIO_JS_PATH, encoding="utf-8") as f:
        studio_js = f.read()

    cov_light = img_b64("cover_perfected.png")
    cov_sepia = img_b64("cover_sepia.png")
    cov_dark = img_b64("cover_dark.png")

    sections_html = f"""
<header class="cover" id="top">
  <div class="cover-art">
    <img class="cov-img cov-light" src="{cov_light}" alt="Weighing Worldviews engraving">
    <img class="cov-img cov-sepia" src="{cov_sepia}" alt="Weighing Worldviews sepia engraving">
    <img class="cov-img cov-dark" src="{cov_dark}" alt="Weighing Worldviews dark engraving">
  </div>
  <div class="eyebrow">ACCESSIBLE COMPANION &amp; POCKET EDITION · REVISION XII</div>
  <h1>Weighing Worldviews</h1>
  <p class="subtitle">The Essential Guide — Everything Critical from the 150,000-Word Monograph, Clearly Explained in Plain Language</p>
  <p class="byline">By <strong>Jack Broda</strong> (with AI research &amp; adversarial critique) · ~15-Minute Read · Printable Booklet</p>
  <div class="cover-links">
    <a class="clink pri" href="index.html">📖 Full Interactive Monograph</a>
    <a class="clink" href="reader/">📱 Phone Reader</a>
    <a class="clink" href="atlas.html">🧭 Visual Atlas</a>
    <a class="clink" href="engine.html">⚡ Live Calculator</a>
  </div>
</header>

<section class="card intro-box" id="s0">
  <h2>What This Booklet Is (and Isn't)</h2>
  <p>The full edition of <em>Weighing Worldviews</em> is a 150,000-word comparative monograph with 106 tables and over 450 references. This <strong>Essential Guide</strong> distills every critical argument, number, caveat, and piece of artwork from all eleven chapters into a clear, readable companion that any curious person can finish in one sitting.</p>
  <p>Nothing important is hidden or softened here. This project was built by a curious non-specialist exploring consciousness, meaning, and truth with substantial help from artificial intelligence systems. It has <strong>two paired goals</strong>: first, to give everyday readers a fair, transparent map of the strongest arguments for and against the world's major worldviews; and second, to run an open <strong>AI experiment</strong> to see how AI systems rank worldviews when forced to argue both sides using publicly available evidence.</p>
  <div class="callout"><strong>Important honesty rule:</strong> The percentages in this book are <em>not</em> objective measurements of cosmic reality. Nobody can put God or the universe in a laboratory scale. Think of the numbers as a transparent scoreboard showing what happens when you plug specific starting assumptions and evidence weights into Bayes's theorem—and you can change any slider yourself in the Live Calculator.</div>
</section>

<section class="chap" id="c1">
  {art_plate("art_ch01.png", "Chapter 1 artwork — scales and cosmic inquiry")}
  <div class="ch-tag">CHAPTER 1 · INTRODUCTION</div>
  <h2>1. Asking the Biggest Question Without Rigging the Deck</h2>
  <p>Most debates about God and reality collapse into a false two-way fight: a single version of religion versus a single version of atheism. <em>Weighing Worldviews</em> refuses that shortcut. Instead, it tests <strong>23 distinct worldview branches across 9 major families</strong>—including physicalist naturalism, Russellian panpsychism, naturalistic simulation, deism, a limited cosmic mind, classical perfect theism (split across Judaism, five sub-branches of Christianity, Islam, Theistic Vedānta, Sikhism, Bahá'í, LDS, and non-revealed theism), impersonal idealism (including Advaita Vedānta), axiarchism, traditional Buddhism, Jainism, and a permanent <strong>9% "Unconceived Alternatives"</strong> slot for possibilities human minds have not even imagined yet.</p>
  <p>The author discloses upfront that he is a practicing Catholic. Rather than pretending to be a neutral robot, the book states that standpoint openly and builds strict mathematical guardrails so personal faith cannot quietly tilt the scoreboard—in fact, in the baseline ledger, naturalism finishes slightly ahead of theism.</p>
</section>

<section class="chap" id="c2">
  {art_plate("art_ch02.png", "Chapter 2 artwork — library of philosophical debates")}
  <div class="ch-tag">CHAPTER 2 · THE DEBATES THIS WORK DRAWS ON</div>
  <h2>2. Standing on Five Centuries of Serious Thought</h2>
  <p>Before assigning a single number, Chapter 2 maps the real scholarly debates behind every topic so no tradition is reduced to a caricature. On the existence of God and cosmology, it engages classical thinkers like Thomas Aquinas and David Hume alongside modern philosophers like Richard Swinburne, Graham Oppy, Philip Goff, and Nick Bostrom.</p>
  <p>On religious history, it draws on mainstream critical scholarship—not partisan blogs—across New Testament studies, early Islamic manuscript research, Jewish archaeology, and Asian philosophical traditions. Every side is presented in its <strong>strongest</strong> form ("steel-manned") before being tested.</p>
</section>

<section class="chap" id="c3">
  {art_plate("art_ch03.png", "Chapter 3 artwork — compass, astrolabe, and Bayesian balance")}
  <div class="ch-tag">CHAPTER 3 · METHOD</div>
  <h2>3. How Bayesian Weighing Works in Plain English</h2>
  <p>Bayesian reasoning is just disciplined common sense written in math. You start with your <strong>prior</strong> (how plausible a worldview seems before looking at a specific clue, factoring in simplicity and coherence). Then, for each piece of public evidence—cosmic order, consciousness, suffering, divine hiddenness, biology, and history—you ask one simple question: <em>"How much more or less expected is this clue if Worldview A is true than if Worldview B is true?"</em></p>
  {diagram_fig("fig0_bayesian_flow.png", "Figure 0: How starting assumptions (priors) multiply by public evidence weights to produce updated worldview scores.")}
  <p>Multiply the starting odds by the evidence weights and you get the updated score. Because every weight comes from human and AI judgment calls rather than laboratory instruments, all headline summaries in Revision XII are intentionally rounded to whole percentages so readers never mistake transparent reasoning for fake precision.</p>
</section>

<section class="chap" id="c4">
  {art_plate("art_ch04.png", "Chapter 4 artwork — cosmos, double helix, and consciousness")}
  <div class="ch-tag">CHAPTER 4 · EXISTENCE, ORDER, MIND, BIOLOGY &amp; SIMULATION</div>
  <h2>4. Why Anything Exists, Cosmic Odds, Mind, Life, and Simulation</h2>
  <p><strong>Why is there something rather than nothing?</strong> Physicalism takes the universe (or a multiverse) as an unexplained starting fact. Purposive worldviews explain the universe through a necessary mind or foundation, but then face the question of why that mind exists and acts the way it does. Fine-tuning of cosmic constants—most famously the vacuum energy tuned to roughly <strong>1 part in 10<sup>120</sup></strong>—gives purposive worldviews a real positive lift, though a naturalistic multiverse lowers that lift sharply if you think a multiverse is plausible.</p>
  {diagram_fig("fig1d_human_scale_intuition.png", "Figure 1d: Visualizing cosmic fine-tuning and personal existence odds at human scale.")}
  <p><strong>Why your personal odds of being born don't prove a miracle by themselves:</strong> The odds that your exact parents met and produced your exact DNA are astronomically tiny (roughly 1 in 400 trillion per pairing, and vastly smaller across generations). Chapter 4 proves why this <em>retrospective specificity cancels out</em>: every possible person had equally tiny odds, just like every ticket in a massive lottery has a 1-in-a-billion chance, yet someone still wins. Tiny odds only point to intention when the target is independently special—like life-permitting physics—rather than picked after the fact.</p>
  <p><strong>Consciousness and Biology:</strong> Explaining how physical brain activity produces inner conscious experience (the "hard problem") remains a genuine hurdle for strict physicalism, giving a noticeable lift to Russellian panpsychism, idealism, and theism. By contrast, modern evolutionary biology explains complex organs like eyes and molecular motors through gradual, testable pathways—so biological complexity does not force miraculous intervention, though evolutionary theism remains compatible with a creator working through natural law.</p>
  <p><strong>The Simulation Hypothesis:</strong> Chapter 4 also gives Nick Bostrom's simulation argument a full, fair audit—examining David Kipping's Bayesian analysis, physical computing ceilings, and quantum decoherence. Even if our universe were a simulation, a finite programmer in a physical base reality is <em>not</em> the same thing as an ultimate, infinite Creator. That is why the book separates "Was our universe intentionally made?" from "Does ultimate reality have a divine foundation?"</p>
  {diagram_fig("fig6_simulation_sensitivity.png", "Figure 6: How varying the starting probability of the Simulation Hypothesis shifts the three headline questions.")}
</section>

<section class="chap" id="c5">
  {art_plate("art_ch05.png", "Chapter 5 artwork — early Christian manuscript, olive branch, and sacred geometry")}
  <div class="ch-tag">CHAPTER 5 · CHRISTIANITY</div>
  <h2>5. Christianity: Jesus, Early Testimony, and Material Claims</h2>
  <p>Chapter 5 examines Christianity with the same historical discipline applied to every other tradition. Virtually all historians agree that Jesus of Nazareth lived, was baptized by John, taught in Galilee, and was crucified under Pontius Pilate. Within roughly twenty years of the crucifixion, Paul records an early creed (1 Corinthians 15) claiming that Jesus died, was buried, and appeared to Peter, the Twelve, and others.</p>
  {diagram_fig("fig1f_christian_timeline.png", "Figure 1f: Timeline of earliest Christian sources relative to the crucifixion of Jesus.")}
  <p>Because believers disagree on how tightly to bind Christianity to biblical inerrancy or specific creeds, the model splits Christianity into <strong>five distinct sub-branches</strong>—from minimal divine vindication up to strict Nicene inerrancy. Early testimony gives Christianity a positive historical lift relative to generic theism, while tensions such as the timing language in Mark 13 and the gap between historical evidence and miraculous proof keep its probability modest. Modern material claims like the Shroud of Turin and Eucharistic miracles are examined in detail in Appendix D and found to lack independent, chain-of-custody verification.</p>
</section>

<section class="chap" id="c6">
  {art_plate("art_ch06.png", "Chapter 6 artwork — classical Islamic geometric star, crescent, and calligraphic scroll")}
  <div class="ch-tag">CHAPTER 6 · ISLAM</div>
  <h2>6. Islam: Muhammad, the Qur'an, and Revelation</h2>
  <p>Chapter 6 applies the exact same evidentiary lens to Islam. Muhammad is a solidly attested 7th-century historical figure, and early Qur'anic manuscripts (including the Birmingham and Tübingen folios and the rapid Uthmanic standardization) confirm remarkable textual stability of the Arabic consonantal skeleton very close to the Prophet's lifetime.</p>
  {diagram_fig("fig1g_quran_timeline.png", "Figure 1g: Timeline of early Qur'anic preservation and historical attestation.")}
  <p>At the same time, the book tests Islam's strongest evidential claims carefully: Sura 30's Byzantine victory passage cannot be independently verified as pre-event from surviving dated manuscripts, and the historical consensus that Jesus was crucified creates real tension with the dominant classical reading of Qur'an 4:157 (even when generous partial weight is given to the minority "agency" reading). Islam therefore remains a coherent, respected monotheistic contender in the 1%–2% revealed-tradition cluster alongside Christianity and Judaism.</p>
</section>

<section class="chap" id="c7">
  {art_plate("art_ch07.png", "Chapter 7 artwork — menorah, lotus, dharma wheel, and global sacred motifs")}
  <div class="ch-tag">CHAPTER 7 · JUDAISM, HINDU TRADITIONS, BUDDHISM &amp; GLOBAL PATHS</div>
  <h2>7. Judaism, Hindu Traditions, Buddhism, Jainism, and Beyond</h2>
  <p>A fair worldview comparison cannot stop at Christianity and Islam. Chapter 7 evaluates <strong>Judaism</strong> (splitting Classical literalist history from Moderate historical Judaism), <strong>Hindu traditions</strong> (separating non-dual Advaita Vedānta from personal Theistic Vedānta), <strong>Traditional Buddhism</strong> (which teaches dependent origination without a creator God), <strong>Jainism</strong>, <strong>Sikhism</strong>, <strong>Bahá'í</strong>, and <strong>Latter-day Saints (LDS)</strong>.</p>
  <p>It also maps five major global metaphysical traditions—<strong>Spinozistic pantheism</strong>, <strong>Whiteheadian process panentheism</strong>, <strong>classical Daoism</strong>, <strong>Confucian <em>Tian</em></strong>, and <strong>African high-god traditions</strong> (such as Yoruba <em>Olodumare</em> and Akan <em>Onyame</em>)—explaining honestly where they align with the 23-branch ledger and where they resist Western boxes. Buddhism and Jainism are held to the same scientific yardstick as everyone else, including the tension between personal rebirth/karma and brain-dependent memory.</p>
</section>

<section class="chap" id="c8">
  {art_plate("art_ch08.png", "Chapter 8 artwork — natural world, lightning, human conscience, and ancient scrolls")}
  <div class="ch-tag">CHAPTER 8 · NATURALISM, SUFFERING, HIDDENNESS &amp; MORALITY IN CONTEXT</div>
  <h2>8. Naturalism Tested, Suffering, Hiddenness, and Fair Moral Context</h2>
  <p><strong>Naturalism's strongest card</strong> is its unbroken track record: across physics, chemistry, astronomy, biology, and neuroscience, impersonal natural laws have explained phenomenon after phenomenon without a single verified supernatural interruption. <strong>Theism's hardest hurdles</strong> are the sheer scale of natural and animal suffering across millions of years of evolution, plus "divine hiddenness"—the fact that millions of sincere, open-minded seekers genuinely do not perceive God.</p>
  <p><strong>Skeptical theism</strong> argues that an infinite God's moral reasons would naturally lie beyond human comprehension (like the Book of Job). Chapter 8 grants that this softens the suffering objection—but shows that it cuts symmetrically: if God's motives are completely unreadable to us, it also becomes harder to predict what kind of world or revelation God would give.</p>
  <p>A modern analogy: engineers can build a language model without being able to explain every answer it gives. That helps illustrate why limited understanding is compatible with knowing something. It does not show that a creator exists or that suffering has a good purpose.</p>
  <p><strong>Morality in Context (§8.12.5):</strong> People often attack rival religions by cherry-picking harsh ancient verses out of context. Chapter 8 refuses that tactic. Every tradition's difficult texts—whether biblical conquest narratives, Qur'anic wartime verses, Hindu caste texts, or secular utilitarian extremes—are examined by <strong>time, place, genre, author, and intended audience</strong> uniformly across all nine traditions.</p>
  {diagram_fig("fig1h_moral_profiles.png", "Figure 1h: Comparative moral and ethical profiles evaluated with uniform historical and literary context.")}
</section>

<section class="chap" id="c9">
  {art_plate("art_ch09.png", "Chapter 9 artwork — celestial balance weaving mathematics and philosophy")}
  <div class="ch-tag">CHAPTER 9 · SYNTHESIS &amp; RESULTS</div>
  <h2>9. Putting It All Together — And the Ranking Flip</h2>
  <p>Because "Does God exist?" actually bundles three different questions together, Chapter 9 separates them cleanly:</p>
  <ul>
    <li><strong>Q1 — Was our observable universe intentionally created?</strong> ~<strong>43%</strong> (includes purposive ultimate reality plus naturalistic simulation).</li>
    <li><strong>Q2 — Does ultimate reality have an intelligent Creator foundation?</strong> ~<strong>40%</strong> (excludes finite physical simulators).</li>
    <li><strong>Q3 / Q3* — Does at least one deity exist?</strong> ~<strong>43%</strong> excluding simulators (~<strong>46%</strong> if finite simulators count).</li>
  </ul>
  {diagram_fig("fig5_three_questions.png", "Figure 5: How separating Q1, Q2, and Q3 clarifies the baseline scoreboard.")}
  <p>In the <strong>baseline ledger</strong>, all forms of <strong>Naturalism</strong> combine to ~<strong>43%</strong> (a slight lead), <strong>Purposive Ultimate Reality</strong> sits at ~<strong>36%</strong> (with Perfect Theism at ~<strong>19%</strong>), Impersonal/Eastern frameworks hold the remaining share, and every single specific revealed religion lands around <strong>1%–2%</strong> (Buddhism ~2%, Judaism ~2%, Nicene Christianity ~1%, Islam ~1%, Theistic Vedānta ~1%).</p>
  <div class="callout"><strong>The single most important finding of the entire book:</strong> When you remove the baseline's starting-odds grouping and give each of the <strong>five major worldview families</strong> an equal 20% starting share (Naturalism, Perfect Theism, Deism/Limited Purpose, Impersonal/Idealist, and Eastern Non-Theistic), <strong>the ranking flips completely</strong>: Purposive Ultimate Reality takes the lead (~44%) over Naturalism (~32%).</div>
  {diagram_fig("fig7b_five_family_flip.png", "Figure 7b: The Equal-5 Macro-Family fairness test — changing how starting probabilities are grouped flips the lead.")}
  <p>Finally, a <strong>100,000-run Monte Carlo stress test</strong> (Appendix I) shakes the inputs across wide, correlated philosophical disagreements. Under narrow assumptions, 0% of runs reach dogmatic certainty (&gt;95% or &lt;5%); even under wide correlated assumptions, fewer than 3% cross 95%. Public evidence simply does not justify tribal arrogance on either side.</p>
  {diagram_fig("fig8_monte_carlo_and_ladder.png", "Figure 8: 100,000-run Monte Carlo sensitivity analysis and the Nine-Level Proposition Ladder.")}
</section>

<section class="chap" id="c10">
  {art_plate("art_ch10.png", "Chapter 10 artwork — mirror of self-critique, scales, and honest inquiry")}
  <div class="ch-tag">CHAPTER 10 · OBJECTIONS, FAIRNESS &amp; PASCAL'S WAGER</div>
  <h2>10. Testing the Book's Own Biases (and Pascal's Wager)</h2>
  <p>Chapter 10 turns the microscope back on the book itself. It openly admits three real limits: (1) filtering for public, third-person evidence naturally favors scientific naturalism over contemplative or mystical traditions; (2) Christianity and Islam receive deeper historical chapters than Eastern traditions; and (3) this work was drafted and stress-tested by AI systems without a university dissertation committee or human specialist peer review.</p>
  <p>On <strong>Pascal's Wager</strong> ("bet on God because infinite heaven outweighs finite cost"), Chapter 10 explains the classic <em>Many-Gods</em> problem: when multiple mutually exclusive religions each promise infinite reward and threaten infinite loss, simple expected-value math hits an undefined infinity-minus-infinity tie—so practical faith still depends on honest judgment, not a mathematical trick.</p>
  <div class="warn-box">
    <strong>Optional Thought-Experiment Note — Roko's Basilisk (Strict Side Note):</strong> Readers sensitive to existential or anxious thought experiments may skip this box. In Section 10.16, the full book briefly notes "Roko's Basilisk"—a modern internet thought experiment imagining a future superintelligent AI punishing people who didn't help create it. It is included purely because the author finds it an interesting modern echo of Pascal's Wager; it adds no real weight to the worldview ledger and collapses under the exact same symmetry (an "Anti-Basilisk" AI that punishes anyone who <em>does</em> build it is equally imaginable).
  </div>
</section>

<section class="chap" id="c11">
  {art_plate("art_ch11.png", "Chapter 11 artwork — open horizon of sunrise, stars, and quiet humility")}
  <div class="ch-tag">CHAPTER 11 · CONCLUSIONS</div>
  <h2>11. The Deepest Lesson: Humility and Mutual Respect</h2>
  <p>What does <em>Weighing Worldviews</em> show? Readers can weigh the same public evidence differently, and the tests identify which assumptions can reverse the result:</p>
  <div class="callout"><strong>Two smart, honest people looking at the exact same universe can coherently land on different major worldviews.</strong> The publicly available evidence does not make a thoughtful religious believer irrational—and it does not make a thoughtful naturalist blind. Because reasonable changes in starting assumptions flip the lead, the wisest posture on ultimate questions is <strong>intellectual humility, curiosity, and mutual respect</strong> rather than tribal certainty.</div>
  <p><strong>A Fun Bonus in Appendix I.4 (Strictly Extra):</strong> Just for fun, the full monograph includes a tiny local quantum computer simulator benchmark—running a genuine 2-qubit CHSH Bell entanglement test (scoring <code>S = 2.825</code>, beating the classical limit of 2.0) and showing how storing a full dense quantum statevector hits a memory wall around 262–266 qubits. It is clearly marked as a playful extra illustrating one simulation method's cost, not a proof about reality.</p>
  {diagram_fig("fig9_quantum_wall.png", "Figure 9 (Bonus Extra): Dense quantum statevector memory scaling from Appendix I.4.")}
  <p class="blessing"><em>God bless you all.</em></p>
</section>
"""

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Weighing Worldviews — The Essential Guide (Revision XII)</title>
<style>
  :root {{
    --bg: #FCFBF8; --ink: #1C2631; --soft: #5A6776; --acc: #1F6F78; --acc2: #B36E3B;
    --panel: #F3F1EC; --line: #DDD8CE; --navy: #0F2437; --maxw: 48rem;
  }}
  html[data-theme="sepia"] {{
    --bg: #F4ECD8; --ink: #2B2118; --soft: #6C5845; --acc: #7A4B22; --acc2: #9C5A25;
    --panel: #EAE0C7; --line: #D5C5A3; --navy: #3D2512;
  }}
  html[data-theme="dark"] {{
    --bg: #111820; --ink: #E3E8ED; --soft: #96A5B5; --acc: #5CB8C1; --acc2: #E2A45B;
    --panel: #192430; --line: #283645; --navy: #E3E8ED;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; background: var(--bg); color: var(--ink);
    font: 18px/1.72 Georgia, "Iowan Old Style", "Palatino Linotype", serif;
    -webkit-font-smoothing: antialiased;
  }}
  .topbar {{
    position: sticky; top: 0; z-index: 300;
    background: color-mix(in srgb, var(--bg) 90%, transparent);
    -webkit-backdrop-filter: blur(14px); backdrop-filter: blur(14px);
    border-bottom: 1px solid var(--line);
    padding: 8px 14px; display: flex; flex-wrap: wrap; align-items: center; gap: 7px;
    font-family: Inter, "Segoe UI", system-ui, sans-serif;
  }}
  .tb-brand {{ font-weight: 800; font-size: 14.5px; color: var(--navy); margin-right: auto; letter-spacing: -0.01em; }}
  .tb-btn {{
    background: var(--panel); color: var(--ink); border: 1px solid var(--line);
    border-radius: 9px; padding: 6px 11px; font-size: 12.5px; font-weight: 600; cursor: pointer;
    display: inline-flex; align-items: center; gap: 5px;
  }}
  .tb-btn:hover {{ filter: brightness(0.96); }}
  .tb-btn.on {{ background: var(--acc); color: #fff; border-color: transparent; }}
  html[data-theme="dark"] .tb-btn.on {{ color: #0d1a1b; }}
  .wrap {{ max-width: var(--maxw); margin: 0 auto; padding: 24px 20px 110px; }}
  .cover {{ text-align: center; padding: 18px 0 32px; border-bottom: 1px solid var(--line); margin-bottom: 30px; }}
  .cover-art {{ max-width: 560px; margin: 0 auto 18px; border-radius: 14px; overflow: hidden; box-shadow: 0 12px 34px rgba(0,0,0,0.12); }}
  .cov-img {{ display: none; width: 100%; height: auto; }}
  html:not([data-theme="sepia"]):not([data-theme="dark"]) .cov-light {{ display: block; }}
  html[data-theme="sepia"] .cov-sepia {{ display: block; }}
  html[data-theme="dark"] .cov-dark {{ display: block; }}
  .eyebrow {{ font: 700 11.5px/1.3 Inter, system-ui, sans-serif; letter-spacing: 0.12em; color: var(--acc); text-transform: uppercase; margin-bottom: 8px; }}
  .cover h1 {{ font-size: clamp(2rem, 5vw, 2.9rem); line-height: 1.12; margin: 0 0 10px; color: var(--navy); }}
  .subtitle {{ font-size: 1.12rem; color: var(--soft); max-width: 38rem; margin: 0 auto 10px; line-height: 1.5; }}
  .byline {{ font: 500 13.5px/1.4 Inter, system-ui, sans-serif; color: var(--soft); margin: 0 0 18px; }}
  .cover-links {{ display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; font-family: Inter, system-ui, sans-serif; }}
  .clink {{
    text-decoration: none; padding: 8px 14px; border-radius: 10px; font-size: 13px; font-weight: 600;
    background: var(--panel); color: var(--ink); border: 1px solid var(--line);
  }}
  .clink.pri {{ background: var(--acc); color: #fff; border-color: transparent; }}
  html[data-theme="dark"] .clink.pri {{ color: #0d1a1b; }}
  .card, .chap {{ margin: 0 0 42px; }}
  .intro-box {{ background: var(--panel); border: 1px solid var(--line); border-radius: 16px; padding: 22px 24px; }}
  .ch-tag {{ font: 700 11.5px/1.2 Inter, system-ui, sans-serif; letter-spacing: 0.1em; color: var(--acc2); text-transform: uppercase; margin: 16px 0 4px; }}
  h2 {{ font-size: 1.55rem; line-height: 1.25; color: var(--navy); margin: 4px 0 14px; }}
  p {{ margin: 0 0 15px; }}
  ul {{ margin: 0 0 16px; padding-left: 1.4em; }}
  li {{ margin-bottom: 8px; }}
  .art-plate {{ margin: 0 0 14px; border-radius: 14px; overflow: hidden; border: 1px solid var(--line); box-shadow: 0 8px 24px rgba(0,0,0,0.08); background: #fff; }}
  .art-plate img {{ display: block; width: 100%; height: auto; }}
  figure.diag {{ margin: 20px 0 22px; background: var(--panel); border: 1px solid var(--line); border-radius: 12px; padding: 12px; }}
  figure.diag img {{ display: block; width: 100%; height: auto; border-radius: 8px; background: #fff; }}
  figure.diag figcaption {{ font: 500 13px/1.45 Inter, system-ui, sans-serif; color: var(--soft); margin-top: 9px; text-align: center; }}
  .callout {{
    background: color-mix(in srgb, var(--acc) 10%, var(--bg));
    border-left: 4px solid var(--acc); border-radius: 0 10px 10px 0;
    padding: 13px 16px; margin: 16px 0; font-size: 0.96em;
  }}
  .warn-box {{
    background: #FFF9DB; color: #3D2E05; border: 1px solid #F0D060; border-left: 5px solid #D99B00;
    border-radius: 10px; padding: 14px 16px; margin: 18px 0; font-size: 0.94em;
  }}
  html[data-theme="dark"] .warn-box {{ background: #2D2612; color: #F7E8B5; border-color: #7A5F16; }}
  .blessing {{ text-align: center; font-size: 1.15rem; margin-top: 28px; color: var(--navy); }}
  .bf {{ font-weight: 700; color: var(--bf-col, var(--navy)); }}
  .tts-s {{ border-radius: 4px; transition: background .16s ease; }}
  .tts-on .tts-s {{ cursor: pointer; }}
  #audio-bar {{
    position: fixed; left: 50%; bottom: 14px; transform: translateX(-50%); z-index: 420;
    display: none; flex-wrap: wrap; align-items: center; gap: 6px;
    background: #0F2437; color: #fff; padding: 9px 13px; border-radius: 14px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.35); font-family: Inter, system-ui, sans-serif;
    max-width: calc(100vw - 20px);
  }}
  #audio-bar.open {{ display: flex; }}
  #audio-bar .ab {{
    background: rgba(255,255,255,0.13); color: #fff; border: 1px solid rgba(255,255,255,0.22);
    border-radius: 8px; padding: 5px 10px; font-size: 13px; font-weight: 600; cursor: pointer;
  }}
  #audio-bar .ab.pri {{ background: #B36E3B; border-color: #B36E3B; }}
  #audio-bar select {{
    background: rgba(255,255,255,0.13); color: #fff; border: 1px solid rgba(255,255,255,0.24);
    border-radius: 8px; padding: 4px 8px; font-size: 12.5px; max-width: 170px;
  }}
  #audio-bar select option {{ color: #0F2437; background: #fff; }}
  #audio-bar .abadge {{ background: rgba(179,110,59,0.30); color: #F5D5B0; border: 1px solid rgba(245,213,176,0.35); border-radius: 999px; padding: 3px 10px; font-size: 11.5px; font-weight: 700; }}
  #audio-bar .astat {{ font-size: 12px; color: #CBD5E1; margin-left: 4px; font-variant-numeric: tabular-nums; }}
  @media print {{
    .topbar, #audio-bar, .cover-links, #ww-hl-pop, .ww-drawer, .ww-drawer-bg {{ display: none !important; }}
    body {{ font-size: 11pt; line-height: 1.5; background: #fff !important; color: #000 !important; }}
    .wrap {{ max-width: 100%; padding: 0; }}
    .chap {{ break-inside: avoid-page; }}
    .art-plate, figure.diag {{ break-inside: avoid; box-shadow: none; }}
  }}
</style>
</head>
<body>
<nav class="topbar">
  <span class="tb-brand">Weighing Worldviews · Essential Guide</span>
  <button class="tb-btn" id="btn-listen" onclick="toggleAudio()">🔊 Listen</button>
  <button class="tb-btn" id="btn-focus" onclick="toggleFocus()" title="ADHD / Neurodivergent Focus Mode: bold word starts + word-by-word audio spotlight"><b>B</b> Focus</button>
  <button class="tb-btn" onclick="WWStudio.openStudio()" title="Translate into 12 languages &amp; customize every color">🌐🎨 Language &amp; Colors</button>
  <button class="tb-btn" onclick="WWStudio.openNotes()" title="Highlights &amp; Comments">📝 Notes</button>
  <button class="tb-btn" onclick="cycleTheme()">Theme</button>
  <button class="tb-btn" onclick="window.print()">🖨 Print Booklet</button>
</nav>

<main class="wrap" id="guide-root">
{sections_html}
</main>

<div id="audio-bar">
  <button class="ab" onclick="stepSent(-1)" title="Previous sentence">⏮</button>
  <button class="ab pri" id="ab-play" onclick="togglePlay()">▶ Play</button>
  <button class="ab" onclick="stepSent(1)" title="Next sentence">⏭</button>
  <select id="ab-rate" onchange="onRateChange()">
    <option value="0.85">0.85×</option>
    <option value="1" selected>1.0×</option>
    <option value="1.15">1.15×</option>
    <option value="1.3">1.3×</option>
    <option value="1.5">1.5×</option>
  </select>
  <span class="abadge" id="ab-badge" style="display:none"></span>
  <select id="ab-voice" onchange="onVoiceChange()"></select>
  <span class="astat" id="ab-stat">Ready</span>
  <button class="ab" onclick="closeAudio()">✕</button>
</div>

<script>
{studio_js}
</script>
<script>
const root = document.getElementById('guide-root');
const themes = ['light', 'sepia', 'dark'];
let themeIdx = Math.max(0, themes.indexOf(localStorage.getItem('ww-guide-theme') || 'light'));
function applyTheme() {{
  document.documentElement.setAttribute('data-theme', themes[themeIdx]);
  try {{ localStorage.setItem('ww-guide-theme', themes[themeIdx]); }} catch (e) {{}}
}}
function cycleTheme() {{ themeIdx = (themeIdx + 1) % themes.length; applyTheme(); }}
applyTheme();

/* ---------- Focus Mode (Bold-start + Word-by-Word Audio Spotlight) ---------- */
let focusOn = localStorage.getItem('ww-guide-focus') === '1';
function applyFocusEl(el) {{
  if (el.dataset.bfDone) return;
  const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, {{
    acceptNode(n) {{
      if (!n.data.trim() || n.parentElement.closest('code,script,style,button,.bf')) return NodeFilter.FILTER_REJECT;
      return NodeFilter.FILTER_ACCEPT;
    }}
  }});
  const nodes = [];
  while (w.nextNode()) nodes.push(w.currentNode);
  for (const tn of nodes) {{
    const parts = tn.data.split(/(\\p{{L}}+)/u);
    if (parts.length <= 1) continue;
    const frag = document.createDocumentFragment();
    for (const part of parts) {{
      if (!part) continue;
      if (/^\\p{{L}}+$/u.test(part)) {{
        const k = part.length <= 3 ? 1 : Math.ceil(part.length * 0.42);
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
  root.querySelectorAll('span.bf').forEach(s => s.replaceWith(document.createTextNode(s.textContent)));
  root.querySelectorAll('[data-bf-done]').forEach(el => delete el.dataset.bfDone);
  root.normalize();
}}
function applyFocusAll() {{
  root.querySelectorAll('p, li, .callout, .warn-box').forEach(applyFocusEl);
}}
function syncFocusBtn() {{
  document.getElementById('btn-focus').classList.toggle('on', focusOn);
  if (focusOn) applyFocusAll(); else clearFocusAll();
}}
function toggleFocus() {{
  focusOn = !focusOn;
  try {{ localStorage.setItem('ww-guide-focus', focusOn ? '1' : '0'); }} catch (e) {{}}
  syncFocusBtn();
  WWStudio.clearWordHighlights(root);
}}
syncFocusBtn();

/* ---------- Neural Audiobook + Multi-Language Fallback + Exact Word-Boundary Sync ---------- */
let sents = [], sIdx = 0, playing = false, paused = false, voices = [], gen = 0;
let nAudio = null, nCues = null, nTimeline = null, nMode = false, nTimer = null, lastWordEl = null, domChars = 1;
const normLen = s => (s.toLowerCase().replace(/[^a-z0-9]/g, '').length || 1);
const fmtTime = sec => {{ if (!isFinite(sec) || sec < 0) return '0:00'; const m = Math.floor(sec / 60), s = Math.floor(sec % 60); return m + ':' + (s < 10 ? '0' : '') + s; }};

function rankVoice(v, targetBcp) {{
  const n = (v.name + ' ' + v.voiceURI).toLowerCase();
  const base = (targetBcp || 'en').split('-')[0].toLowerCase();
  let sc = 0;
  if (v.lang.toLowerCase().startsWith(base)) sc += 80;
  if (v.lang.toLowerCase() === (targetBcp || 'en-us').toLowerCase()) sc += 20;
  if (/natural|neural|online|enhanced|premium|wavenet|studio/i.test(n)) sc += 65;
  if (/andrew|aria|jenny|guy|brian|ava|samantha|daniel|google/i.test(n)) sc += 30;
  if (/david|zira|mark|hazel|espeak|compact|robot/i.test(n)) sc -= 55;
  return sc;
}}
function loadVoices() {{
  if (!('speechSynthesis' in window)) return;
  const lang = WWStudio.getLang();
  const base = lang.bcp47.split('-')[0].toLowerCase();
  let raw = speechSynthesis.getVoices().filter(v => v.lang.toLowerCase().startsWith(base));
  if (!raw.length) raw = speechSynthesis.getVoices();
  voices = raw.sort((a, b) => rankVoice(b, lang.bcp47) - rankVoice(a, lang.bcp47));
  const sel = document.getElementById('ab-voice');
  sel.innerHTML = voices.slice(0, 20).map((v, i) => `<option value="${{i}}">${{v.name.replace(/Microsoft |Google |Apple /g, '').slice(0, 26)}}</option>`).join('');
  sel.value = '0';
}}
if ('speechSynthesis' in window) {{ loadVoices(); speechSynthesis.onvoiceschanged = loadVoices; }}

function wrapSents() {{
  if (root.dataset.ttsWrapped) return [...root.querySelectorAll('.tts-s')];
  const hadFocus = focusOn;
  if (hadFocus) clearFocusAll();
  const blocks = [...root.querySelectorAll('h1,h2,p,li,.callout,.warn-box')].filter(el => !el.closest('.cover-links,figcaption') && el.textContent.trim().length > 1);
  let idx = 0;
  for (const el of blocks) {{
    const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, {{
      acceptNode(n) {{ if (!n.data.trim() || n.parentElement.closest('code,script,style,button,.tts-s')) return NodeFilter.FILTER_REJECT; return NodeFilter.FILTER_ACCEPT; }}
    }});
    const tnodes = [];
    while (w.nextNode()) tnodes.push(w.currentNode);
    for (const tn of tnodes) {{
      const segs = tn.data.match(/[^.!?]+(?:[.!?]+["”’)\\]]*|$)/g);
      if (!segs) continue;
      const frag = document.createDocumentFragment();
      for (const s of segs) {{
        if (!s.trim()) {{ frag.append(document.createTextNode(s)); continue; }}
        const sp = document.createElement('span'); sp.className = 'tts-s'; sp.dataset.ti = String(idx++); sp.textContent = s;
        frag.append(sp);
      }}
      tn.replaceWith(frag);
    }}
  }}
  root.dataset.ttsWrapped = '1';
  const spans = [...root.querySelectorAll('.tts-s')];
  let acc = 0;
  for (const sp of spans) {{ const n = normLen(sp.textContent); sp._c0 = acc; acc += n; sp._c1 = acc; }}
  domChars = Math.max(1, acc);
  if (hadFocus) applyFocusAll();
  return spans;
}}
function unwrapSents() {{
  if (!root.dataset.ttsWrapped) return;
  const hadFocus = focusOn;
  if (hadFocus) clearFocusAll();
  root.querySelectorAll('.tts-w').forEach(w => w.replaceWith(document.createTextNode(w.textContent)));
  root.querySelectorAll('.tts-s').forEach(s => s.replaceWith(document.createTextNode(s.textContent)));
  root.normalize();
  delete root.dataset.ttsWrapped;
  if (hadFocus) applyFocusAll();
}}
function firstVisible() {{
  for (let i = 0; i < sents.length; i++) if (sents[i].getBoundingClientRect().bottom > 68) return i;
  return 0;
}}
function sentToTime(i) {{
  if (nTimeline && nTimeline.sentTimes[i] != null) return nTimeline.sentTimes[i];
  if (!nCues || !sents[i]) return 0;
  const tc = (sents[i]._c0 / domChars) * nCues.totalChars;
  for (let k = 0; k < nCues.cues.length; k++) {{
    const [t0, t1, c0, c1] = nCues.cues[k];
    if (tc <= c1 || k === nCues.cues.length - 1) return t0 + Math.max(0, Math.min(1, (tc - c0) / Math.max(1, c1 - c0))) * (t1 - t0);
  }}
  return 0;
}}
function syncNeural() {{
  if (!nMode || !nAudio || !nCues || !sents.length) return;
  const t = nAudio.currentTime, dur = nAudio.duration || nCues.duration || 0;
  document.getElementById('ab-stat').textContent = fmtTime(t) + ' / ' + fmtTime(dur);

  if (nTimeline) {{
    const hit = WWStudio.findTimelineAt(nTimeline, t);
    if (!hit) return;
    const dom = hit.dom;
    if (dom.sentIdx !== sIdx) {{
      sents.forEach(s => s.classList.remove('speaking'));
      sIdx = dom.sentIdx;
      dom.sentEl.scrollIntoView({{ behavior: 'smooth', block: 'center' }});
    }}
    if (focusOn) {{
      dom.sentEl.classList.remove('speaking');
      if (lastWordEl !== dom.el) {{
        if (lastWordEl) lastWordEl.classList.remove('speaking');
        dom.el.classList.add('speaking');
        lastWordEl = dom.el;
      }}
    }} else {{
      if (lastWordEl) {{ lastWordEl.classList.remove('speaking'); lastWordEl = null; }}
      dom.sentEl.classList.add('speaking');
    }}
    return;
  }}

  const cues = nCues.cues;
  let cue = cues[cues.length - 1];
  for (let k = 0; k < cues.length; k++) if (t < cues[k][1] || k === cues.length - 1) {{ cue = cues[k]; break; }}
  const [t0, t1, c0, c1] = cue;
  const frac = Math.max(0, Math.min(1, (t - t0) / Math.max(0.05, t1 - t0)));
  const cpos = ((c0 + frac * (c1 - c0)) / Math.max(1, nCues.totalChars)) * domChars;
  let found = sents.length - 1;
  for (let i = 0; i < sents.length; i++) if (cpos < sents[i]._c1) {{ found = i; break; }}
  const el = sents[found];
  if (found !== sIdx) {{
    sents.forEach(s => s.classList.remove('speaking'));
    WWStudio.clearWordHighlights(root);
    sIdx = found;
    if (el) el.scrollIntoView({{ behavior: 'smooth', block: 'center' }});
  }}
  if (el) {{
    if (focusOn) {{
      el.classList.remove('speaking');
      const sFrac = Math.max(0, Math.min(1, (cpos - el._c0) / Math.max(1, el._c1 - el._c0)));
      WWStudio.highlightWordAtFraction(el, sFrac);
    }} else {{
      WWStudio.clearWordHighlights(root);
      el.classList.add('speaking');
    }}
  }}
}}
function speakAt(i) {{
  if (i < 0 || i >= sents.length) {{ playing = false; paused = false; document.getElementById('ab-play').textContent = '▶ Play'; document.getElementById('ab-stat').textContent = 'Done'; return; }}
  if (nMode && nAudio) {{
    sIdx = i; playing = true; paused = false;
    nAudio.playbackRate = parseFloat(document.getElementById('ab-rate').value) || 1.0;
    nAudio.currentTime = sentToTime(i);
    nAudio.play().catch(() => {{}});
    document.getElementById('ab-play').textContent = '⏸ Pause';
    syncNeural();
    return;
  }}
  if (!('speechSynthesis' in window)) return;
  gen++; const myG = gen;
  speechSynthesis.cancel();
  sents.forEach(s => s.classList.remove('speaking'));
  WWStudio.clearWordHighlights(root);
  sIdx = i; playing = true; paused = false;
  const el = sents[i];
  if (!focusOn) el.classList.add('speaking');
  else WWStudio.highlightWordByCharIndex(el, 0);
  el.scrollIntoView({{ behavior: 'smooth', block: 'center' }});
  document.getElementById('ab-play').textContent = '⏸ Pause';
  document.getElementById('ab-stat').textContent = `${{i + 1}} / ${{sents.length}}`;
  const u = new SpeechSynthesisUtterance(el.textContent.replace(/\\s+/g, ' ').trim());
  const v = voices[+document.getElementById('ab-voice').value || 0];
  if (v) u.voice = v;
  u.lang = v ? v.lang : WWStudio.getLang().bcp47;
  u.rate = parseFloat(document.getElementById('ab-rate').value) || 1.0;
  u.onboundary = ev => {{ if (myG === gen && focusOn && ev.name === 'word') WWStudio.highlightWordByCharIndex(el, ev.charIndex); }};
  u.onend = () => {{ if (myG === gen && playing) speakAt(i + 1); }};
  u.onerror = () => {{ if (myG === gen) {{ playing = false; document.getElementById('ab-play').textContent = '▶ Play'; }} }};
  speechSynthesis.speak(u);
}}
async function toggleAudio() {{
  const bar = document.getElementById('audio-bar');
  if (bar.classList.contains('open')) {{ closeAudio(); return; }}
  loadVoices();
  sents = wrapSents();
  root.classList.add('tts-on');
  bar.classList.add('open');
  document.getElementById('btn-listen').classList.add('on');
  const start = firstVisible();
  const isEn = WWStudio.getLang().code === 'en';
  let cues = null;
  if (isEn) {{
    try {{ const r = await fetch('reader/audio/guide.json'); if (r.ok) cues = await r.json(); }} catch (e) {{}}
  }}
  if (cues && cues.cues && cues.cues.length) {{
    nMode = true; nCues = cues; lastWordEl = null;
    nTimeline = (cues.words && cues.words.length) ? WWStudio.buildWordTimeline(sents, cues.words) : null;
    document.getElementById('ab-voice').style.display = 'none';
    const b = document.getElementById('ab-badge');
    b.style.display = 'inline-flex'; b.textContent = '🎙 ' + (cues.voice || 'Andrew (Neural)');
    nAudio = new Audio('reader/audio/guide.mp3');
    nAudio.preload = 'auto';
    nAudio.addEventListener('timeupdate', syncNeural);
    nAudio.addEventListener('ended', () => {{ playing = false; paused = false; document.getElementById('ab-play').textContent = '▶ Play'; }});
    nTimer = setInterval(() => {{ if (playing && !paused) syncNeural(); }}, 45);
    speakAt(start);
  }} else {{
    nMode = false; nCues = null; nTimeline = null; lastWordEl = null; nTimeline = null;
    document.getElementById('ab-badge').style.display = 'none';
    document.getElementById('ab-voice').style.display = '';
    speakAt(start);
  }}
}}
function togglePlay() {{
  if (nMode && nAudio) {{
    if (playing && !paused) {{ nAudio.pause(); paused = true; document.getElementById('ab-play').textContent = '▶ Resume'; }}
    else if (paused) {{ nAudio.play().catch(() => {{}}); paused = false; document.getElementById('ab-play').textContent = '⏸ Pause'; }}
    else speakAt(sIdx);
    return;
  }}
  if (playing && !paused) {{ speechSynthesis.pause(); paused = true; document.getElementById('ab-play').textContent = '▶ Resume'; }}
  else if (paused) {{ speechSynthesis.resume(); paused = false; document.getElementById('ab-play').textContent = '⏸ Pause'; }}
  else speakAt(sIdx);
}}
function stepSent(d) {{ if (sents.length) speakAt(Math.max(0, Math.min(sents.length - 1, sIdx + d))); }}
function onRateChange() {{
  const r = parseFloat(document.getElementById('ab-rate').value) || 1.0;
  if (nMode && nAudio) nAudio.playbackRate = r;
  else if (playing) speakAt(sIdx);
}}
function onVoiceChange() {{ if (playing && !nMode) speakAt(sIdx); }}
function closeAudio() {{
  gen++; playing = false; paused = false;
  if (nTimer) {{ clearInterval(nTimer); nTimer = null; }}
  if (nAudio) {{ try {{ nAudio.pause(); nAudio.src = ''; }} catch (e) {{}} nAudio = null; }}
  nMode = false; nCues = null; nTimeline = null; lastWordEl = null;
  if ('speechSynthesis' in window) speechSynthesis.cancel();
  WWStudio.clearWordHighlights(root);
  unwrapSents();
  sents = [];
  root.classList.remove('tts-on');
  document.getElementById('audio-bar').classList.remove('open');
  document.getElementById('btn-listen').classList.remove('on');
  document.getElementById('ab-play').textContent = '▶ Play';
}}
root.addEventListener('click', e => {{
  if (!document.getElementById('audio-bar').classList.contains('open')) return;
  if (e.target.closest('a,mark.ww-hl')) return;
  const w = e.target.closest('.tts-w');
  if (nMode && nAudio && w && w._t0 !== undefined) {{
    nAudio.currentTime = w._t0; playing = true; paused = false;
    nAudio.play().catch(() => {{}}); document.getElementById('ab-play').textContent = '⏸ Pause'; syncNeural(); return;
  }}
  const sp = e.target.closest('.tts-s');
  if (sp) speakAt(+sp.dataset.ti);
}});

WWStudio.init({{
  rootSelector: '#guide-root',
  scopeId: 'essential-guide',
  getScopeLabel: () => 'Essential Guide',
  onLangChange: () => {{ closeAudio(); loadVoices(); }}
}});
</script>
</body>
</html>
"""
    out_docs = os.path.join(DOCS_DIR, "guide.html")
    out_root = os.path.join(BASE_DIR, "Weighing_Worldviews_Essential_Guide.html")
    for p in (out_docs, out_root):
        with open(p, "w", encoding="utf-8") as f:
            f.write(html)
    print(f"Built Essential Guide: {out_docs} ({os.path.getsize(out_docs)/(1024*1024):.2f} MB)")


if __name__ == "__main__":
    build()
