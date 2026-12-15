"""
Generates the cohesive, publication-grade visual suite for Weighing Worldviews (Revision XII):
  1. Perfected Cover Art (figures/cover_perfected.png -> replaces word/media/image1.png):
     Ultra-refined sweeping Bayesian wave family in deep navy -> antique teal -> burnished copper,
     with smooth zero-clipped tails resting cleanly on a crisp architectural baseline.
  2. Eleven bespoke minimalist geometric Chapter Opening Plates (figures/art_ch01.png .. art_ch11.png)
     sharing the exact same fine-line mathematical aesthetic and navy/teal/copper palette,
     each visually encoding the core theme of its chapter.
  3. Five high-value explanatory diagrams (300 DPI, zero clutter):
       - fig0_bayesian_flow.png       (Ch. 3, §3.2: How Bayesian Updating Works Without Double-Counting)
       - fig1f_christian_timeline.png (Ch. 5, §5.2: Early Christian Source Timeline & Nested C0–C4 Tree)
       - fig1g_quran_timeline.png     (Ch. 6, §6.3: Early Qur'anic Transmission & Manuscript Timeline)
       - fig1h_moral_profiles.png     (Ch. 8, §8.12: Nine-Tradition Moral Rubric Profile, Table 40)
       - fig7b_five_family_flip.png   (Ch. 10, §10.15: The Five-Family Ranking Reversal at a Glance)
"""

import math
import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.colors import LinearSegmentedColormap

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FIG_DIR = os.path.join(BASE_DIR, "figures")
os.makedirs(FIG_DIR, exist_ok=True)

NAVY = "#142F48"
NAVY_SOFT = "#2B4C6B"
TEAL = "#226E6A"
TEAL_LIGHT = "#5AA19C"
COPPER = "#B36E3B"
COPPER_LIGHT = "#D99B52"
SLATE = "#52606D"
GRID = "#DFE6EC"
BG_SOFT = "#F6F8FA"

CMAP_NT = LinearSegmentedColormap.from_list("navy_teal", [NAVY, "#1B505B", TEAL, TEAL_LIGHT])

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.5,
    "axes.edgecolor": GRID,
    "axes.linewidth": 0.8,
    "text.color": NAVY,
    "axes.labelcolor": NAVY,
    "xtick.color": NAVY,
    "ytick.color": NAVY,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})


def _clean_art_fig(w=10.5, h=2.35):
    fig, ax = plt.subplots(figsize=(w, h), dpi=300)
    fig.subplots_adjust(left=0.01, right=0.99, top=0.98, bottom=0.02)
    ax.axis("off")
    return fig, ax


# =====================================================================
# 1. PERFECTED COVER ART (Replaces word/media/image1.png)
# =====================================================================
def make_cover_perfected():
    fig, ax = plt.subplots(figsize=(11.0, 3.6), dpi=320)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.96, bottom=0.06)
    ax.axis("off")

    x = np.linspace(-5.6, 5.6, 2400)
    # Smooth window envelope so EVERY curve lands with mathematically zero height at edges
    env = 0.5 * (1.0 + np.cos(np.pi * np.clip(np.abs(x) / 5.4, 0, 1)))
    env = np.power(env, 0.35)

    # 21 delicately spaced probability distributions transitioning from Navy -> Teal
    n_curves = 21
    mus = np.linspace(-2.25, 2.25, n_curves)
    for i, mu in enumerate(mus):
        t = i / (n_curves - 1)
        sigma = 0.92 + 0.14 * np.cos(np.pi * (t - 0.5))
        y = np.exp(-0.5 * ((x - mu) / sigma) ** 2) * env
        col = CMAP_NT(t)
        ax.plot(x, y, color=col, linewidth=1.25, alpha=0.82, solid_capstyle="round", zorder=2)

    # Subtle translucent wash under the focal copper curve
    mu_c, sig_c = 0.42, 0.88
    y_c = 0.935 * np.exp(-0.5 * ((x - mu_c) / sig_c) ** 2) * env
    ax.fill_between(x, 0, y_c, color=COPPER, alpha=0.08, zorder=3)
    # Outer white halo behind copper curve for razor-sharp separation
    ax.plot(x, y_c, color="white", linewidth=5.4, solid_capstyle="round", zorder=4)
    ax.plot(x, y_c, color=COPPER, linewidth=3.1, solid_capstyle="round", zorder=5)

    # Fine vertical equilibrium tick & glowing copper vertex dot
    ax.plot([mu_c, mu_c], [0, 0.935], color=COPPER, linewidth=0.8, linestyle=":", alpha=0.55, zorder=3)
    ax.scatter([mu_c], [0.935], color=COPPER, edgecolor="white", linewidth=1.4, s=46, zorder=6)

    # Crisp architectural baseline with tapered ends
    ax.plot([-5.55, 5.55], [0, 0], color=NAVY, linewidth=1.35, solid_capstyle="round", zorder=7)
    ax.scatter([-5.55, 5.55], [0, 0], color=NAVY, s=8, zorder=7)

    ax.set_xlim(-5.7, 5.7)
    ax.set_ylim(-0.08, 1.09)
    out = os.path.join(FIG_DIR, "cover_perfected.png")
    fig.savefig(out, dpi=320)
    plt.close(fig)
    print("Saved", out)


def make_cover_sepia():
    """Warm Sepia / Illuminated Manuscript Cover: Antique Astrolabe & Precision Scales on Parchment."""
    PARCH = "#F6F1E7"
    INK = "#2B2118"
    CRIMSON = "#8B2E24"
    GOLD = "#B5852A"
    fig, ax = plt.subplots(figsize=(11.0, 3.6), dpi=300, facecolor=PARCH)
    ax.set_facecolor(PARCH)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.96, bottom=0.04)
    ax.axis("off")

    # Ornate double antique border rule
    for pad, lw, col in [(0.0, 1.4, GOLD), (0.06, 0.7, INK)]:
        rect = patches.Rectangle((-5.4 + pad, -1.55 + pad), 10.8 - 2 * pad, 3.1 - 2 * pad,
                                 fill=False, edgecolor=col, linewidth=lw, alpha=0.65)
        ax.add_patch(rect)

    # Central illuminated astrolabe rings
    t = np.linspace(0, 2 * np.pi, 600)
    for r, col, lw, al in [(1.28, INK, 1.3, 0.7), (1.16, GOLD, 1.0, 0.8), (0.88, CRIMSON, 1.2, 0.75), (0.52, GOLD, 0.9, 0.7)]:
        ax.plot(r * np.cos(t), r * np.sin(t), color=col, linewidth=lw, alpha=al)
    # Astrolabe meridian arcs & compass rays
    for ang in np.linspace(0, np.pi, 12, endpoint=False):
        ax.plot([-1.28 * np.cos(ang), 1.28 * np.cos(ang)], [-1.28 * np.sin(ang), 1.28 * np.sin(ang)],
                color=INK, linewidth=0.6, alpha=0.25)

    # Balanced horizontal beam with twin suspended scale arcs (left & right)
    ax.plot([-3.8, 3.8], [0, 0], color=INK, linewidth=1.6, zorder=4)
    for sx, pan_col in [(-3.1, INK), (3.1, CRIMSON)]:
        ax.plot([sx, sx - 0.58], [0, -0.78], color=GOLD, linewidth=1.0, alpha=0.8)
        ax.plot([sx, sx + 0.58], [0, -0.78], color=GOLD, linewidth=1.0, alpha=0.8)
        arc = np.linspace(np.pi, 2 * np.pi, 200)
        ax.fill(sx + 0.62 * np.cos(arc), -0.78 + 0.28 * np.sin(arc), color=pan_col, alpha=0.14)
        ax.plot(sx + 0.62 * np.cos(arc), -0.78 + 0.28 * np.sin(arc), color=pan_col, linewidth=1.8)
        ax.scatter([sx], [0], color=GOLD, edgecolor=INK, linewidth=0.9, s=36, zorder=5)

    # Central crimson & gold compass star
    star_x, star_y = [], []
    for k in range(17):
        a = k * np.pi / 8
        r = 0.86 if k % 2 == 0 else 0.28
        star_x.append(r * np.cos(a)); star_y.append(r * np.sin(a))
    ax.fill(star_x, star_y, color=CRIMSON, alpha=0.14, zorder=3)
    ax.plot(star_x, star_y, color=CRIMSON, linewidth=1.8, zorder=4)
    ax.scatter([0], [0], color=GOLD, edgecolor=CRIMSON, linewidth=1.4, s=56, zorder=6)

    ax.set_xlim(-5.6, 5.6); ax.set_ylim(-1.68, 1.68); ax.set_aspect("equal")
    out = os.path.join(FIG_DIR, "cover_sepia.png")
    fig.savefig(out, dpi=300, facecolor=PARCH)
    plt.close(fig)
    print("Saved", out)


def make_cover_dark():
    """Dark / Midnight Cosmos Cover: Luminous Celestial Starfield & Golden Wave Horizon."""
    BG = "#0E1722"
    CYAN = "#48CAE4"
    TEAL_G = "#2EC4B6"
    GOLD = "#E2A45B"
    rng = np.random.default_rng(42)

    fig, ax = plt.subplots(figsize=(11.0, 3.6), dpi=300, facecolor=BG)
    ax.set_facecolor(BG)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.96, bottom=0.06)
    ax.axis("off")

    # Subtle twinkling starfield
    sx = rng.uniform(-5.5, 5.5, 160)
    sy = rng.uniform(0.05, 1.06, 160)
    ss = rng.uniform(1.0, 8.0, 160)
    sa = rng.uniform(0.15, 0.72, 160)
    for x0, y0, s0, a0 in zip(sx, sy, ss, sa):
        ax.scatter([x0], [y0], s=s0, color="#E6F1FF", alpha=a0, linewidths=0, zorder=1)

    # Luminous constellation arcs & celestial orbits
    x = np.linspace(-5.5, 5.5, 2000)
    env = np.power(0.5 * (1.0 + np.cos(np.pi * np.clip(np.abs(x) / 5.35, 0, 1))), 0.4)
    cmap_dark = LinearSegmentedColormap.from_list("dark_celest", ["#1E4E79", TEAL_G, CYAN])
    for i, mu in enumerate(np.linspace(-2.2, 2.2, 19)):
        t = i / 18.0
        sig = 0.90 + 0.14 * np.cos(np.pi * (t - 0.5))
        y = 0.92 * np.exp(-0.5 * ((x - mu) / sig) ** 2) * env
        ax.plot(x, y, color=cmap_dark(t), linewidth=1.15, alpha=0.58, zorder=2)

    # Glowing molten-gold focal curve
    mu_c = 0.35
    yc = 0.95 * np.exp(-0.5 * ((x - mu_c) / 0.88) ** 2) * env
    ax.fill_between(x, 0, yc, color=GOLD, alpha=0.12, zorder=3)
    ax.plot(x, yc, color=GOLD, linewidth=6.5, alpha=0.18, solid_capstyle="round", zorder=4)
    ax.plot(x, yc, color=GOLD, linewidth=2.8, solid_capstyle="round", zorder=5)
    ax.scatter([mu_c], [0.95], color="#FFF3D6", edgecolor=GOLD, linewidth=2.0, s=64, zorder=6)

    # Glowing horizon baseline
    ax.plot([-5.5, 5.5], [0, 0], color=CYAN, linewidth=1.3, alpha=0.75, zorder=6)
    ax.set_xlim(-5.65, 5.65); ax.set_ylim(-0.08, 1.10)
    out = os.path.join(FIG_DIR, "cover_dark.png")
    fig.savefig(out, dpi=300, facecolor=BG)
    plt.close(fig)
    print("Saved", out)


# =====================================================================
# 2. ELEVEN COHESIVE CHAPTER OPENING ART PLATES
# =====================================================================
def make_chapter_plates():
    # Ch 01: Introduction — The Crossroads Compass / Observatory
    fig, ax = _clean_art_fig()
    theta = np.linspace(0, 2 * np.pi, 600)
    for k, r in enumerate(np.linspace(0.25, 1.0, 9)):
        ax.plot(r * np.cos(theta) * 1.0, r * np.sin(theta), color=CMAP_NT(k / 8), linewidth=0.85, alpha=0.55)
    for ang in np.linspace(0, np.pi, 12, endpoint=False):
        dx, dy = np.cos(ang), np.sin(ang)
        L = 2.8 if abs(dy) < 0.35 else 1.05
        ax.plot([-L * dx, L * dx], [-L * dy, L * dy], color=NAVY, linewidth=0.65, alpha=0.28)
    # Focal copper compass diamond & horizontal horizon
    ax.plot([-4.4, 4.4], [0, 0], color=NAVY, linewidth=1.1, alpha=0.8)
    diamond_x = [0, 0.24, 0, -0.24, 0]
    diamond_y = [0.72, 0, -0.72, 0, 0.72]
    ax.fill(diamond_x, diamond_y, color=COPPER, alpha=0.14)
    ax.plot(diamond_x, diamond_y, color=COPPER, linewidth=2.2)
    ax.scatter([0], [0], color=COPPER, edgecolor="white", linewidth=1.3, s=50, zorder=6)
    ax.set_xlim(-4.6, 4.6); ax.set_ylim(-1.08, 1.08); ax.set_aspect("equal")
    fig.savefig(os.path.join(FIG_DIR, "art_ch01.png"), dpi=300); plt.close(fig)

    # Ch 02: The Debates — Counter-Rotating Dialectical Waves
    fig, ax = _clean_art_fig()
    x = np.linspace(-4.4, 4.4, 1000)
    env = np.exp(-0.12 * x ** 2)
    for i in range(9):
        ph = (i - 4) * 0.22
        y1 = 0.78 * np.sin(1.45 * x + ph) * env
        y2 = -0.78 * np.sin(1.45 * x - ph) * env
        ax.plot(x, y1, color=CMAP_NT(i / 8), linewidth=0.95, alpha=0.65)
        ax.plot(x, y2, color=CMAP_NT(1 - i / 8), linewidth=0.85, alpha=0.45)
    yc = 0.72 * np.cos(0.95 * x) * env
    ax.plot(x, yc, color="white", linewidth=4.2)
    ax.plot(x, yc, color=COPPER, linewidth=2.3)
    ax.plot([-4.4, 4.4], [0, 0], color=NAVY, linewidth=0.9, alpha=0.6)
    ax.set_xlim(-4.6, 4.6); ax.set_ylim(-1.05, 1.05)
    fig.savefig(os.path.join(FIG_DIR, "art_ch02.png"), dpi=300); plt.close(fig)

    # Ch 03: Method — Bayesian Prior -> Posterior Sharpening
    fig, ax = _clean_art_fig()
    x = np.linspace(-4.5, 4.5, 1000)
    # Wide flat prior on left narrowing into sharp posterior on right
    for i in range(11):
        t = i / 10.0
        mu = -1.6 + 3.2 * t
        sig = 1.25 - 0.80 * t
        amp = 0.36 + 0.56 * t
        y = amp * np.exp(-0.5 * ((x - mu) / sig) ** 2)
        col = COPPER if i == 10 else CMAP_NT(t)
        lw = 2.6 if i == 10 else 1.05
        if i == 10:
            ax.fill_between(x, 0, y, color=COPPER, alpha=0.11)
            ax.plot(x, y, color="white", linewidth=4.4)
        ax.plot(x, y, color=col, linewidth=lw, alpha=0.92 if i == 10 else 0.72)
    ax.plot([-4.4, 4.4], [0, 0], color=NAVY, linewidth=1.15)
    ax.set_xlim(-4.6, 4.6); ax.set_ylim(-0.08, 1.05)
    fig.savefig(os.path.join(FIG_DIR, "art_ch03.png"), dpi=300); plt.close(fig)

    # Ch 04: Cosmos, Mind & Simulation — Golden Spiral Meets Discrete Lattice
    fig, ax = _clean_art_fig()
    # Subtle lattice grid on right fading out
    for gx in np.linspace(0.6, 4.2, 13):
        a = max(0.05, 0.35 * (1 - abs(gx - 2.4) / 2.2))
        ax.plot([gx, gx], [-0.82, 0.82], color=TEAL, linewidth=0.6, alpha=a)
    for gy in np.linspace(-0.8, 0.8, 7):
        ax.plot([0.6, 4.2], [gy, gy], color=TEAL, linewidth=0.6, alpha=0.22)
    # Logarithmic cosmic spiral arcs on left/center
    t = np.linspace(0.2, 4.4 * np.pi, 900)
    for k, rot in enumerate(np.linspace(0, 2 * np.pi, 7, endpoint=False)):
        r = 0.055 * np.exp(0.21 * t)
        xs = -1.1 + r * np.cos(t + rot)
        ys = r * np.sin(t + rot)
        mask = (xs > -4.3) & (xs < 3.6) & (np.abs(ys) < 0.96)
        ax.plot(xs[mask], ys[mask], color=CMAP_NT(k / 6), linewidth=1.0, alpha=0.68)
    # Copper focal spiral
    r = 0.06 * np.exp(0.21 * t)
    xs = -1.1 + r * np.cos(t)
    ys = r * np.sin(t)
    mask = (xs > -4.3) & (xs < 3.6) & (np.abs(ys) < 0.96)
    ax.plot(xs[mask], ys[mask], color=COPPER, linewidth=2.2)
    ax.scatter([-1.1], [0], color=COPPER, edgecolor="white", linewidth=1.2, s=46, zorder=6)
    ax.set_xlim(-4.6, 4.6); ax.set_ylim(-1.05, 1.05); ax.set_aspect("equal")
    fig.savefig(os.path.join(FIG_DIR, "art_ch04.png"), dpi=300); plt.close(fig)

    # Ch 05: Christianity — Single Origin Radiating into Nested Witness Arcs
    fig, ax = _clean_art_fig()
    x0 = -3.4
    xs = np.linspace(x0, 4.2, 600)
    for i, spread in enumerate(np.linspace(-0.88, 0.88, 15)):
        y = spread * np.tanh((xs - x0) / 2.2)
        col = COPPER if abs(spread) < 0.01 else CMAP_NT((i / 14))
        lw = 2.6 if abs(spread) < 0.01 else 1.0
        ax.plot(xs, y, color=col, linewidth=lw, alpha=0.88 if lw > 2 else 0.65)
    # Concentric witness ripples around origin
    ang = np.linspace(-np.pi / 2.3, np.pi / 2.3, 200)
    for rad in [0.55, 1.15, 1.85, 2.65]:
        ax.plot(x0 + rad * np.cos(ang), rad * np.sin(ang), color=NAVY, linewidth=0.75, linestyle=":", alpha=0.4)
    ax.scatter([x0], [0], color=COPPER, edgecolor="white", linewidth=1.4, s=64, zorder=6)
    ax.set_xlim(-4.5, 4.5); ax.set_ylim(-1.02, 1.02)
    fig.savefig(os.path.join(FIG_DIR, "art_ch05.png"), dpi=300); plt.close(fig)

    # Ch 06: Islam — Classical Eight-Fold Geometric Rosette (Girih Symmetry)
    fig, ax = _clean_art_fig()
    for center_x, scale, alpha, is_main in [(-2.6, 0.56, 0.35, False), (2.6, 0.56, 0.35, False), (0.0, 0.92, 0.95, True)]:
        for rot in [0, np.pi / 8]:
            pts = np.linspace(0, 2 * np.pi, 9) + rot
            ax.plot(center_x + scale * np.cos(pts), scale * np.sin(pts), color=NAVY if rot == 0 else TEAL, linewidth=1.2 if is_main else 0.8, alpha=alpha)
        # 8-pointed star polygon
        star_x, star_y = [], []
        for k in range(17):
            a = k * np.pi / 8
            r = scale * (0.98 if k % 2 == 0 else 0.44)
            star_x.append(center_x + r * np.cos(a))
            star_y.append(r * np.sin(a))
        if is_main:
            ax.fill(star_x, star_y, color=COPPER, alpha=0.10)
            ax.plot(star_x, star_y, color=COPPER, linewidth=2.1)
            ax.scatter([center_x], [0], color=COPPER, edgecolor="white", linewidth=1.2, s=44, zorder=6)
        else:
            ax.plot(star_x, star_y, color=TEAL, linewidth=0.9, alpha=0.45)
    ax.plot([-4.3, -3.3], [0, 0], color=NAVY, linewidth=0.9, alpha=0.5)
    ax.plot([3.3, 4.3], [0, 0], color=NAVY, linewidth=0.9, alpha=0.5)
    ax.set_xlim(-4.6, 4.6); ax.set_ylim(-1.05, 1.05); ax.set_aspect("equal")
    fig.savefig(os.path.join(FIG_DIR, "art_ch06.png"), dpi=300); plt.close(fig)

    # Ch 07: Judaism, Hinduism & Buddhism — Interlocking Harmonic Lotus / Mandala
    fig, ax = _clean_art_fig()
    t = np.linspace(0, 2 * np.pi, 900)
    for k, amp in enumerate([0.45, 0.62, 0.78, 0.94]):
        r = amp * (0.68 + 0.32 * np.cos(8 * t + k * np.pi / 8))
        ax.plot(r * np.cos(t), r * np.sin(t), color=CMAP_NT(k / 3), linewidth=1.05, alpha=0.72)
    # Side harmonic arcs
    for sx in [-2.35, 2.35]:
        r2 = 0.58 * (0.72 + 0.28 * np.cos(6 * t))
        ax.plot(sx + r2 * np.cos(t), r2 * np.sin(t), color=TEAL, linewidth=0.85, alpha=0.45)
    rc = 0.42 * (0.75 + 0.25 * np.cos(8 * t))
    ax.fill(rc * np.cos(t), rc * np.sin(t), color=COPPER, alpha=0.14)
    ax.plot(rc * np.cos(t), rc * np.sin(t), color=COPPER, linewidth=2.2)
    ax.scatter([0], [0], color=COPPER, edgecolor="white", linewidth=1.2, s=42, zorder=6)
    ax.set_xlim(-4.6, 4.6); ax.set_ylim(-1.05, 1.05); ax.set_aspect("equal")
    fig.savefig(os.path.join(FIG_DIR, "art_ch07.png"), dpi=300); plt.close(fig)

    # Ch 08: Naturalism, Suffering & Morality — Counter-Balanced Tension Bridge
    fig, ax = _clean_art_fig()
    x = np.linspace(-4.3, 4.3, 900)
    for i, k in enumerate(np.linspace(0.25, 0.92, 10)):
        y_up = k * (1 - (x / 4.3) ** 2)
        y_dn = -k * 0.78 * (1 - (x / 4.3) ** 2)
        ax.plot(x, y_up, color=CMAP_NT(i / 9), linewidth=0.95, alpha=0.65)
        ax.plot(x, y_dn, color=NAVY_SOFT, linewidth=0.85, alpha=0.42)
    # Copper equilibrium catenary
    yc = 0.52 * (np.cosh(x / 2.6) / np.cosh(4.3 / 2.6) - 0.5)
    ax.plot(x, yc, color="white", linewidth=4.2)
    ax.plot(x, yc, color=COPPER, linewidth=2.4)
    ax.plot([-4.4, 4.4], [0, 0], color=NAVY, linewidth=1.0, alpha=0.75)
    ax.set_xlim(-4.6, 4.6); ax.set_ylim(-1.05, 1.05)
    fig.savefig(os.path.join(FIG_DIR, "art_ch08.png"), dpi=300); plt.close(fig)

    # Ch 09: Synthesis — Precision Balance & Converging Harmonics
    fig, ax = _clean_art_fig()
    x = np.linspace(-4.4, 4.4, 1000)
    # Two competing bell peaks (Naturalism left, Purposive right) nearly tied!
    for i, s in enumerate(np.linspace(0.65, 1.15, 8)):
        yL = 0.88 * np.exp(-0.5 * ((x + 1.15) / s) ** 2)
        yR = 0.80 * np.exp(-0.5 * ((x - 1.15) / s) ** 2)
        ax.plot(x, yL, color=NAVY, linewidth=0.95, alpha=0.58)
        ax.plot(x, yR, color=TEAL, linewidth=0.95, alpha=0.58)
    # Copper combined interference envelope
    yC = 0.56 * np.exp(-0.5 * ((x + 1.15) / 0.85) ** 2) + 0.52 * np.exp(-0.5 * ((x - 1.15) / 0.85) ** 2)
    ax.fill_between(x, 0, yC, color=COPPER, alpha=0.11)
    ax.plot(x, yC, color="white", linewidth=4.2)
    ax.plot(x, yC, color=COPPER, linewidth=2.5)
    ax.plot([-4.4, 4.4], [0, 0], color=NAVY, linewidth=1.2)
    ax.set_xlim(-4.6, 4.6); ax.set_ylim(-0.08, 1.05)
    fig.savefig(os.path.join(FIG_DIR, "art_ch09.png"), dpi=300); plt.close(fig)

    # Ch 10: Objections & Fairness — Symmetric 5-Fold Pentagonal Projection
    fig, ax = _clean_art_fig()
    for k, rad in enumerate(np.linspace(0.32, 0.96, 6)):
        ang = np.linspace(0, 2 * np.pi, 6) + np.pi / 2 + k * 0.08
        ax.plot(rad * np.cos(ang), rad * np.sin(ang), color=CMAP_NT(k / 5), linewidth=1.05, alpha=0.72)
    # 5-pointed star in copper (symbolizing the Equal-5 Macro-Families symmetry!)
    a5 = np.array([0, 2, 4, 1, 3, 0]) * (2 * np.pi / 5) + np.pi / 2
    ax.fill(0.76 * np.cos(a5), 0.76 * np.sin(a5), color=COPPER, alpha=0.10)
    ax.plot(0.76 * np.cos(a5), 0.76 * np.sin(a5), color=COPPER, linewidth=2.1)
    # Flanking symmetry ticks
    ax.plot([-4.2, -1.5], [0, 0], color=NAVY, linewidth=0.9, alpha=0.45)
    ax.plot([1.5, 4.2], [0, 0], color=NAVY, linewidth=0.9, alpha=0.45)
    ax.scatter([-1.5, 1.5], [0, 0], color=TEAL, s=22)
    ax.set_xlim(-4.6, 4.6); ax.set_ylim(-1.05, 1.05); ax.set_aspect("equal")
    fig.savefig(os.path.join(FIG_DIR, "art_ch10.png"), dpi=300); plt.close(fig)

    # Ch 11: Conclusions — Open Horizon of Epistemic Humility
    fig, ax = _clean_art_fig()
    x = np.linspace(-4.5, 4.5, 1000)
    # Calm layered horizon waves tapering smoothly to zero at edges
    for i, a in enumerate(np.linspace(0.14, 0.78, 9)):
        y = a * np.exp(-0.20 * x ** 2)
        ax.plot(x, y, color=CMAP_NT(i / 8), linewidth=1.0, alpha=0.65)
    # Warm copper sunrise arc resting cleanly on the horizon
    arc = np.linspace(0, np.pi, 300)
    ax.fill(0.85 * np.cos(arc), 0.85 * np.sin(arc), color=COPPER, alpha=0.12)
    ax.plot(0.85 * np.cos(arc), 0.85 * np.sin(arc), color=COPPER, linewidth=2.5)
    ax.plot([-4.45, 4.45], [0, 0], color=NAVY, linewidth=1.3, solid_capstyle="round")
    ax.set_xlim(-4.6, 4.6); ax.set_ylim(-0.08, 1.05)
    fig.savefig(os.path.join(FIG_DIR, "art_ch11.png"), dpi=300); plt.close(fig)

    print("Saved all 11 chapter opening plates (art_ch01.png .. art_ch11.png)")


# =====================================================================
# 3. FIVE ESSENTIAL CHAPTER EXPLANATORY DIAGRAMS (300 DPI)
# =====================================================================
def make_fig0_bayesian_flow():
    """Ch. 3 (§3.2): How Bayesian Updating Works Without Double-Counting."""
    fig, ax = plt.subplots(figsize=(10.6, 4.2), dpi=300)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.86, bottom=0.06)
    ax.axis("off")

    def box(x, y, w, h, title, body, edge, fill):
        r = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.015,rounding_size=0.025",
                                   linewidth=1.6, edgecolor=edge, facecolor=fill, zorder=3)
        ax.add_patch(r)
        ax.text(x + w / 2, y + h - 0.065, title, ha="center", va="top", fontsize=9.2, fontweight="bold", color=edge, zorder=4)
        ax.text(x + w / 2, y + h / 2 - 0.04, body, ha="center", va="center", fontsize=8.0, color=NAVY, linespacing=1.35, zorder=4)

    box(0.02, 0.22, 0.21, 0.56, "1. Starting Priors", "23 mutually exclusive\nbranches summing to 100%\n(incl. 9% unconceived\nalternatives catch-all)", NAVY, "#F1F5F9")
    box(0.29, 0.14, 0.36, 0.71, "2. Six Independent Evidence Clusters",
        "• Cosmic Order & Fine-Tuning (Ch. 4)\n• Consciousness & Reason (Ch. 4)\n• Suffering & Evil (Ch. 8)\n• Divine Hiddenness (Ch. 8)\n• Natural Mechanisms & Biology (Ch. 4, 8)\n• Historical & Textual Claims (Ch. 5–7)\n(Cluster-capped to block double-counting)", TEAL, "#EDF5F4")
    box(0.71, 0.22, 0.27, 0.56, "3. Normalized Posterior\n& Stress-Tests", "Bayes' Theorem yields a\ncomparative scale — then tested\nvia Equal-5 priors (§10.15) &\n100,000 Monte Carlo runs", COPPER, "#FDF5EE")

    # Arrows
    for x1, x2 in [(0.235, 0.285), (0.655, 0.705)]:
        ax.annotate("", xy=(x2, 0.50), xytext=(x1, 0.50),
                    arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=2.0, mutation_scale=16))

    ax.text(0.50, 0.97, "How the Book Weighs Worldviews: Cluster-Capped Bayesian Updating (§3.2)", ha="center", va="top", fontsize=11.0, fontweight="bold", color=NAVY)
    ax.text(0.50, 0.04, "Key safeguard: 71 individual propositions are documented in Appendix A, but updating operates only through 6 conditionally independent parent clusters.", ha="center", va="bottom", fontsize=8.0, style="italic", color=SLATE)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    out = os.path.join(FIG_DIR, "fig0_bayesian_flow.png")
    fig.savefig(out, dpi=300); plt.close(fig)
    print("Saved", out)


def make_fig1f_christian_timeline():
    """Ch. 5 (§5.2): Early Christian Source Timeline & Nested C0–C4 Decomposition."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3), gridspec_kw={"width_ratios": [1.25, 1.0]}, dpi=300)
    fig.subplots_adjust(wspace=0.28, left=0.06, right=0.97, top=0.84, bottom=0.15)

    # Panel A: Chronological Attestation Timeline (30–100 CE)
    events = [
        (30,  "Crucifixion\n(~30–33 CE)", 0.55, COPPER),
        (36,  "1 Cor 15 Creed\n(~33–38 CE)", -0.58, TEAL),
        (54,  "Paul's Letters\n(50s CE)", 0.55, NAVY),
        (70,  "Gospel of Mark\n(~70 CE)", -0.58, NAVY),
        (83,  "Matthew & Luke\n(~80–85 CE)", 0.55, TEAL),
        (94,  "Gospel of John\n(~90–95 CE)", -0.58, SLATE),
    ]
    ax1.axhline(0, color=NAVY, linewidth=2.0, zorder=2)
    for yr, lbl, dy, col in events:
        ax1.plot([yr, yr], [0, dy * 0.72], color=col, linewidth=1.3, linestyle="--")
        ax1.scatter([yr], [0], color=col, edgecolor="white", linewidth=1.3, s=64, zorder=5)
        va = "bottom" if dy > 0 else "top"
        ax1.text(yr, dy * 0.78, lbl, ha="center", va=va, fontsize=7.9, fontweight="bold", color=col)
    ax1.set_xlim(22, 104); ax1.set_ylim(-1.12, 1.12)
    ax1.set_xlabel("Approximate Date (CE)", fontsize=8.8, fontweight="bold")
    ax1.set_yticks([])
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False); ax1.spines["left"].set_visible(False)
    ax1.set_title("A. Early Christian Written Attestation Window", fontsize=9.8, fontweight="bold", loc="left", pad=10)

    # Panel B: Nested C0–C4 Prior Splitting (Why Nicene starts at 1.79% not 3.36%)
    labels = ["C0: Vindication only\n(non-Nicene)", "C1: Prophetic\nnon-Nicene", "C2: Nicene\n(no stronger text)", "C3: Inspired\nfallible Nicene", "C4: Strict\ninerrancy Nicene"]
    priors = [1.12, 0.45, 0.67, 0.67, 0.45]
    posts = [1.79, 0.33, 0.50, 0.58, 0.17]
    y = np.arange(len(labels))
    h = 0.35
    ax2.barh(y + h / 2, priors, height=h, color=GRID, edgecolor=NAVY, linewidth=0.7, label="Starting Prior (%)")
    ax2.barh(y - h / 2, posts, height=h, color=[SLATE, SLATE, TEAL, COPPER, TEAL], label="Baseline Posterior (%)")
    for i, (pr, po) in enumerate(zip(priors, posts)):
        ax2.text(max(pr, po) + 0.06, i, f"{po:.2f}%", va="center", fontsize=8.0, fontweight="bold", color=NAVY)
    ax2.set_yticks(y); ax2.set_yticklabels(labels, fontsize=7.8)
    ax2.invert_yaxis()
    ax2.set_xlim(0, 2.35)
    ax2.set_xlabel("Share of 100% Partition (%)", fontsize=8.8, fontweight="bold")
    ax2.set_title("B. Nested C0–C4 Christian Sub-Branches (§9.12)", fontsize=9.8, fontweight="bold", loc="left", pad=10)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)
    ax2.legend(loc="lower right", fontsize=7.6, frameon=True, facecolor="white", edgecolor=GRID)

    out = os.path.join(FIG_DIR, "fig1f_christian_timeline.png")
    fig.savefig(out, dpi=300); plt.close(fig)
    print("Saved", out)


def make_fig1g_quran_timeline():
    """Ch. 6 (§6.3): Early Qur'anic Transmission, ʿUthmānic Standardization & Manuscripts."""
    fig, ax = plt.subplots(figsize=(10.8, 3.6), dpi=300)
    fig.subplots_adjust(left=0.04, right=0.96, top=0.84, bottom=0.18)

    events = [
        (610, "610–632 CE\nProclamation &\nOral Recitation", 0.62, TEAL),
        (632, "632–644 CE\nEarly Companion Codices\n(Ibn Masʿūd, Ubayy, Ḥafṣa)", -0.68, NAVY),
        (650, "~650 CE\nʿUthmānic Standardization\n(rival copies burned, §6.3.2)", 0.65, COPPER),
        (665, "~645–675 CE\nBirmingham & Sana'a\nPalimpsest (lower text)", -0.68, TEAL),
        (675, "~649–675 CE\nTübingen Fragment\n(postdates Sura 30 recovery)", 0.62, NAVY),
        (715, "~700–750 CE\nTopkapı & Samarkand\nEarly Complete Codices", -0.68, SLATE),
    ]
    ax.axhline(0, color=NAVY, linewidth=2.2, zorder=2)
    # Shaded standardization bottleneck band
    ax.axvspan(647, 654, color=COPPER, alpha=0.14, zorder=1)
    for yr, lbl, dy, col in events:
        ax.plot([yr, yr], [0, dy * 0.72], color=col, linewidth=1.35, linestyle="--")
        ax.scatter([yr], [0], color=col, edgecolor="white", linewidth=1.4, s=72, zorder=5)
        va = "bottom" if dy > 0 else "top"
        ax.text(yr, dy * 0.78, lbl, ha="center", va=va, fontsize=7.9, fontweight="bold", color=col)

    ax.set_xlim(600, 728); ax.set_ylim(-1.18, 1.18)
    ax.set_xlabel("Approximate Date (CE)", fontsize=9.0, fontweight="bold")
    ax.set_yticks([])
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False); ax.spines["left"].set_visible(False)
    ax.set_title("Early Qur'anic Transmission & Manuscript Timeline: What Standardization Preserves and Hides (§6.3.2)", fontsize=10.2, fontweight="bold", loc="left", pad=10)
    out = os.path.join(FIG_DIR, "fig1g_quran_timeline.png")
    fig.savefig(out, dpi=300); plt.close(fig)
    print("Saved", out)


def make_fig1h_moral_profiles():
    """Ch. 8 (§8.12): Nine-Tradition Moral Rubric Profile (Table 40 Visualized)."""
    fig, ax = plt.subplots(figsize=(10.2, 4.3), dpi=300)
    fig.subplots_adjust(left=0.22, right=0.94, top=0.84, bottom=0.14)

    trads = [
        "Buddhism", "Jainism", "Judaism", "Sikhism",
        "Christianity", "Islam", "Hindu sample", "Confucianism", "Daoism"
    ]
    scores = [22, 22, 20, 20, 19, 19, 19, 18, 17]
    colors = [TEAL, TEAL, NAVY, NAVY, COPPER, COPPER, COPPER, SLATE, SLATE]
    y = np.arange(len(trads))

    bars = ax.barh(y, scores, height=0.58, color=colors, zorder=3)
    ax.axvline(24, color=GRID, linestyle="--", linewidth=1.2)
    for i, s in enumerate(scores):
        ax.text(s + 0.35, i, f"{s} / 24", va="center", fontsize=8.6, fontweight="bold", color=NAVY)

    ax.set_yticks(y); ax.set_yticklabels(trads, fontsize=9.0, fontweight="bold")
    ax.invert_yaxis()
    ax.set_xlim(0, 26.2)
    ax.set_xlabel("Illustrative 8-Criterion Rubric Total (max 24; not entered into Ch. 9)", fontsize=8.8, fontweight="bold")
    ax.set_title("Moral Teachings Sampled Across Nine Traditions (Table 40; Read with Contextual Filter §8.12.5)", fontsize=10.0, fontweight="bold", loc="left", pad=10)
    ax.grid(axis="x", color=GRID, linewidth=0.7, zorder=0)
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    out = os.path.join(FIG_DIR, "fig1h_moral_profiles.png")
    fig.savefig(out, dpi=300); plt.close(fig)
    print("Saved", out)


def make_fig7b_five_family_flip():
    """Ch. 10 (§10.15): The Five-Family Ranking Reversal at a Glance."""
    fig, ax = plt.subplots(figsize=(10.4, 4.3), dpi=300)
    fig.subplots_adjust(left=0.08, right=0.96, top=0.82, bottom=0.16)

    regimes = [
        "Paper Baseline\n(23-branch priors)",
        "Equal 5 Macro-Families\n(RANKING FLIPS!)",
        "Equal 9 Families\n(Nat. gets 3 slots)",
        "Equal 3 Macro-Groups\n(1/3 each)"
    ]
    nat_vals = [43.13, 20.10, 32.00, 33.76]
    purp_vals = [36.18, 33.81, 30.26, 25.62]
    x = np.arange(len(regimes))
    w = 0.34

    b1 = ax.bar(x - w / 2, nat_vals, width=w, color=NAVY, label="Naturalism (all 3 branches)", zorder=3)
    b2 = ax.bar(x + w / 2, purp_vals, width=w, color=COPPER, label="Purposive Ultimate Reality (Theism + Deism + Limited)", zorder=3)

    # Subtle highlight box around Equal-5 column
    ax.axvspan(0.55, 1.45, color=COPPER, alpha=0.08, zorder=1)
    ax.text(1.0, 44.5, "Purposive overtakes\nNaturalism (+13.7 pts)", ha="center", va="center",
            fontsize=8.2, fontweight="bold", color=COPPER,
            bbox=dict(boxstyle="round,pad=0.3", facecolor="#FDF5EE", edgecolor=COPPER, lw=1.0))

    for bar, v in zip(b1, nat_vals):
        ax.text(bar.get_x() + bar.get_width() / 2, v + 0.9, f"{v:.1f}%", ha="center", va="bottom", fontsize=8.4, fontweight="bold", color=NAVY)
    for bar, v in zip(b2, purp_vals):
        ax.text(bar.get_x() + bar.get_width() / 2, v + 0.9, f"{v:.1f}%", ha="center", va="bottom", fontsize=8.4, fontweight="bold", color=COPPER)

    ax.set_xticks(x); ax.set_xticklabels(regimes, fontsize=8.6, fontweight="bold")
    ax.set_ylim(0, 52)
    ax.set_ylabel("Posterior Share (%)", fontsize=9.2, fontweight="bold")
    ax.set_title("Structural Fairness Audit: How Grouping Starting Priors Flips Who Leads (§10.15, Table 65f)", fontsize=10.2, fontweight="bold", loc="left", pad=12)
    ax.grid(axis="y", color=GRID, linewidth=0.7, zorder=0)
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    ax.legend(loc="upper right", fontsize=8.2, frameon=True, facecolor="white", edgecolor=GRID)
    out = os.path.join(FIG_DIR, "fig7b_five_family_flip.png")
    fig.savefig(out, dpi=300); plt.close(fig)
    print("Saved", out)


def main():
    make_cover_perfected()
    make_cover_sepia()
    make_cover_dark()
    make_chapter_plates()
    make_fig0_bayesian_flow()
    make_fig1f_christian_timeline()
    make_fig1g_quran_timeline()
    make_fig1h_moral_profiles()
    make_fig7b_five_family_flip()


if __name__ == "__main__":
    main()
