#!/usr/bin/env python3
"""Generate Extended Publication Figure Pack Part 3 (fig11..fig15) at 300 DPI.

Reads ONLY verified results/summary.json files from org_frontier/studies/
(zero hardcoded invented numbers). Matches generate_figures_part2.py styling.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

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
    "purple": "#7C3AED",
}


def load_summary(study_name: str) -> dict:
    p = STUDIES / study_name / "results" / "summary.json"
    return json.loads(p.read_text())


def one(rows, **conditions):
    matches = [r for r in rows if all(r.get(k) == v for k, v in conditions.items())]
    if len(matches) != 1:
        raise ValueError(f"Expected one record for {conditions}, found {len(matches)}")
    return matches[0]


def fmt(v: float) -> str:
    if v == 0:
        return "0"
    if abs(v) < 0.001:
        return f"{v:.4f}"
    return f"{v:.3f}"


def finish(fig, title: str, name: str, note: str | None = None) -> Path:
    fig.suptitle(title, fontsize=13, fontweight="bold")
    fig.get_layout_engine().set(w_pad=0.10, h_pad=0.12, wspace=0.06, hspace=0.06)
    if note:
        fig.supxlabel(note, fontsize=9, color=PALETTE["slate"])
    for ax in fig.axes:
        ax.set_axisbelow(True)
    out = OUT_DIR / name
    fig.savefig(out, facecolor="white")
    plt.close(fig)
    return out


def annotate_box(color: str) -> dict:
    return dict(boxstyle="round,pad=0.35", facecolor="#F8FAFC", edgecolor=color, alpha=0.95)


def shade_category(ax, left, right, color, alpha=0.08):
    # Shade a category without running the shading behind the legend.
    ax.add_patch(Rectangle(
        (left, 0), right - left, 0.88,
        transform=ax.get_xaxis_transform(), color=color, alpha=alpha, lw=0, zorder=0,
    ))


def bar_labels(ax, bars, values, formatter=fmt, fontsize=8, color="#1F2937", rotation=0):
    for bar, v in zip(bars, values):
        if v is None:
            continue
        ax.annotate(
            formatter(v),
            xy=(bar.get_x() + bar.get_width() / 2, 0 if v is None else max(v, 0)),
            xytext=(0, 3),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=fontsize,
            color=color,
            rotation=rotation,
            zorder=6,
        )


def grouped(ax, series, labels, formatter=fmt, fontsize=8, rotation=0,
            headroom=1.28, legend_cols=3, legend_loc="upper left"):
    """series: list of (legend label, values, color, hatch)."""
    x = np.arange(len(labels))
    count = len(series)
    width = 0.80 / count
    ymax = max(v for s in series for v in s[1] if v is not None)
    for i, (label, values, color, hatch) in enumerate(series):
        pos = x + (i - (count - 1) / 2) * width
        bars = ax.bar(
            pos, [0 if v is None else v for v in values], width=width * 0.90, color=color, label=label,
            hatch=hatch, edgecolor="white" if not hatch else color,
            linewidth=0.4, zorder=3,
        )
        if hatch:
            for b in bars:
                b.set_facecolor(matplotlib.colors.to_rgba(color, 0.30))
                b.set_hatch(hatch)
        bar_labels(ax, bars, values, formatter=formatter, fontsize=fontsize, rotation=rotation)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9)
    ax.set_xlim(-0.55, len(labels) - 0.45)
    ax.set_ylim(0, ymax * headroom)
    ax.grid(axis="x", visible=False)
    ax.legend(frameon=False, fontsize=8.5, loc=legend_loc, ncol=legend_cols)
    return x


def fig11_small_world_and_ipd() -> Path:
    sw = load_summary("pyphi2_small_world_rewiring_curve")
    ipd = load_summary("pyphi2_iterated_prisoners_dilemma_strategies")
    fig, axes = plt.subplots(2, 2, figsize=(13.6, 9.0), layout="constrained")

    def curve(n, dynamics):
        return sorted(
            [r for r in sw["curve_summary"] if r["n"] == n and r["dynamics"] == dynamics],
            key=lambda r: r["p_rewire"],
        )

    colors = {16: PALETTE["navy"], 20: PALETTE["teal"]}
    ax = axes[0, 0]
    for n in (16, 20):
        rows = curve(n, "deliberative_parity")
        p = [r["p_rewire"] for r in rows]
        ax.plot(p, [r["mean_phi_d0"] for r in rows], color=colors[n], lw=1.5,
                ls="--", marker="o", ms=4.5, mfc="white", label=f"n = {n}, d = 0")
        d1 = [r["mean_phi_d1"] for r in rows]
        ax.plot(p, d1, color=colors[n], lw=2.2, marker="s", ms=5, label=f"n = {n}, d = 1")
        peak_idx = int(np.argmax(d1))
        ax.scatter([p[peak_idx]], [d1[peak_idx]], s=150, marker="*",
                   color=PALETTE["amber"], edgecolor="#7C2D12", lw=0.5, zorder=6)
        offset = (-0.02, 0.075) if n == 16 else (0.12, 0.075)
        ax.annotate(
            f"n = {n} peak: {d1[peak_idx]:.3f}\np* = {p[peak_idx]:.2f}",
            xy=(p[peak_idx], d1[peak_idx]),
            xytext=(p[peak_idx] + offset[0], d1[peak_idx] + offset[1]),
            ha="left" if n == 20 else "center", va="bottom",
            fontsize=8.5, color=colors[n], fontweight="bold",
            arrowprops=dict(arrowstyle="-", color=colors[n], lw=0.9),
            bbox=annotate_box(colors[n]), zorder=7,
        )
    ax.set_title("A. Deliberative Parity: Interior Small-World Peak under Dissent")
    ax.set_ylabel("Mean Whole-System φ_s")
    ax.set_ylim(-0.012, 0.55)
    ax.legend(frameon=False, fontsize=8.5, ncol=4, loc="upper center",
              bbox_to_anchor=(0.5, 1.0), columnspacing=1.2, handlelength=2.0)

    ax = axes[1, 0]
    ising_colors = {16: PALETTE["amber"], 20: PALETTE["crimson"]}
    for n in (16, 20):
        rows = curve(n, "conformist_ising")
        p = [r["p_rewire"] for r in rows]
        y0 = [r["mean_phi_d0"] for r in rows]
        ax.fill_between(p, [r["min_phi_d0"] for r in rows], [r["max_phi_d0"] for r in rows],
                        color=ising_colors[n], alpha=0.14, lw=0)
        ax.plot(p, y0, color=ising_colors[n], lw=2.0, marker="o", ms=5,
                label=f"n = {n}, d = 0 (shaded: min–max)")
        ax.annotate(
            f"{y0[0]:.4f} → {y0[-1]:.4f}\n({y0[0] / y0[-1]:.1f}x decrease)",
            xy=(p[0], y0[0]),
            xytext=(0.16 if n == 16 else 0.34, y0[0] * (0.96 if n == 16 else 1.0) + (0 if n == 16 else 0.0012)),
            fontsize=8.5, color=ising_colors[n], va="center",
            arrowprops=dict(arrowstyle="->", color=ising_colors[n], lw=1.0),
            bbox=annotate_box(ising_colors[n]), zorder=7,
        )
    p = sw["p_rewire_values"]
    # Overlay both sizes only after confirming they agree.
    d1_16 = [r["mean_phi_d1"] for r in curve(16, "conformist_ising")]
    d1_20 = [r["mean_phi_d1"] for r in curve(20, "conformist_ising")]
    assert d1_16 == d1_20
    ax.plot(p, d1_16, color=PALETTE["slate"], ls="--", marker="x", ms=6, lw=1.5,
            label="n = 16 and 20, d = 1", clip_on=False, zorder=5)
    ax.set_ylim(-0.0004, max(r["mean_phi_d0"] for n in (16, 20) for r in curve(n, "conformist_ising")) * 1.30)
    ax.set_title("A. Conformist Ising: Integration Decays with Rewiring")
    ax.set_ylabel("Mean Whole-System φ_s")
    ax.legend(frameon=False, fontsize=8.5, loc="upper right")
    for ax in axes[:, 0]:
        ax.set_xlim(-0.025, 1.025)
        ax.set_xticks([0, 0.1, 0.25, 0.5, 0.75, 1.0])
        ax.set_xticklabels(["0", "0.10", "0.25", "0.50", "0.75", "1.00"])
        ax.set_xlabel("Rewiring Probability p")

    h = ipd["headlines"]
    strategies = [
        "win_stay_lose_shift_pavlov",
        "tit_for_tat_reciprocal",
        "grim_trigger_fragile",
        "always_defect_coercive",
    ]
    labels = ["Pavlov / WSLS", "Tit-for-Tat", "Grim Trigger", "Always Defect"]
    sizes = [4, 16, 20]
    size_colors = [PALETTE["amber"], PALETTE["teal"], PALETTE["navy"]]
    for row, (key, state) in enumerate([
        ("all_c", "d = 0, Mutual Cooperation"),
        ("d1", "d = 1, Defection Shock"),
    ]):
        ax = axes[row, 1]
        series = [
            (f"n = {n}", [h[f"n{n}_phi_{key}_2026"][s] for s in strategies], c, "")
            for n, c in zip(sizes, size_colors)
        ]
        shade_category(ax, -0.5, 0.5, PALETTE["navy"], alpha=0.06)
        grouped(ax, series, labels, fontsize=8, rotation=90, headroom=1.36,
                legend_cols=3, legend_loc="upper right")
        ax.set_title(f"B. Iterated Prisoner's Dilemma: {state}")
        ax.set_ylabel("Whole-System φ_s")
        ax.set_xlabel("Strategy")
        if row == 0:
            n20 = h["n20_phi_all_c_2026"]
            n16 = h["n16_phi_all_c_2026"]
            text = (
                "Pavlov ranks first at every size\n"
                f"Pavlov / Tit-for-Tat: {n16['win_stay_lose_shift_pavlov'] / n16['tit_for_tat_reciprocal']:.1f}x (n = 16), "
                f"{n20['win_stay_lose_shift_pavlov'] / n20['tit_for_tat_reciprocal']:.1f}x (n = 20)"
            )
        else:
            text = "Only Pavlov / WSLS retains\npositive φ_s under d = 1"
        ax.text(0.98, 0.80, text, transform=ax.transAxes, ha="right", va="top",
                fontsize=8.7, color=PALETTE["navy"], bbox=annotate_box(PALETTE["navy"]), zorder=8)

    seeds = sw["seeds_per_nonzero_p"]
    return finish(
        fig, "Small-World Rewiring & Iterated Prisoner's Dilemma Strategies (IIT 4.0, 2026)",
        "fig11_small_world_and_ipd.png",
        f"A: means over {seeds} seeded rewirings for p > 0; the unrewired ring is a single realization.  "
        f"B: IPD noise ε = {ipd['eps']:g}.",
    )


def fig12_echo_chambers_and_platform() -> Path:
    echo = load_summary("pyphi2_epistemic_echo_chamber_polarization")
    plat = load_summary("pyphi2_algorithmic_platform_intermediation")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16.0, 6.1), layout="constrained",
                                  width_ratios=[1, 1.18])

    arches = ["isolated_chambers", "one_way_propaganda_bridge", "single_reciprocal_bridge",
              "double_reciprocal_bridge", "mobius_cross_woven"]
    names = ["Isolated\nChambers", "One-Way\nPropaganda", "Single\nReciprocal", "Double\nReciprocal", "Möbius\nCross-Woven"]
    links = {}
    for a in arches:
        vals = [r["cross_bloc_links"] for r in echo["architecture_parents"] if r["architecture"] == a]
        links[a] = f"{vals[0]}" if len(set(vals)) == 1 else f"{min(vals)}–{max(vals)}"
    labels = [f"{name}\n({links[a]} links)" for a, name in zip(arches, names)]
    eh = echo["headlines"]["phi_s"]
    esizes = [6, 16, 20]
    series = []
    for n, c in zip(esizes, [PALETTE["amber"], PALETTE["teal"], PALETTE["navy"]]):
        base = eh[f"n{n}_deliberative_parity_consensus"]
        for state in echo["states"]:
            assert all(eh[f"n{n}_deliberative_parity_{state}"][a] == base[a] for a in arches)
        series.append((f"n = {n}", [base[a] for a in arches], c, ""))
    grouped(ax1, series, labels, fontsize=8.2, headroom=1.48, legend_cols=3, legend_loc="upper left")
    ax1.set_title("A. Echo Chambers: Reciprocal Bridges Unify Polarized Blocs")
    ax1.set_ylabel("Whole-System φ_s (Deliberative Parity)")
    ax1.set_xlabel("Cross-Bloc Bridge Architecture (directed cross-bloc links)")

    ratios = [
        eh[f"n{n}_deliberative_parity_consensus"]["double_reciprocal_bridge"]
        / eh[f"n{n}_deliberative_parity_consensus"]["single_reciprocal_bridge"]
        for n in (16, 20)
    ]
    assert abs(ratios[0] - ratios[1]) < 1e-6
    ax1.text(
        0.02, 0.78,
        f"Isolated and one-way: φ_s = {fmt(max(eh[f'n{n}_deliberative_parity_consensus'][a] for n in esizes for a in arches[:2]))}\n"
        f"Two reciprocal bridges: {ratios[0]:.2f}x one (n = 16, 20)\n"
        "Identical values for consensus,\npolarization, and d = 1 dissent",
        transform=ax1.transAxes, ha="left", va="top", fontsize=8.7,
        color=PALETTE["navy"], bbox=annotate_box(PALETTE["navy"]), linespacing=1.4,
    )

    parches = ["extractive_hub_platform", "algorithmic_gatekeeper_two_way",
               "walled_garden_siloed_pods", "federated_protocol_co_governance"]
    ph = plat["headlines"]
    psizes = plat["n_values"]
    pseries = []
    for n, c in zip(psizes, [PALETTE["amber"], PALETTE["indigo"], PALETTE["teal"], PALETTE["navy"]]):
        vals = [ph["phi_s"][f"n{n}_deliberative_parity_consensus"][a] for a in parches]
        vals.append(ph["peer_commons_subset_phi_s"][f"n{n}_deliberative_parity"]["consensus"])
        pseries.append((f"n = {n}", vals, c, ""))
    plabels = ["Extractive\nHub", "Two-Way\nGatekeeper", "Siloed\nWalled Garden", "Federated\nCo-Governance", "Peer Commons\n(Peers Only)"]
    shade_category(ax2, 3.5, 4.5, PALETTE["emerald"], alpha=0.07)
    grouped(ax2, pseries, plabels, fontsize=7.4, rotation=90, headroom=1.43,
            legend_cols=4, legend_loc="upper left")
    ax2.axvline(3.5, ymin=0, ymax=0.88, color=PALETTE["slate"], lw=0.9, ls=":")
    ax2.set_title("B. Platform Intermediation: Centralized Hubs vs Federated Governance")
    ax2.set_ylabel("φ_s (Deliberative Parity, Consensus)")
    ax2.set_xlabel("Platform-Governance Regime")
    pr = [
        ph["phi_s"][f"n{n}_deliberative_parity_consensus"]["federated_protocol_co_governance"]
        / ph["phi_s"][f"n{n}_deliberative_parity_consensus"]["walled_garden_siloed_pods"]
        for n in (17, 21)
    ]
    assert abs(pr[0] - pr[1]) < 1e-6
    ax2.text(
        0.02, 0.84,
        "Extractive hub and two-way gatekeeper:\n"
        f"φ_s = {fmt(max(ph['phi_s'][f'n{n}_deliberative_parity_consensus'][a] for n in psizes for a in parches[:2]))} at every size\n"
        f"Federated / walled garden: {pr[0]:.2f}x\n(n = 17 and 21)",
        transform=ax2.transAxes, ha="left", va="top", fontsize=8.7,
        color=PALETTE["navy"], bbox=annotate_box(PALETTE["navy"]), linespacing=1.4,
    )
    return finish(
        fig, "Cross-Bloc Deliberation & Algorithmic Platform Intermediation (IIT 4.0, 2026)",
        "fig12_echo_chambers_and_platform.png",
        "B: the peer-commons result measures only the peer subset [1, …, n − 1], excluding the isolated platform; "
        "all other B bars measure the whole system.",
    )


def fig13_stochastic_noise_phase_diagram() -> Path:
    d = load_summary("pyphi2_stochastic_noise_phase_diagram")
    eps = d["epsilon_grid"]
    fig, axes = plt.subplots(2, 2, figsize=(13.2, 9.0), layout="constrained")

    def curve(n, topology, mechanism):
        return one(d["curves"], n=n, topology=topology, mechanism=mechanism, d=0)

    def arr(values):
        return [np.nan if v is None else v for v in values]

    styles = [
        ("mobius_heterarchy", "deliberative_parity", "Möbius Parity", PALETTE["navy"], "-", "o"),
        ("flat_ring", "deliberative_parity", "Flat-Ring Parity", PALETTE["teal"], "--", "s"),
        ("mobius_heterarchy", "glauber_ising", "Glauber Ising (Möbius)", PALETTE["amber"], "-", "^"),
        ("flat_ring", "glauber_ising", "Glauber Ising (Flat Ring)", PALETTE["crimson"], ":", "v"),
    ]
    ymax = max(max(v for v in c["phi_s"] if v is not None)
               for c in d["curves"] if c["d"] == 0)
    for col, n in enumerate((5, 16)):
        ax = axes[0, col]
        for topology, mechanism, label, color, ls, marker in styles:
            c = curve(n, topology, mechanism)
            ax.plot(eps, arr(c["phi_s"]), color=color, ls=ls, marker=marker,
                    ms=4.5, lw=2.2 if (topology, mechanism) == styles[0][:2] else 1.6,
                    label=label)
        c = curve(n, "mobius_heterarchy", "deliberative_parity")
        pk = int(np.argmax(c["phi_s"]))
        xpk, ypk = eps[pk], c["phi_s"][pk]
        ax.scatter([xpk], [ypk], marker="*", s=170, color=PALETTE["amber"],
                   edgecolor="#7C2D12", lw=0.5, zorder=6)
        ax.annotate(
            f"Peak φ_s = {ypk:.3f}\nat ε = {xpk:.2f}",
            xy=(xpk, ypk), xytext=(xpk + 0.055, ypk + 0.025),
            fontsize=9, color=PALETTE["navy"], fontweight="bold", va="center",
            arrowprops=dict(arrowstyle="->", color=PALETTE["navy"], lw=1.0),
            bbox=annotate_box(PALETTE["navy"]), zorder=7,
        )
        solver = d["mip_search"][str(n)]
        ax.set_title(f"A. Stochastic Resonance under Noise: n = {n} ({solver})")
        ax.set_ylabel("Whole-System φ_s")
        ax.set_ylim(-0.025, ymax * 1.22)
        ax.legend(frameon=False, fontsize=8.5, loc="upper right")

        if n == 16:
            inset = ax.inset_axes([0.50, 0.32, 0.45, 0.32])
            for topology, mechanism, label, color, ls, marker in styles[2:]:
                inset.plot(eps, arr(curve(n, topology, mechanism)["phi_s"]),
                           color=color, ls=ls, marker=marker, ms=2.8, lw=1.3)
            inset.set_title("Glauber Ising, magnified", fontsize=8, fontweight="normal", pad=3)
            inset.set_xlim(-0.01, 0.51)
            inset.set_ylim(bottom=0)
            inset.set_xticks([0, 0.2, 0.4])
            inset.tick_params(labelsize=7.5, length=2)
            inset.set_facecolor("white")
            for spine in ("top", "right"):
                inset.spines[spine].set_visible(False)

    ax = axes[1, 0]
    for n, color in ((5, PALETTE["navy"]), (16, PALETTE["teal"])):
        for topology, label, ls, marker in (
            ("mobius_heterarchy", "Möbius", "-", "o"),
            ("flat_ring", "Flat Ring", "--", "s"),
        ):
            c = curve(n, topology, "deliberative_parity")
            scores = c["partition_score"]
            normalized = [v / scores[0] for v in scores]
            ax.plot(eps, normalized, color=color, ls=ls, marker=marker, ms=4.5, lw=1.8,
                    label=f"n = {n}, {label} (initial: {scores[0]:.4f})")
    ax.set_title("B. Normalized Partition Score Decays Monotonically")
    ax.set_ylabel("Partition Score / Partition Score at ε = 0")
    ax.set_ylim(-0.025, 1.32)
    ax.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax.legend(frameon=False, fontsize=8.3, loc="upper right")

    ax = axes[1, 1]
    def big(topology):
        return sorted(
            [r for r in d["big_phi_rows"]
             if r["n"] == 5 and r["topology"] == topology
             and r["mechanism"] == "deliberative_parity" and r["d"] == 0],
            key=lambda r: r["epsilon"],
        )
    bm, bf = big("mobius_heterarchy"), big("flat_ring")
    assert np.allclose([r["big_phi"] for r in bm], [r["big_phi"] for r in bf])
    bx = [r["epsilon"] for r in bm]
    by = [r["big_phi"] for r in bm]
    ax.plot(bx, by, color=PALETTE["purple"], marker="o", ms=6, lw=2.2,
            label="Deliberative Parity (Möbius and Flat Ring coincide)")
    ax.fill_between(bx, 0, by, color=PALETTE["purple"], alpha=0.08, lw=0)
    for i, (x, y) in enumerate(zip(bx, by)):
        if i == 0:
            off, ha, va = (3, 12), "left", "bottom"
        elif i == 1:
            ax.annotate(f"{y:.2f}", (x, y), xytext=(0.085, 585), textcoords="data",
                        ha="left", va="center", fontsize=8.5, color=PALETTE["purple"],
                        arrowprops=dict(arrowstyle="-", color=PALETTE["purple"], lw=0.8))
            continue
        elif i == len(bx) - 1:
            off, ha, va = (-4, 9), "right", "bottom"
        else:
            off, ha, va = (8, 8), "left", "bottom"
        ax.annotate(f"{y:.2f}", (x, y), xytext=off, textcoords="offset points",
                    ha=ha, va=va, fontsize=8.5, color=PALETTE["purple"])
    ax.set_title("B. Cause–Effect Structure: Big Φ at n = 5")
    ax.set_ylabel("Big Φ (n = 5)")
    ax.set_ylim(-35, max(by) * 1.27)
    ax.legend(frameon=False, fontsize=8.5, loc="upper right")

    for ax in axes.flat:
        ax.set_xlim(-0.012, 0.512)
        ax.set_xticks([0, 0.1, 0.2, 0.3, 0.4, 0.5])
        ax.set_xlabel("Noise Probability ε")

    return finish(
        fig, "Noise & Integration Phase Diagram (IIT 4.0, 2026; Consensus d = 0)",
        "fig13_stochastic_noise_phase_diagram.png",
        "B (left): each parity curve is divided by its own deterministic partition score so both system sizes can be compared on one axis.",
    )


def fig14_triadic_primitives_and_ternary() -> Path:
    tri = load_summary("pyphi2_triadic_vs_dyadic_primitive_integration")
    ter = load_summary("pyphi2_multistate_ternary_cooptation")
    fig, axes = plt.subplots(2, 2, figsize=(14.4, 9.3), layout="constrained")

    arches = tri["architectures"]
    names = {
        "dyadic_ring": "Dyadic\nRing",
        "dyadic_mobius_alternating": "Dyadic\nMöbius",
        "triadic_ring": "Triadic\nRing",
        "triadic_mobius": "Triadic\nMöbius",
        "tetradic_mobius": "Tetradic\nMöbius",
    }
    labels = []
    for a in arches:
        r = one(tri["rows"], n=16, architecture=a, mechanism="deliberative_parity", state="d0")
        labels.append(f"{names[a]}\nk = {r['fan_in_k']}")

    configs = [
        (16, "d0", PALETTE["teal"], ""),
        (16, "d1", PALETTE["teal"], "///"),
        (20, "d0", PALETTE["navy"], ""),
        (20, "d1", PALETTE["navy"], "///"),
    ]
    for row, (metric, title, ylabel) in enumerate([
        ("phi_s", "A. System Integration by Relational Primitive", "Whole-System φ_s"),
        ("phi_s_per_edge", "A. Integration per Directed Link", "φ_s / |E|"),
    ]):
        ax = axes[row, 0]
        series = []
        for n, state, color, hatch in configs:
            vals = []
            for a in arches:
                excluded = n == 20 and a in tri["headlines"]["n20_scope"]["excluded_architectures"]
                if excluded:
                    vals.append(None)
                else:
                    vals.append(one(tri["rows"], n=n, architecture=a, mechanism="deliberative_parity", state=state)[metric])
            series.append((f"n = {n}, d = {state[-1]}", vals, color, hatch))
        ti = arches.index("triadic_mobius")
        shade_category(ax, ti - 0.5, ti + 0.5, PALETTE["emerald"], alpha=0.09)
        formatter = fmt if metric == "phi_s" else (lambda v: "0" if v == 0 else f"{v:.4f}")
        grouped(ax, series, labels, formatter=formatter, fontsize=7.8, rotation=90,
                headroom=1.48, legend_cols=4, legend_loc="upper left")
        for a in tri["headlines"]["n20_scope"]["excluded_architectures"]:
            ax.text(arches.index(a) + 0.20, ax.get_ylim()[1] * 0.045,
                    "n.e.\n(n = 20)", ha="center", va="bottom",
                    fontsize=7.8, color=PALETTE["slate"])
        ax.set_title(title)
        ax.set_ylabel(ylabel)
        ax.set_xlabel("Deliberative Parity Architecture (k = parents per unit); n.e. = not evaluated")
        for t in [ax.get_xticklabels()[ti]]:
            t.set_fontweight("bold")
            t.set_color(PALETTE["emerald"])

    modes = ["threat", "blackmail", "inspiration", "reason"]
    mlabels = ["Threat", "Blackmail", "Inspiration", "Reason"]
    scan = ter["headlines"]["all_states_scan"]
    ns = ter["n_values"]
    for row in range(2):
        ax = axes[row, 1]
        series = []
        count_labels = []
        for n, color in zip(ns, [PALETTE["amber"], PALETTE["teal"], PALETTE["navy"]]):
            if row == 0:
                vals = [scan[str(n)][m]["max_phi_s"] for m in modes]
            else:
                vals = [scan[str(n)][m]["n_positive_phi_s"] / scan[str(n)][m]["n_states"] * 100 for m in modes]
                count_labels.append([
                    f"{scan[str(n)][m]['n_positive_phi_s']}/{scan[str(n)][m]['n_states']}" for m in modes
                ])
            series.append((f"n = {n}", vals, color, ""))
        for i in range(2):
            shade_category(ax, i - 0.5, i + 0.5, PALETTE["crimson"], alpha=0.05)
        if row == 0:
            grouped(ax, series, mlabels, fontsize=8.5, headroom=1.36, legend_cols=3, legend_loc="upper left")
            ax.set_title(f"B. Ternary Cooptation (q = {ter['alphabet']}): Maximum Integration")
            ax.set_ylabel("Maximum φ_s over All States")
            ax.axhline(0, color="#333333", lw=0.8, zorder=4)
        else:
            # Remove the multiline automatic labels by drawing count labels directly.
            grouped(ax, series, mlabels, formatter=lambda v: "", fontsize=8,
                    headroom=1.36, legend_cols=3, legend_loc="upper left")
            for container, counts in zip(ax.containers, count_labels):
                for bar, count in zip(container, counts):
                    ax.annotate(count, xy=(bar.get_x() + bar.get_width() / 2, bar.get_height()),
                                xytext=(0, 3), textcoords="offset points", ha="center", va="bottom",
                                fontsize=8, rotation=90, zorder=6)
            ax.set_ylim(0, max(max(s[1]) for s in series) * 1.65)
            ax.set_title("B. Ternary Cooptation: Share of States with Positive φ_s")
            ax.set_ylabel("States with φ_s > 0 (%)")
        ax.set_xlabel("Cooptation Mode (Oppose / Abstain / Support)")

    total = sum(scan[str(n)]["threat"]["n_states"] for n in ns)
    positive = {
        m: sum(scan[str(n)][m]["n_positive_phi_s"] for n in ns)
        for m in ("threat", "blackmail")
    }
    return finish(
        fig, "Triadic Relational Primitives & Ternary Cooptation (IIT 4.0, 2026)",
        "fig14_triadic_primitives_and_ternary.png",
        "A: shaded column marks triadic Möbius, the highest value in every comparison.   "
        f"B: positive states out of {total}: Threat {positive['threat']}/{total}, Blackmail {positive['blackmail']}/{total}.",
    )


def fig15_byzantine_fault_tolerance() -> Path:
    d = load_summary("pyphi2_adversarial_byzantine_fault_tolerance")
    fig, axes = plt.subplots(2, 2, figsize=(13.8, 9.2), layout="constrained")

    def rows(n, topology, model, state=0):
        return sorted(
            [r for r in d["rows"] if r["n"] == n and r["topology"] == topology
             and r["fault_model"] == model and r["placement"] == "spaced" and r["d"] == state],
            key=lambda r: r["f"],
        )

    def at(n, topology, model, f, state=0):
        return one(rows(n, topology, model, state), f=f)

    ymax = max(r["phi_s"] for r in d["rows"] if r["n"] in (16, 20) and r["phi_s"] is not None)
    for row, n in enumerate((16, 20)):
        ax = axes[row, 0]
        for topology, state, label, color, ls, marker in [
            ("mobius_heterarchy", 0, "Möbius, d = 0", PALETTE["navy"], "-", "o"),
            ("mobius_heterarchy", 1, "Möbius, d = 1", PALETTE["teal"], "--", "s"),
            ("flat_ring", 0, "Flat Ring, d = 0", PALETTE["amber"], "-", "^"),
            ("flat_ring", 1, "Flat Ring, d = 1", PALETTE["crimson"], ":", "x"),
        ]:
            rr = rows(n, topology, "B2", state)
            ax.plot([r["f_over_n"] for r in rr], [r["phi_s"] for r in rr],
                    color=color, ls=ls, marker=marker, ms=4.8, lw=1.8, label=label)
        ax.axvline(1 / 3, color=PALETTE["slate"], ls="--", lw=1.3,
                   label="Classical BFT bound, f/n = 1/3", zorder=2)
        ax.set_title(f"A. Model B2: AND Adversary, n = {n}")
        ax.set_xlabel("Fault Fraction f/n (spaced faults)")
        ax.set_ylabel("Whole-System φ_s")
        ax.set_xlim(-0.025, 1.025)
        ax.set_xticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
        ax.set_ylim(-0.035, ymax * 1.18)
        ax.legend(frameon=False, fontsize=8.5, loc="upper right")

        if n == 20:
            before = at(n, "mobius_heterarchy", "B2", 6)
            after = at(n, "mobius_heterarchy", "B2", 7)
            for r in (before, after):
                ax.scatter([r["f_over_n"]], [r["phi_s"]], s=65, facecolor="none",
                           edgecolor=PALETTE["crimson"], lw=1.5, zorder=6)
            ax.annotate(
                f"{before['phi_s'] / after['phi_s']:.1f}x drop across the 1/3 bound\n"
                f"f = {before['f']} ({before['f_over_n']:.0%}): φ_s = {before['phi_s']:.4f}\n"
                f"f = {after['f']} ({after['f_over_n']:.0%}): φ_s = {after['phi_s']:.4f}",
                xy=((before["f_over_n"] + after["f_over_n"]) / 2,
                    (before["phi_s"] + after["phi_s"]) / 2),
                xytext=(0.46, 0.76),
                fontsize=8.7, color=PALETTE["navy"], va="center",
                arrowprops=dict(arrowstyle="->", color=PALETTE["crimson"], lw=1.1),
                bbox=annotate_box(PALETTE["crimson"]), zorder=8,
            )

    ax = axes[0, 1]
    ns = [16, 20]
    base = [at(n, "mobius_heterarchy", "C", 0)["phi_s"] for n in ns]
    noisy = [at(n, "mobius_heterarchy", "C", 1)["phi_s"] for n in ns]
    adversary = [at(n, "mobius_heterarchy", "B2", 1)["phi_s"] for n in ns]
    x = np.arange(len(ns))
    w = 0.24

    def noisy_fmt(v):
        return f"{v:.4f}" if 0 < v < 0.1 else f"{v:.3f}"

    for i, (vals, label, color) in enumerate([
        (base, "f = 0, baseline", PALETTE["navy"]),
        (adversary, "f = 1, Model B2 AND adversary", PALETTE["teal"]),
        (noisy, f"f = 1, Model C noise (ε = {d['epsilon_fault']:.2f})", PALETTE["crimson"]),
    ]):
        bars = ax.bar(x + (i - 1) * w, vals, width=w * 0.9, color=color, label=label, zorder=3)
        bar_labels(ax, bars, vals, formatter=noisy_fmt, fontsize=8.5)
    for i in range(len(ns)):
        ax.text(
            x[i] + w, noisy[i] + 0.13,
            f"{base[i] / noisy[i]:.0f}x\ncollapse",
            ha="center", va="bottom", fontsize=9, fontweight="bold", color=PALETTE["crimson"],
            bbox=annotate_box(PALETTE["crimson"]), zorder=6,
        )
    ax.set_xticks(x)
    ax.set_xticklabels([f"Möbius, n = {n}" for n in ns])
    ax.set_xlim(-0.55, len(ns) - 0.45)
    ax.set_ylim(0, max(base) * 1.30)
    ax.grid(axis="x", visible=False)
    ax.set_ylabel("Whole-System φ_s (d = 0)")
    ax.set_title("B. Model C: One Noisy Unit Collapses Integration")
    ax.legend(frameon=False, fontsize=8.5, loc="upper left", ncol=1)

    ax = axes[1, 1]
    m = rows(6, "mobius_heterarchy", "A", 0)
    frow = rows(6, "flat_ring", "A", 0)
    fs = [r["f"] for r in m]
    ms = [len(r["maximal_complex_healthy_units"]) for r in m]
    rss = [len(r["maximal_complex_healthy_units"]) for r in frow]
    x = np.arange(len(fs))
    w = 0.36
    b1 = ax.bar(x - w / 2, ms, width=w * 0.92, color=PALETTE["navy"], label="Möbius", zorder=3)
    b2 = ax.bar(x + w / 2, rss, width=w * 0.92, color=PALETTE["amber"], label="Flat Ring", zorder=3)
    bar_labels(ax, b1, ms, formatter=lambda v: f"{v:d}", fontsize=8.5)
    bar_labels(ax, b2, rss, formatter=lambda v: f"{v:d}", fontsize=8.5)
    ax.set_xticks(x)
    ax.set_xticklabels([str(f) for f in fs])
    ax.set_xlabel("Number of Frozen / Censored Units f")
    ax.set_ylabel("Healthy Units in Maximal Complex")
    ax.set_title("B. Model A: Surviving Complex under Censoring, n = 6")
    ax.set_yticks(range(0, 7))
    ax.set_ylim(0, 7.6)
    ax.legend(frameon=False, fontsize=8.5, loc="upper right", ncol=2)
    ax.grid(axis="x", visible=False)
    mi, fi = fs.index(1), fs.index(1)
    units = ", ".join(str(u) for u in m[mi]["maximal_complex_healthy_units"])
    ax.text(
        0.98, 0.80,
        f"f = {fs[mi]}: Möbius retains [{units}]\n"
        f"(complex φ_s = {m[mi]['maximal_complex_phi']:.3f});\n"
        f"flat ring retains {rss[fi]} units",
        transform=ax.transAxes, ha="right", va="top", fontsize=8.7,
        color=PALETTE["navy"], linespacing=1.4, bbox=annotate_box(PALETTE["navy"]), zorder=7,
    )

    return finish(
        fig, "Adversarial Fault Tolerance & Noise Sabotage (IIT 4.0, 2026)",
        "fig15_byzantine_fault_tolerance.png",
        f"Baseline noise ε = {d['epsilon']:g}.  All fault placements shown are spaced.  "
        "Model A shows consensus d = 0.  Classical Byzantine tolerance requires f/n < 1/3.",
    )


def main() -> int:
    outs = [
        fig11_small_world_and_ipd(),
        fig12_echo_chambers_and_platform(),
        fig13_stochastic_noise_phase_diagram(),
        fig14_triadic_primitives_and_ternary(),
        fig15_byzantine_fault_tolerance(),
    ]
    for p in outs:
        print(f"Wrote {p} ({p.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
