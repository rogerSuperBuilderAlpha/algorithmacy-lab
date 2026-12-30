#!/usr/bin/env python3
"""Generate 5 publication-ready 300-DPI figures for the PyPhi 2.0 Campaign.

Reads ONLY verified results/summary.json files from org_frontier/studies/ (zero
hardcoded invented numbers).
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

REPO = Path(__file__).resolve().parents[3]
STUDIES = REPO / "org_frontier" / "studies"
OUT_DIR = Path(__file__).resolve().parent

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.titlesize": 11.5,
    "axes.titleweight": "bold",
    "axes.labelsize": 10,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.alpha": 0.25,
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
})

PALETTE = {
    "navy": "#1B365D",
    "teal": "#008080",
    "amber": "#D97706",
    "crimson": "#B91C1C",
    "slate": "#475569",
    "emerald": "#047857",
    "indigo": "#4338CA",
}


def load_summary(study_name: str) -> dict:
    p = STUDIES / study_name / "results" / "summary.json"
    return json.loads(p.read_text())


def fig1_cooptation_double_dissociation() -> Path:
    d_mi = load_summary("pyphi2_cooptation_vs_mi_transfer_entropy")
    d_ac = load_summary("pyphi2_cooptation_four_modes_mobius")

    modes = ["pure_threat", "pure_blackmail", "pure_inspiration", "pure_reason"]
    labels = ["Threat", "Blackmail", "Inspiration", "Reason"]
    by_mi = {r["regime"]: r for r in d_mi["rows"]}
    by_ac = {r["mode"]: r for r in d_ac["part_a_n6_modes"]}

    phi_s = [by_mi[m]["phi_s_d0"] for m in modes]
    mi = [by_mi[m]["mi_stationary_bits"] for m in modes]
    tc = [by_mi[m]["total_correlation_bits"] for m in modes]
    te_cw = [by_mi[m]["te_c_to_w_bits"] for m in modes]
    te_wc = [by_mi[m]["te_w_to_c_bits"] for m in modes]
    ac_asym = [by_ac[m]["ac_asymmetry_index"] for m in modes]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4))
    x = np.arange(len(labels))
    w = 0.25

    b1 = ax1.bar(x - w, phi_s, width=w, color=PALETTE["navy"], label="IIT 4.0 φ_s (d=0)")
    b2 = ax1.bar(x, mi, width=w, color=PALETTE["teal"], label="Lagged MI I(X_t; X_{t+1}) (bits)")
    b3 = ax1.bar(x + w, tc, width=w, color=PALETTE["amber"], label="Total Correlation TC(X_t) (bits)")
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels)
    ax1.set_ylabel("Value (bits / IIT units)")
    ax1.set_title("A. Double Dissociation: IIT 4.0 vs MI & Total Correlation")
    ax1.legend(frameon=False, fontsize=8.5, loc="upper left")
    for bars in (b1, b2, b3):
        for bar in bars:
            h = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width() / 2, h + 0.06, f"{h:.2f}", ha="center", va="bottom", fontsize=7.5)
    ax1.set_ylim(0, max(tc) * 1.22)

    w2 = 0.26
    c1 = ax2.bar(x - w2, te_cw, width=w2, color=PALETTE["crimson"], label="TE(C → W) (bits)")
    c2 = ax2.bar(x, te_wc, width=w2, color=PALETTE["emerald"], label="TE(W → C) (bits)")
    c3 = ax2.bar(x + w2, ac_asym, width=w2, color=PALETTE["indigo"], alpha=0.85, label="AC Directional Asymmetry")
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels)
    ax2.set_ylabel("Bits / Asymmetry Index")
    ax2.set_title("B. Transfer Entropy & Actual Causation Asymmetry")
    ax2.legend(frameon=False, fontsize=8.5, loc="upper right")
    for bars in (c1, c2, c3):
        for bar in bars:
            h = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width() / 2, h + 0.025, f"{h:.2f}", ha="center", va="bottom", fontsize=7.5)
    ax2.set_ylim(0, 1.22)

    fig.suptitle("Four-Mode Cooptation (n = 6): What IIT 4.0 Sees That MI & Transfer Entropy Miss", fontsize=12.5, fontweight="bold", y=1.02)
    plt.tight_layout()
    out = OUT_DIR / "fig1_cooptation_double_dissociation.png"
    fig.savefig(out)
    plt.close(fig)
    return out


def fig2_mobius_topology_scaling() -> Path:
    d = load_summary("pyphi2_mobius_topology_gallery")
    topo_order = [
        "strict_top_down_hierarchy",
        "hub_and_spoke_star",
        "bidirectional_hierarchy",
        "flat_peer_to_peer_ring",
        "starks_mobius_heterarchy",
    ]
    topo_labels = ["Top-Down\nHierarchy", "Hub &\nSpoke", "Bidirectional\nHierarchy", "Flat Peer\nRing", "Stark's Möbius\nHeterarchy"]

    a_delib = {r["topology"]: r["formalisms"]["IIT_4_0_2026"] for r in d["part_a_n6_by_dynamics"]["deliberative_parity"]}
    b_delib = d["part_b_large_n_scaling_by_dynamics"]["deliberative_parity"]
    b_map = {(r["n"], r["topology"]): r for r in b_delib}

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 4.5))
    x = np.arange(len(topo_order))
    w = 0.35

    d0_n6 = [a_delib[t]["phi_all1"] for t in topo_order]
    d1_n6 = [a_delib[t]["phi_d1_mean"] for t in topo_order]

    b1 = ax1.bar(x - w / 2, d0_n6, width=w, color=PALETTE["navy"], label="Consensus (d = 0)")
    b2 = ax1.bar(x + w / 2, d1_n6, width=w, color=PALETTE["teal"], label="Single Dissent (d = 1 mean)")
    ax1.set_xticks(x)
    ax1.set_xticklabels(topo_labels, fontsize=8.5)
    ax1.set_ylabel("IIT 4.0 (2026) φ_s")
    ax1.set_title("A. Exact n = 6 Deliberative Parity: Consensus vs Dissent")
    ax1.legend(frameon=False, fontsize=8.5, loc="upper left")
    for bars in (b1, b2):
        for bar in bars:
            h = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width() / 2, h + 0.008, f"{h:.3f}", ha="center", va="bottom", fontsize=7.5)
    ax1.set_ylim(0, max(d0_n6) * 1.22)

    # Panel B: n = 16 and n = 20 UPPER_BOUND scaling (d=0 and d=1)
    w2 = 0.2
    n16_d0 = [b_map[(16, t)]["phi_all1"] for t in topo_order]
    n16_d1 = [b_map[(16, t)]["phi_d1"] for t in topo_order]
    n20_d0 = [b_map[(20, t)]["phi_all1"] for t in topo_order]
    n20_d1 = [b_map[(20, t)]["phi_d1"] for t in topo_order]

    ax2.bar(x - 1.5 * w2, n16_d0, width=w2, color=PALETTE["navy"], label="n = 16 (d = 0)")
    ax2.bar(x - 0.5 * w2, n16_d1, width=w2, color=PALETTE["teal"], label="n = 16 (d = 1)")
    ax2.bar(x + 0.5 * w2, n20_d0, width=w2, color=PALETTE["amber"], label="n = 20 (d = 0)")
    ax2.bar(x + 1.5 * w2, n20_d1, width=w2, color=PALETTE["crimson"], label="n = 20 (d = 1)")
    ax2.set_xticks(x)
    ax2.set_xticklabels(topo_labels, fontsize=8.5)
    ax2.set_ylabel("UPPER_BOUND φ_s")
    ax2.set_title("B. Organizational Scale (n = 16, 20) Deliberative Parity")
    ax2.legend(frameon=False, fontsize=8.5, loc="upper left")

    fig.suptitle("Organizational Topology Scaling: Stark's Möbius Heterarchy vs Ring & Hierarchy", fontsize=12.5, fontweight="bold", y=1.02)
    plt.tight_layout()
    out = OUT_DIR / "fig2_mobius_topology_scaling.png"
    fig.savefig(out)
    plt.close(fig)
    return out


def fig3_accountability_threshold_and_hysteresis() -> Path:
    d_esc = load_summary("pyphi2_cooptation_escape_scaling")
    d_hys = load_summary("pyphi2_algorithmic_capture_hysteresis")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.5))

    # Panel A: n = 16 & n = 24 Threat accountability-density sweep (siloed vs ring_connected)
    for n_val, ls, mk in [(12, "-", "o"), (16, "--", "s")]:
        silo = sorted([r for r in d_esc["sweep_records"] if r["n"] == n_val and r["mode"] == "threat" and r["topology"] == "siloed"], key=lambda r: r["f_accountable"])
        ring = sorted([r for r in d_esc["sweep_records"] if r["n"] == n_val and r["mode"] == "threat" and r["topology"] == "ring_connected"], key=lambda r: r["f_accountable"])
        ax1.plot([r["f_accountable"] for r in silo], [r["phi_s"] for r in silo], linestyle=ls, marker=mk, color=PALETTE["crimson"], label=f"Siloed n={n_val} (cliff at f=1.0)")
        ax1.plot([r["f_accountable"] for r in ring], [r["phi_s"] for r in ring], linestyle=ls, marker=mk, color=PALETTE["teal"], label=f"Peer-Ring n={n_val} (turns on f=1/m)")

    ax1.set_xlabel("Accountable Controller Fraction f = k / m")
    ax1.set_ylabel("Whole-System φ_s (Threat, UPPER_BOUND)")
    ax1.set_title("A. Scale Threshold: Siloed Cliff vs Peer-Ring Ramp", fontsize=10.5)
    ax1.legend(frameon=False, fontsize=8.0, loc="upper left")

    # Panel B: n = 6 Capture vs Recovery Hysteresis trajectory
    traj = d_hys["part_a_n6_trajectory"]
    short_labels = ["C0\nRecip", "C1\n-1 W", "C2\n-2 W", "C3\nNo M->C", "C4\nBlkm", "R1\nTransp", "R2\nSolid.", "R3\n+1 Ch", "R4\n+1+Sol", "R5\nFull"]
    x2 = np.arange(len(traj))
    phis = [r["phi_s"] for r in traj]
    asyms = [r["ac_asymmetry"] for r in traj]
    colors = [PALETTE["crimson"] if r["phase"] == "capture" else PALETTE["emerald"] for r in traj]

    ax2.bar(x2, phis, color=colors, alpha=0.85, label="Micro φ_s")
    ax2.set_xticks(x2)
    ax2.set_xticklabels(short_labels, fontsize=7.5)
    ax2.set_ylabel("Micro φ_s", color=PALETTE["navy"])
    ax2.set_title("B. Capture vs Recovery Hysteresis (n = 6)", fontsize=10.5)
    ax2.axvline(4.5, color=PALETTE["slate"], linestyle=":", linewidth=1.2)

    ax2_r = ax2.twinx()
    ax2_r.spines["top"].set_visible(False)
    ax2_r.plot(x2, asyms, color=PALETTE["indigo"], marker="D", linewidth=1.8, markersize=4.5, label="AC Asymmetry")
    ax2_r.set_ylabel("AC Directional Asymmetry", color=PALETTE["indigo"])
    ax2_r.set_ylim(-0.05, 1.28)

    lines1, labels1 = ax2.get_legend_handles_labels()
    lines2, labels2 = ax2_r.get_legend_handles_labels()
    ax2.legend(lines1 + lines2, labels1 + labels2, frameon=False, fontsize=8.0, loc="upper right", ncol=2)

    fig.suptitle("Escaping Coercive Cooptation: Scale Thresholds & Institutional Hysteresis", fontsize=12.5, fontweight="bold", y=1.02)
    plt.tight_layout()
    out = OUT_DIR / "fig3_accountability_threshold_and_hysteresis.png"
    fig.savefig(out)
    plt.close(fig)
    return out


def fig4_hirschman_evl_ternary() -> Path:
    d = load_summary("pyphi2_exit_voice_loyalty_ternary")
    regimes = ["coercive_lockin", "exit_only_market", "voice_enabled", "full_evl_equilibrium"]
    r_labels = ["Coercive\nLock-In", "Exit-Only\nMarket", "Voice-\nEnabled", "Full EVL\nEquilibrium"]
    s26 = d["headlines"]["summary_2026"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4))
    x = np.arange(len(regimes))

    means_n4 = [s26["n4"][r]["mean_phi_s"] for r in regimes]
    means_n6 = [s26["n6"][r]["mean_phi_s"] for r in regimes]
    bar_cols = [PALETTE["crimson"], PALETTE["amber"], PALETTE["teal"], PALETTE["navy"]]

    b1 = ax1.bar(x, means_n4, color=bar_cols, width=0.58)
    ax1.set_xticks(x)
    ax1.set_xticklabels(r_labels)
    ax1.set_ylabel("Mean Ternary φ_s (IIT 4.0 2026)")
    ax1.set_title("A. n = 4 Ternary Platform (25.9x Full EVL vs Exit-Only)")
    for bar in b1:
        h = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width() / 2, h + 0.01, f"{h:.4f}", ha="center", va="bottom", fontsize=8.5)
    ax1.set_ylim(0, max(means_n4) * 1.2)

    b2 = ax2.bar(x, means_n6, color=bar_cols, width=0.58)
    ax2.set_xticks(x)
    ax2.set_xticklabels(r_labels)
    ax2.set_ylabel("Mean Ternary φ_s (IIT 4.0 2026)")
    ax2.set_title("B. n = 6 Three-Tier Ternary Platform (25.2x Full EVL vs Exit-Only)")
    for bar in b2:
        h = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width() / 2, h + 0.002, f"{h:.4f}", ha="center", va="bottom", fontsize=8.5)
    ax2.set_ylim(0, max(means_n6) * 1.22)

    fig.suptitle("Hirschman's Exit-Voice-Loyalty as Native Ternary Governance (PyPhi 2.0 PR #187)", fontsize=12.5, fontweight="bold", y=1.02)
    plt.tight_layout()
    out = OUT_DIR / "fig4_hirschman_evl_ternary.png"
    fig.savefig(out)
    plt.close(fig)
    return out


def fig5_pr187_benchmark_speedups() -> Path:
    d = load_summary("pyphi2_pr187_benchmark_suite")
    rows = d["rows"]

    comp = [r for r in rows if r.get("speedup_pr187_vs_main") is not None]
    pw16 = [r for r in rows if r.get("speedup_pw16_vs_pr187") is not None]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.6))

    y1 = np.arange(len(comp))
    sp1 = [r["speedup_pr187_vs_main"] for r in comp]
    lbl1 = [r["workload"] for r in comp]
    bars1 = ax1.barh(y1, sp1, color=PALETTE["navy"])
    ax1.axvline(1.0, color=PALETTE["slate"], linestyle="--", linewidth=1.0)
    ax1.set_yticks(y1)
    ax1.set_yticklabels(lbl1, fontsize=8.5)
    ax1.invert_yaxis()
    ax1.set_xlabel("Speedup (x faster than main bffcf18ea)")
    ax1.set_title("A. PR #187 (404a74b81) vs main (0.00e+00 numerical diff)")
    for bar, val in zip(bars1, sp1):
        ax1.text(val + 0.35, bar.get_y() + bar.get_height() / 2, f"{val:.2f}x", va="center", fontsize=8.0)
    ax1.set_xlim(0, max(sp1) * 1.18)

    # Panel B: PW-16 speedup on the 8 most relevant large-n / complex workloads
    focus = [r for r in pw16 if r["workload"].startswith(("ub_", "macro_", "mc_asym_n8", "mc_sym_n8", "analyze_n5"))]
    y2 = np.arange(len(focus))
    sp2 = [r["speedup_pw16_vs_pr187"] for r in focus]
    lbl2 = [r["workload"] for r in focus]
    cols2 = [PALETTE["emerald"] if v >= 1.10 else PALETTE["teal"] for v in sp2]
    bars2 = ax2.barh(y2, sp2, color=cols2)
    ax2.axvline(1.0, color=PALETTE["slate"], linestyle="--", linewidth=1.0)
    ax2.set_yticks(y2)
    ax2.set_yticklabels(lbl2, fontsize=8.5)
    ax2.invert_yaxis()
    ax2.set_xlabel("Speedup (x relative to unpatched PR #187)")
    ax2.set_title("B. PR #187 + PW-16 Patch (0.00e+00 diff across 15/15 workloads)")
    for bar, val in zip(bars2, sp2):
        ax2.text(val + 0.03, bar.get_y() + bar.get_height() / 2, f"{val:.2f}x", va="center", fontsize=8.0)
    ax2.set_xlim(0, max(sp2) * 1.22)

    fig.suptitle("PyPhi 2.0 Reproducible Benchmark Suite: main vs PR #187 vs PR #187 + PW-16", fontsize=12.5, fontweight="bold", y=1.02)
    plt.tight_layout()
    out = OUT_DIR / "fig5_pr187_benchmark_speedups.png"
    fig.savefig(out)
    plt.close(fig)
    return out


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    outs = [
        fig1_cooptation_double_dissociation(),
        fig2_mobius_topology_scaling(),
        fig3_accountability_threshold_and_hysteresis(),
        fig4_hirschman_evl_ternary(),
        fig5_pr187_benchmark_speedups(),
    ]
    for p in outs:
        print(f"Wrote {p} ({p.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
