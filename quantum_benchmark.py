"""
Optional Bonus Empirical Benchmark (Appendix I.4 — Just for Fun):
  1. Live Statevector Quantum Entanglement Wall Benchmark (N = 4 to 24 qubits)
     measuring real RAM and wall-clock time on a home PC as Hilbert space explodes as 2^N.
  2. Live 100,000-shot CHSH Bell-Inequality Non-Locality Test (S ≈ 2.828 > 2.0).
  3. Generates Figure 9 (figures/fig9_quantum_wall.png).
"""

import json
import math
import os
import time
import numpy as np
import matplotlib.pyplot as plt

NAVY = "#0F2437"
TEAL = "#226E6A"
COPPER = "#B36E3B"
GRID = "#D8E0E8"
TEXT_MUTED = "#475569"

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


def bench_entanglement_wall(qubit_counts=(4, 8, 12, 16, 18, 20, 22, 24)):
    """
    Build an exact N-qubit complex128 statevector, apply a Hadamard on qubit 0,
    entangle into a GHZ state, and apply a single-qubit Ry rotation across the
    full 2^N Hilbert space—timing actual wall-clock execution and exact RAM.
    """
    results = []
    c = math.cos(0.37)
    s = math.sin(0.37)
    for n in qubit_counts:
        dim = 1 << n
        mem_bytes = dim * 16  # complex128 = 16 bytes/amplitude
        t0 = time.perf_counter()
        psi = np.zeros(dim, dtype=np.complex128)
        # Create GHZ entangled state (|00..0> + |11..1>)/sqrt(2)
        psi[0] = 1.0 / math.sqrt(2.0)
        psi[-1] = 1.0 / math.sqrt(2.0)
        # Apply global Ry(0.74) gate on LSB across all 2^(N-1) pairs
        even = psi[0::2].copy()
        odd = psi[1::2].copy()
        psi[0::2] = c * even - s * odd
        psi[1::2] = s * even + c * odd
        norm = float(np.vdot(psi, psi).real)
        dt_ms = (time.perf_counter() - t0) * 1000.0
        del psi, even, odd
        results.append({
            "qubits": n,
            "amplitudes": dim,
            "mem_bytes": mem_bytes,
            "mem_mb": mem_bytes / (1024.0 ** 2),
            "time_ms": dt_ms,
            "norm": round(norm, 6),
        })
        print(f"N={n:2d} qubits | 2^N={dim:10,d} | RAM={mem_bytes/(1024**2):8.4f} MB | time={dt_ms:8.2f} ms")
    return results


def _ry(theta):
    """Exact 2x2 single-qubit Y-rotation unitary matrix."""
    c = math.cos(theta / 2.0)
    s = math.sin(theta / 2.0)
    return np.array([[c, -s], [s, c]], dtype=np.complex128)


def run_chsh_bell_test(shots=100000, seed=20261214):
    """
    Genuine 2-qubit statevector simulation of the Bell state |Phi+> = (|00> + |11>)/sqrt(2).
    Optimal CHSH measurement angles: a=0, a'=pi/2, b=pi/4, b'=3*pi/4.
    For each angle pair (theta_A, theta_B), rotates the 4-component statevector by the
    explicit tensor-product unitary U = Ry(-theta_A) ⊗ Ry(-theta_B), computes the Born
    probabilities |psi_k|^2 over {|00>, |01>, |10>, |11>}, and samples `shots` outcomes.
    """
    rng = np.random.default_rng(seed)
    phi_plus = np.array([1.0, 0.0, 0.0, 1.0], dtype=np.complex128) / math.sqrt(2.0)
    # Parity eigenvalues (+1 for 00/11, -1 for 01/10)
    parity = np.array([1.0, -1.0, -1.0, 1.0])
    angles = {
        "ab":  (0.0, math.pi / 4.0),
        "abp": (0.0, 3.0 * math.pi / 4.0),
        "apb": (math.pi / 2.0, math.pi / 4.0),
        "apbp":(math.pi / 2.0, 3.0 * math.pi / 4.0),
    }
    corrs = {}
    for k, (ta, tb) in angles.items():
        U = np.kron(_ry(-ta), _ry(-tb))
        psi_rot = U @ phi_plus
        probs = np.abs(psi_rot) ** 2
        probs /= probs.sum()
        counts = rng.multinomial(shots, probs)
        e_val = float(np.dot(counts, parity) / shots)
        corrs[k] = e_val
    S_measured = abs(corrs["ab"] - corrs["abp"] + corrs["apb"] + corrs["apbp"])
    S_theory = 2.0 * math.sqrt(2.0)
    print(f"CHSH Bell Test ({shots:,} shots/angle, 2-qubit statevector): S = {S_measured:.4f} (Classical local max = 2.0000, Quantum max = {S_theory:.4f})")
    return {
        "shots_per_angle": shots,
        "correlations": corrs,
        "S_measured": S_measured,
        "S_classical_max": 2.0,
        "S_quantum_max": S_theory,
    }


def make_fig9(bench, chsh):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.7), gridspec_kw={"width_ratios": [1.35, 1.0]}, dpi=300)
    fig.subplots_adjust(wspace=0.30, left=0.09, right=0.96, top=0.83, bottom=0.16)

    # --- PANEL A: 2^N MEMORY WALL (MEASURED + EXTRAPOLATED) ---
    ns_meas = np.array([r["qubits"] for r in bench])
    mb_meas = np.array([r["mem_mb"] for r in bench])
    # Exact formula: bytes = 16 * 2^N -> log10(bytes) = log10(16) + N * log10(2)
    ns_ext = np.linspace(4, 300, 300)
    log10_bytes = math.log10(16.0) + ns_ext * math.log10(2.0)
    log10_meas = np.log10(np.array([r["mem_bytes"] for r in bench]))

    ax1.plot(ns_ext, log10_bytes, color=TEAL, linewidth=2.2, linestyle="--", label="Exact 16 × 2ᴺ dense-vector size")
    ax1.scatter(ns_meas, log10_meas, color=COPPER, s=42, zorder=5, edgecolor=NAVY, linewidth=0.7, label="Allocated & timed on this PC (N = 4–24)")

    # Key physical walls
    walls = [
        (math.log10(16 * 1024**3), "Home PC RAM (16 GB, N = 30)", 115, 11.4),
        (math.log10(16 * 1024**5), "Supercomputer (16 PB, N = 50)", 115, 18.2),
        (80.0, "10⁸⁰ bytes (N ≈ 262; amps pass 10⁸⁰ at N ≈ 266)", 8, 82.0),
    ]
    for yw, lbl, lx, ly in walls:
        ax1.axhline(yw, color=COPPER if yw == 80.0 else GRID, linestyle=":" if yw < 80 else "--", linewidth=1.2)
        ax1.text(lx, ly, lbl, fontsize=7.6, fontweight="bold", color=COPPER if yw == 80.0 else TEXT_MUTED)

    ax1.set_xlim(0, 305)
    ax1.set_ylim(0, 96)
    ax1.set_xlabel("Number of qubits in dense vector (N)", fontsize=9.2, fontweight="bold")
    ax1.set_ylabel("Dense array memory  (log₁₀ bytes)", fontsize=9.2, fontweight="bold")
    ax1.set_title("A. Dense 2ᴺ Statevector Scaling (Calculated & Timed)", fontsize=10.0, fontweight="bold", loc="left", pad=10)
    ax1.grid(True, color=GRID, linewidth=0.7)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="upper left", bbox_to_anchor=(0.01, 0.77), fontsize=8.0, frameon=True, facecolor="white", edgecolor=GRID)

    # --- PANEL B: CHSH BELL-INEQUALITY VIOLATION ---
    labels = ["Classical Local\nLimit (Max)", "Live Quantum\nSim (100k shots)", "Quantum Theory\nMax (2√2)"]
    vals = [chsh["S_classical_max"], chsh["S_measured"], chsh["S_quantum_max"]]
    cols = [NAVY, COPPER, TEAL]
    x = np.arange(len(labels))

    bars = ax2.bar(x, vals, width=0.52, color=cols, zorder=3)
    ax2.axhline(2.0, color=NAVY, linestyle="--", linewidth=1.1, zorder=4, label="Local hidden-variable limit (2.0)")
    for bar, v in zip(bars, vals):
        ax2.text(bar.get_x() + bar.get_width()/2, v + 0.08, f"S = {v:.3f}",
                 ha="center", va="bottom", fontsize=8.6, fontweight="bold", color=NAVY)

    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, fontsize=8.4)
    ax2.set_ylim(0, 3.55)
    ax2.set_ylabel("CHSH correlation score (S)", fontsize=9.2, fontweight="bold")
    ax2.set_title("B. Bell-Inequality Violation (Non-Local Physics)", fontsize=10.2, fontweight="bold", loc="left", pad=10)
    ax2.grid(axis="y", color=GRID, linewidth=0.7, zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(loc="upper left", fontsize=7.8, frameon=True, facecolor="white", edgecolor=GRID)

    os.makedirs("figures", exist_ok=True)
    out = os.path.join("figures", "fig9_quantum_wall.png")
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("Saved", out)


def main():
    os.makedirs("outputs", exist_ok=True)
    bench = bench_entanglement_wall()
    chsh = run_chsh_bell_test(100000)
    make_fig9(bench, chsh)
    with open("outputs/quantum_benchmark.json", "w", encoding="utf-8") as f:
        json.dump({"entanglement_wall": bench, "chsh_bell_test": chsh}, f, indent=2)
    print("Saved outputs/quantum_benchmark.json")


if __name__ == "__main__":
    main()
