#!/usr/bin/env python3
"""Generate Extended Publication Figure Pack Part 4 (fig16..fig20) at 300 DPI.

Reads ONLY verified results/summary.json files from org_frontier/studies/
(zero hardcoded invented numbers). Matches generate_figures_part3.py styling.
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



C = PALETTE


def pct(v: float) -> str:
    return f"{v * 100:.1f}".rstrip("0").rstrip(".") + "%"


def shade(ax, left, right, color=None, alpha=0.07):
    ax.axvspan(left, right, color=color or C["navy"], alpha=alpha, lw=0, zorder=0)


def box(ax, x, y, text, color=None, ha="left", va="top", fontsize=8.7):
    color = color or C["navy"]
    return ax.text(
        x, y, text, transform=ax.transAxes, ha=ha, va=va, fontsize=fontsize,
        color=color, multialignment="left", linespacing=1.4, bbox=annotate_box(color), zorder=9,
    )


def draw_bars(ax, labels, series, formatter=fmt, fontsize=8, rotation=90,
              headroom=1.45, ymax=None):
    """Draw grouped bars. Computed zeros and unresolved values remain distinct."""
    x = np.arange(len(labels))
    count = len(series)
    width = 0.82 / count
    vals = [v for _, values, _ in series for v in values if v is not None]
    top = ymax if ymax is not None else max(vals)
    for i, (label, values, color) in enumerate(series):
        pos = x + (i - (count - 1) / 2) * width
        ax.bar(
            pos, [0 if v is None else v for v in values], width=width * 0.88,
            color=color, label=label, edgecolor="white", linewidth=0.4, zorder=3,
        )
        for p, v in zip(pos, values):
            if v is None:
                text = "unres."
            else:
                text = formatter(v)
            if v == 0:
                ax.plot(
                    [p - width * 0.38, p + width * 0.38], [0, 0],
                    color=color, lw=2.5, solid_capstyle="butt", clip_on=False, zorder=5,
                )
            ax.annotate(
                text, xy=(p, 0 if v is None else v), xytext=(0, 4),
                textcoords="offset points", ha="center", va="bottom",
                fontsize=fontsize, color=C["crimson"] if v is None else "#1F2937",
                rotation=rotation, zorder=6,
            )
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9)
    ax.set_xlim(-0.55, len(labels) - 0.45)
    ax.set_ylim(0, top * headroom)
    ax.grid(axis="x", visible=False)


def legend(ax, ncol=2, loc="upper left", **kwargs):
    return ax.legend(frameon=False, fontsize=8.5, loc=loc, ncol=ncol, **kwargs)


def fig16_multilayer_and_memory() -> Path:
    ml = load_summary("pyphi2_multilayer_network_coupling")
    mem = load_summary("pyphi2_temporal_delay_memory_integration")
    fig = plt.figure(figsize=(14.4, 11.2), layout="constrained")
    upper, lower = fig.subfigures(2, 1, hspace=0.04, height_ratios=[1.2, 1.0])
    top = list(upper.subplots(1, 3))
    bottom = list(lower.subplots(1, 2))

    arches = ml["architectures"]
    labels = [
        "Decoupled layers",
        "One-way technocratic capture",
        "One-way regulatory mandate",
        "Sparse reciprocal oversight",
        "Full Möbius co-embedded",
    ]
    pairings = [
        ("both_deliberative", "Both deliberative", C["navy"]),
        ("heterogeneous_market_oversight", "Conformist market + deliberative oversight", C["crimson"]),
        ("both_conformist", "Both conformist", C["amber"]),
    ]
    for r in ml["rows"]:
        if r["d"] == 0:
            other = one(ml["rows"], n=r["n"], pairing=r["pairing"], architecture=r["architecture"], d=1)
            assert r["phi_s"] == other["phi_s"]

    ymax = max(r["phi_s"] for r in ml["rows"])
    handles = []
    for j, (ax, n) in enumerate(zip(top, ml["n_values"])):
        series = []
        for key, label, color in pairings:
            all_rows = [r for r in ml["rows"] if r["pairing"] == key]
            positive = sum(r["phi_s"] > 0 for r in all_rows)
            vals = [one(ml["rows"], n=n, pairing=key, architecture=a, d=0)["phi_s"] for a in arches]
            series.append((f"{label} ({positive}/{len(all_rows)} positive)", vals, color))
        ax.axhspan(2.5, 4.45, color=C["teal"], alpha=0.06, lw=0, zorder=0)
        y = np.arange(len(arches))
        height = 0.78 / len(series)
        for i, (label, values, color) in enumerate(series):
            pos = y + (i - (len(series) - 1) / 2) * height
            ax.barh(pos, values, height=height * 0.86, color=color, label=label, zorder=3)
            for pp, vv in zip(pos, values):
                if vv == 0:
                    ax.plot([0, 0], [pp - height * 0.35, pp + height * 0.35],
                            color=color, lw=2.5, clip_on=False, zorder=5)
                ax.annotate(
                    fmt(vv), xy=(vv, pp), xytext=(4, 0), textcoords="offset points",
                    ha="left", va="center", fontsize=7.6, color="#1F2937", zorder=6,
                )
        ax.set_yticks(y)
        ax.set_yticklabels(labels if j == 0 else [""] * len(labels), fontsize=8.7)
        ax.set_ylim(len(arches) - 0.5, -1.65)
        if j > 0:
            ax.tick_params(axis="y", length=0)
        ax.set_xlim(0, ymax * 1.18)
        ax.grid(axis="y", visible=False)
        ax.set_axisbelow(True)
        ax.set_title(f"A. Inter-Layer Coupling, n = {n}")
        ax.set_xlabel("Whole-System φ_s")
        h, l = ax.get_legend_handles_labels()
        handles = (h, l)
        if j == 0:
            het = [r for r in ml["rows"] if r["pairing"] == "heterogeneous_market_oversight"]
            conf = [r for r in ml["rows"] if r["pairing"] == "both_conformist"]
            box(
                ax, 0.035, 0.96,
                "Integrated across all sizes:\n"
                f"Heterogeneous: {sum(r['phi_s'] > 0 for r in het)}/{len(het)}\n"
                f"Both conformist: {sum(r['phi_s'] > 0 for r in conf)}/{len(conf)}",
                color=C["crimson"], fontsize=8.5,
            )
        else:
            sparse = series[0][1][arches.index("sparse_reciprocal_oversight")]
            full = series[0][1][arches.index("full_mobius_co_embedded")]
            box(
                ax, 0.035, 0.96,
                "Both layers deliberative:\n"
                f"Full Möbius / sparse reciprocal = {full / sparse:.2f}x",
                color=C["navy"], fontsize=8.5,
            )
    upper.legend(*handles, frameon=False, fontsize=9, ncol=3, loc="outside upper center")

    regimes = [
        ("write_only_audit_log", "Write-only audit log", C["crimson"], "-", "x", 2.0),
        ("closed_loop_delayed_feedback", "Closed-loop delayed feedback", C["teal"], "--", "s", 2.2),
        ("cross_peer_institutional_memory", "Cross-peer institutional memory", C["navy"], "-", "o", 2.2),
    ]
    mem_rows = [r for r in mem["rows"] if r["mechanism"] == "deliberative_parity"]
    write_only = [r for r in mem["rows"] if r["regime"] == "write_only_audit_log"]
    m_values = sorted({r["m"] for r in mem["rows"]})
    mem_max = max(r["phi_s"] for r in mem_rows)

    for j, (ax, m) in enumerate(zip(bottom, m_values)):
        base = one(mem_rows, m=m, r=0, regime="memoryless_baseline", state_label="d0")["phi_s"]
        ax.axhline(base, color=C["slate"], ls=":", lw=1.5,
                   label="Memoryless baseline", zorder=2)
        ax.scatter([0], [base], marker="D", s=45, color=C["slate"], zorder=6)
        ticks = set([0])
        for key, label, color, ls, marker, lw in regimes:
            rows = sorted(
                [r for r in mem_rows if r["m"] == m and r["regime"] == key and r["state_label"] == "d0"],
                key=lambda r: r["r"],
            )
            rr = [r["r"] for r in rows]
            yy = [r["phi_s"] for r in rows]
            ticks.update(rr)
            if key == "cross_peer_institutional_memory":
                markers = dict(marker=marker, ms=9 if m == m_values[0] else 6.5,
                               mfc="white" if m == m_values[0] else color, mew=1.8)
            else:
                markers = dict(marker=marker, ms=5.5, mfc="white" if marker == "s" else color, mew=1.6)
            ax.plot(rr, yy, color=color, ls=ls, lw=lw, label=label, zorder=4 if j == 0 and key != "closed_loop_delayed_feedback" else 3,
                    **markers)
            for r0, y0 in zip(rr, yy):
                if key == "write_only_audit_log":
                    continue
                if m == m_values[0] and key == "cross_peer_institutional_memory":
                    ax.annotate(f"{y0:.3f}", (r0, y0), xytext=(0, 10), textcoords="offset points",
                                ha="center", va="bottom", fontsize=8.5)
                elif m != m_values[0]:
                    # Place the higher series above and the lower series below its point,
                    # except where a nearby exception marker needs the lower space.
                    exceptions = {
                        (e["r"]) for e in mem["headlines"]["parity_state_dependent_cases"] if e["m"] == m
                    }
                    if key == "cross_peer_institutional_memory":
                        off, va = (0, 9), "bottom"
                    else:
                        off, va = (0, -11), "top"
                    ax.annotate(f"{y0:.3f}", (r0, y0), xytext=off, textcoords="offset points",
                                ha="center", va=va, fontsize=8.2, color=color, zorder=7)

        exceptions = [e for e in mem["headlines"]["parity_state_dependent_cases"] if e["m"] == m]
        for e in exceptions:
            ax.scatter([e["r"]], [e["d1_phi_s"]], marker="D", s=70, facecolor=C["amber"],
                       edgecolor="white", lw=0.8, zorder=8,
                       label=f"d = 1 exception: cross-peer, r = {e['r']}")
            ax.annotate(
                f"Cross-peer under d = 1:\nφ_s = {fmt(e['d1_phi_s'])}",
                xy=(e["r"], e["d1_phi_s"]), xytext=(e["r"] + 0.75, 0.16),
                fontsize=8.5, color="#92400E", va="center",
                arrowprops=dict(arrowstyle="->", color=C["amber"], lw=1),
                bbox=annotate_box(C["amber"]), zorder=9,
            )

        cross = one(mem_rows, m=m, r=4, regime="cross_peer_institutional_memory", state_label="d0")["phi_s"]
        ax.scatter([4], [cross], s=190, facecolor="none", edgecolor=C["amber"], lw=1.4, zorder=6)
        if m == m_values[0]:
            text = (
                f"At m = {m}, both feedback regimes coincide\n"
                f"r = 4: {cross:.3f} = {cross / base:.2f}x baseline\n"
                f"Write-only: {sum(r['phi_s'] > 0 for r in write_only)}/{len(write_only)} evaluations integrated"
            )
        else:
            closed = one(mem_rows, m=m, r=4, regime="closed_loop_delayed_feedback", state_label="d0")["phi_s"]
            text = (
                f"Cross-peer at r = 4: {cross:.3f}\n"
                f"{cross / base:.2f}x memoryless baseline\n"
                f"{cross / closed:.2f}x closed-loop self-feedback"
            )
        box(ax, 0.025, 0.96, text, fontsize=8.5)
        ts = sorted(ticks)
        ax.set_xticks(ts)
        ax.set_xlim(-0.35, max(ts) + 0.45)
        ax.set_ylim(-0.065, mem_max * 1.40)
        ax.text(max(ts) + 0.35, base + 0.018, f"Baseline {base:.3f}",
                ha="right", va="bottom", fontsize=8.2, color=C["slate"])
        ax.set_title(f"B. Institutional Memory, m = {m} Active Units")
        ax.set_xlabel("Memory Registers r")
        ax.set_ylabel("Whole-System φ_s")

    lower_handles, lower_labels = bottom[1].get_legend_handles_labels()
    for idx, text_label in enumerate(lower_labels):
        if text_label.startswith("Memoryless baseline"):
            lower_labels[idx] = "Memoryless baseline"
    lower.legend(lower_handles, lower_labels, frameon=False, fontsize=9, ncol=3,
                 loc="outside lower center")

    return finish(
        fig, "Multilayer Institutional Coupling & Memory Registers (IIT 4.0, 2026)",
        "fig16_multilayer_and_memory.png",
        "A: d = 0 and d = 1 give identical values; legend counts cover all sizes, couplings and both states. "
        "B: deliberative parity at d = 0; d = 1 agrees except where marked.\n"
        "Write-only count includes both deliberative and conformist mechanisms and both states.",
    )


def fig17_hierarchy_depth_and_voting() -> Path:
    h = load_summary("pyphi2_hierarchical_depth_vs_span_of_control")
    v = load_summary("pyphi2_voting_rules_condorcet_vs_borda_vs_parity")
    fig, axes = plt.subplots(2, 2, figsize=(14.4, 10.4), layout="constrained")

    arches = [
        ("deep_tree_one_way", "Deep Tree\nOne-Way"),
        ("deep_tree_two_way", "Deep Tree\nTwo-Way"),
        ("wide_span_two_way", "Wide Span\nTwo-Way"),
        ("matrix_tree_with_peer_ring", "Matrix Tree +\nPeer Ring"),
        ("pure_mobius_heterarchy", "Pure Möbius\nHeterarchy"),
    ]
    states = [
        ("consensus", "Consensus", C["navy"]),
        ("root_dissent", "Root dissent", C["teal"]),
        ("leaf_dissent", "Leaf dissent", C["amber"]),
    ]
    hrows = h["rows"]

    def hv(n, a, s):
        return one(hrows, n=n, architecture=a, mechanism="deliberative_parity", state_label=s)

    hmax = max(r["phi_s"] for r in hrows if r["phi_s"] is not None)
    for j, n in enumerate((7, 15)):
        ax = axes[0, j]
        series = [(label, [hv(n, a, s)["phi_s"] for a, _ in arches], color)
                  for s, label, color in states]
        shade(ax, 3.5, 4.5, C["navy"], 0.06)
        draw_bars(ax, [a[1] for a in arches], series, fontsize=8.2, ymax=hmax, headroom=1.48)
        legend(ax, ncol=3, loc="upper right")
        ax.set_title(f"A. Organizational Depth vs Span of Control, n = {n}")
        ax.set_ylabel("Whole-System φ_s (Deliberative Parity)")
        ax.set_xlabel("Organizational Architecture")
        if n == 7:
            root = hv(n, "matrix_tree_with_peer_ring", "root_dissent")
            leaf = hv(n, "matrix_tree_with_peer_ring", "leaf_dissent")
            leaf_units = ", ".join(map(str, leaf["maximal_complex_units"]))
            text = (
                "Matrix tree + peer ring:\n"
                f"Root dissent: φ_s = {root['phi_s']:.3f}, "
                f"{len(root['maximal_complex_units'])}-unit complex\n"
                f"Leaf dissent: φ_s = {fmt(leaf['phi_s'])}, "
                f"complex [{leaf_units}]"
            )
        else:
            mob = hv(n, "pure_mobius_heterarchy", "consensus")["phi_s"]
            tree = hv(n, "deep_tree_two_way", "consensus")["phi_s"]
            wide = [hv(n, "wide_span_two_way", s)["phi_s"] for s, _, _ in states]
            assert len(set(wide)) == 1
            text = (
                f"Pure Möbius / two-way deep tree: {mob / tree:.2f}x\n"
                f"Wide-span two-way: φ_s = {fmt(wide[0])} in all {len(wide)} states"
            )
        box(ax, 0.025, 0.88, text)

    names = {
        "dictatorship": "Dictatorship",
        "unanimity_veto": "Unanimity / veto",
        "weighted_oligarchy": "Weighted oligarchy",
        "simple_majority_condorcet": "Simple majority",
        "supermajority_4_of_5": "Supermajority",
        "deliberative_parity_xor": "Deliberative parity (XOR)",
    }
    ds = ["d0", "d1", "d2"]
    dstyles = [
        ("d0", "d = 0", "o", 145),
        ("d1", "d = 1", "s", 78),
        ("d2", "d = 2", "^", 34),
    ]
    vmax = max(r["phi_s"] for r in v["rows"] if r["n"] in (16, 20))
    for j, n in enumerate((16, 20)):
        ax = axes[1, j]
        k = 3
        data = {}
        for rule in v["rules"]:
            pf = v["pivotal_fractions"][f"n{n}_k{k}"][rule]
            data[rule] = {
                "x": pf["mean_pivotal_fraction"],
                "frac": pf["mean_pivotal_fraction_exact"],
                "y": [one(v["rows"], n=n, k=k, rule=rule, state_label=d)["phi_s"] for d in ds],
            }
        handles = []
        for idx, (d, label, marker, size) in enumerate(dstyles):
            color = [C["navy"], C["teal"], C["amber"]][idx]
            xs = [data[r]["x"] for r in v["rules"]]
            ys = [data[r]["y"][idx] for r in v["rules"]]
            sc = ax.scatter(xs, ys, marker=marker, s=size, facecolor=color,
                            edgecolor="white", linewidth=0.7, label=label, zorder=4 + idx,
                            clip_on=False)

        parity = data["deliberative_parity_xor"]
        assert len(set(parity["y"])) == 1
        ax.plot([parity["x"], parity["x"]], [0, parity["y"][0]],
                color=C["navy"], lw=1.5, ls=":", zorder=2)
        ax.annotate(
            f"Only deliberative parity\nsurvives d = 1 and d = 2\n"
            f"{pct(parity['x'])} pivotal; φ_s = {parity['y'][0]:.3f}",
            xy=(parity["x"], parity["y"][0]),
            xytext=(0.62, 0.18),
            textcoords=ax.transAxes,
            ha="center", va="center", multialignment="left",
            fontsize=8.7, color=C["navy"], fontweight="bold",
            arrowprops=dict(arrowstyle="->", color=C["navy"], lw=1),
            bbox=annotate_box(C["navy"]), zorder=8,
        )

        ordered = sorted(v["rules"], key=lambda r: (data[r]["x"], v["rules"].index(r)))
        lines = [f"{'Rule':<21}{'Pivotal':>8}{'d=0':>9}{'d=1':>8}{'d=2':>8}"]
        for rule in ordered:
            q = data[rule]

            def small(y):
                if y == 0:
                    return "0"
                if y < 0.01:
                    return f"{y:.4f}"
                return f"{y:.3f}"

            frac = pct(q["x"]) if q["x"] == 1 else q["frac"]
            yy = [small(y) for y in q["y"]]
            name = "Deliberative parity" if rule == "deliberative_parity_xor" else names[rule]
            lines.append(f"{name:<21}{frac:>8}{yy[0]:>9}{yy[1]:>8}{yy[2]:>8}")
        ax.text(
            0.025, 0.88, "\n".join(lines), transform=ax.transAxes,
            ha="left", va="top", fontsize=8.0, family="DejaVu Sans Mono",
            color="#1F2937", linespacing=1.35,
            bbox=annotate_box(C["slate"]), zorder=9,
        )
        unique = sorted({data[r]["x"] for r in v["rules"]})
        ax.set_xticks(unique)
        ax.set_xticklabels([pct(round(x, 4)) if x != 1 else pct(x) for x in unique], fontsize=8.5)
        # Use readable fraction and percentage labels.
        xt = []
        for x in unique:
            rule = next(r for r in v["rules"] if data[r]["x"] == x)
            xt.append(f"{x * 100:.0f}%" if x == 1 else
                      f"{data[rule]['frac']}\n({x * 100:.1f}%)")
        xt[-1] = f"{pct(unique[-1])}\n" if unique[-1] == 1 else xt[-1]
        ax.set_xticklabels(xt, fontsize=8.5, va="top")
        ax.set_xlim(min(unique) - 0.08, max(unique) + 0.07)
        ax.set_ylim(-0.035, vmax * 1.47)
        ax.set_title(f"B. Constitutional Voting Rules, n = {n}")
        ax.set_xlabel("Analytical Mean Pivotal-Voter Fraction")
        ax.set_ylabel("Whole-System φ_s (Möbius, 3 Inputs)")
        legend(ax, ncol=3, loc="upper left")

    # Put state legends below? Keep them consistent and separate from tables later if needed.
    return finish(
        fig, "Organizational Hierarchies & Constitutional Voting Rules (IIT 4.0, 2026)",
        "fig17_hierarchy_depth_and_voting.png",
        "A: unres. = unresolved state tie (not a zero). Conformist majority gives zero for both hierarchy sizes. "
        "B: coincident states are drawn as nested markers at their exact coordinates.\n"
        "B: at n = 16 and 20, only deliberative parity sustains positive integration under d = 1 and d = 2.",
    )



def fig18_quorum_critical_mass() -> Path:
    d = load_summary("pyphi2_quorum_sensing_and_critical_mass")
    fig, axes = plt.subplots(2, 2, figsize=(14.0, 10.0), layout="constrained", sharex=True, sharey=True)
    background = "AND"
    styles = [
        ("mobius_heterarchy", "spaced_distributed", "Möbius: distributed reformers", C["navy"], "-", "o"),
        ("mobius_heterarchy", "contiguous_vanguard", "Möbius: contiguous vanguard", C["teal"], "-", "s"),
        ("flat_ring", "spaced_distributed", "Flat ring: distributed reformers", C["amber"], "--", "^"),
        ("flat_ring", "contiguous_vanguard", "Flat ring: contiguous vanguard", C["crimson"], ":", "v"),
    ]

    def curve(n, diss, topology, placement):
        return sorted(
            [r for r in d["rows"] if r["n"] == n and r["d"] == diss
             and r["background"] == background and r["topology"] == topology
             and r["placement"] == placement],
            key=lambda r: r["m_delib"],
        )

    def threshold(n, diss, placement, kind):
        return d["headlines"]["thresholds"][
            f"n{n}_mobius_heterarchy_{background}_{placement}_d{diss}"
        ][kind]

    sizes = [16, 20]
    ymax = max(r["phi_s"] for r in d["rows"] if r["n"] in sizes)

    for i, n in enumerate(sizes):
        for j, diss in enumerate((0, 1)):
            ax = axes[i, j]
            flat_a = curve(n, diss, "flat_ring", "spaced_distributed")
            flat_b = curve(n, diss, "flat_ring", "contiguous_vanguard")
            combine = diss == 1 and [r["phi_s"] for r in flat_a] == [r["phi_s"] for r in flat_b]
            for topology, placement, label, color, ls, marker in styles:
                if combine and topology == "flat_ring":
                    continue
                rows = curve(n, diss, topology, placement)
                ax.plot(
                    [r["m_delib"] / n for r in rows], [r["phi_s"] for r in rows],
                    color=color, ls=ls, marker=marker, ms=5,
                    lw=2.2 if topology == "mobius_heterarchy" else 1.7,
                    mfc=color if topology == "mobius_heterarchy" else "white",
                    label=label, zorder=4 if topology == "mobius_heterarchy" else 3,
                    clip_on=False,
                )
            if combine:
                ax.plot(
                    [r["m_delib"] / n for r in flat_a], [r["phi_s"] for r in flat_a],
                    color=C["crimson"], ls="--", marker="x", ms=5.5, lw=1.7,
                    label="Flat ring: both placements", zorder=5, clip_on=False,
                )

            if diss == 0:
                lines = []
                ig = threshold(n, 0, "spaced_distributed", "first_tenth_of_full")
                ax.axvspan(ig["previous_sampled_m_delib"] / n, ig["m_delib"] / n,
                           color=C["amber"], alpha=0.13, lw=0, zorder=0)
                xs = []
                for placement, color, short in [
                    ("spaced_distributed", C["navy"], "Distributed"),
                    ("contiguous_vanguard", C["teal"], "Vanguard"),
                ]:
                    t = threshold(n, 0, placement, "first_tenth_of_full")
                    rows = curve(n, 0, "mobius_heterarchy", placement)
                    before = one(rows, m_delib=t["previous_sampled_m_delib"])
                    after = one(rows, m_delib=t["m_delib"])
                    xs.append(after["m_delib"] / n)
                    ax.scatter([after["m_delib"] / n], [after["phi_s"]], s=115,
                               facecolor="none", edgecolor=C["amber"], lw=1.6, zorder=7)
                    lines.append(
                        f"{short}: {before['phi_s']:.4f} → {after['phi_s']:.4f} "
                        f"({after['phi_s'] / before['phi_s']:.1f}x)"
                    )
                text = (
                    f"Möbius ignition: {pct(ig['previous_sampled_m_delib'] / n)} → "
                    f"{pct(ig['m_delib'] / n)} reformers\n" + "\n".join(lines)
                )
                box(ax, 0.025, 0.965, text, fontsize=8.6)
                ax.set_title(f"A. Consensus (d = 0), n = {n}")
            else:
                surv = {}
                for placement in ("contiguous_vanguard", "spaced_distributed"):
                    t = threshold(n, 1, placement, "first_positive")
                    surv[placement] = one(curve(n, 1, "mobius_heterarchy", placement), m_delib=t["m_delib"])
                vg = surv["contiguous_vanguard"]
                di = surv["spaced_distributed"]
                for rec, color in ((vg, C["teal"]), (di, C["navy"])):
                    ax.plot([rec["m_delib"] / n] * 2, [0, rec["phi_s"]], color=color,
                            lw=1.1, ls="--", alpha=0.75, zorder=1)
                    ax.scatter([rec["m_delib"] / n], [rec["phi_s"]], marker="*", s=180,
                               color=C["amber"], edgecolor="#7C2D12", lw=0.6, zorder=8)
                text = (
                    "First sampled dissent survival on Möbius:\n"
                    f"Contiguous vanguard: {vg['m_delib']}/{n} ({pct(vg['m_delib'] / n)}), "
                    f"φ_s = {vg['phi_s']:.3f}\n"
                    f"Distributed reformers: {di['m_delib']}/{n} ({pct(di['m_delib'] / n)}), "
                    f"φ_s = {di['phi_s']:.3f}"
                )
                box(ax, 0.025, 0.965, text, fontsize=8.6)
                ax.text(
                    0.035, 0.15,
                    f"Flat ring (both placements): φ_s = "
                    f"{fmt(max(r['phi_s'] for r in flat_a + flat_b if r['m_delib'] < n))} below {pct(1)}",
                    transform=ax.transAxes, color=C["crimson"], va="bottom", fontsize=8.5,
                    bbox=annotate_box(C["crimson"]), zorder=9,
                )

            ax.set_xlim(-0.025, 1.025)
            ax.set_ylim(-0.035, ymax * 1.08)
            ax.set_xticks(np.linspace(0, 1, 11))
            ax.set_xticklabels([f"{x:.0f}%" for x in np.linspace(0, 100, 11)], fontsize=8.5)
            ax.set_ylabel("Whole-System φ_s")
            if i == 1:
                ax.set_xlabel("Deliberative Reformers, m_delib / n")
            ax.tick_params(axis="x", labelbottom=True)

    for i in range(2):
        for j in range(2):
            legend(axes[i, j], ncol=1, loc="upper left", bbox_to_anchor=(0.015, 0.75))

    return finish(
        fig, "Deliberative Reform & Critical-Mass Ignition (IIT 4.0, 2026)",
        "fig18_quorum_critical_mass.png",
        "Non-reforming units follow the AND rule. Thresholds refer to sampled reformer fractions. "
        "Under d = 1, unit 0 dissents and is deliberative whenever at least one reformer exists.",
    )


def fig19_separation_of_powers_and_hubs() -> Path:
    c = load_summary("pyphi2_coalition_and_federal_bicameralism")
    h = load_summary("pyphi2_scale_free_hubs_vs_regular_mobius")
    fig = plt.figure(figsize=(14.4, 14.2), layout="constrained")
    axes = fig.subplots(3, 2)

    arches = [
        ("unitary_executive_autocracy", "Unitary\nExecutive\nAutocracy"),
        ("unicameral_mobius_assembly", "Unicameral\nMöbius\nAssembly"),
        ("bicameral_conference_committee", "Bicameral\nConference\nCommittee"),
        ("tripartite_directed_check_cycle", "Directed Cycle\nE → L → J → E"),
        ("tripartite_reciprocal_checks", "Pairwise\nReciprocal\nChecks"),
    ]
    states = [
        ("consensus", "Consensus", C["navy"]),
        ("dissent_1", "Dissent", C["teal"]),
        ("inter_branch_deadlock", "Inter-branch deadlock", C["amber"]),
    ]

    def cv(n, a, st="consensus"):
        return one(c["rows"], n=n, architecture=a, mechanism="deliberative_parity", state_label=st)

    def score_fmt(v):
        return "0" if v == 0 else f"{v:.4f}"

    for i, n in enumerate((6, 18)):
        for j, metric in enumerate(("phi_s", "partition_score")):
            ax = axes[i, j]
            series = [(label, [cv(n, a, st)[metric] for a, _ in arches], color)
                      for st, label, color in states]
            shade(ax, 0.5, 1.5, C["navy"], 0.06)
            draw_bars(
                ax, [label for _, label in arches], series,
                formatter=fmt if metric == "phi_s" else score_fmt,
                fontsize=7.9, rotation=90,
                headroom=1.95 if (n == 6 and metric == "phi_s") else (1.65 if j == 0 else 1.80),
            )
            # Null partition scores are undefined, not unresolved computations.
            for txt in ax.texts:
                if txt.get_text() == "unres.":
                    txt.set_text("n/a")
                    txt.set_color(C["slate"])
            if metric == "phi_s":
                ax.set_title(f"A. Separation of Powers: System Integration, n = {n}")
                ax.set_ylabel("Whole-System φ_s")
            else:
                ax.set_title(f"A. Separation of Powers: Normalized Partition Score, n = {n}")
                ax.set_ylabel("Normalized Partition Score (φ_s / norm)")
            ax.set_xlabel("Constitutional Architecture (Deliberative Parity)")
            legend(ax, ncol=3, loc="upper right")


            if j == 0:
                uni = cv(n, "unicameral_mobius_assembly")["phi_s"]
                divided = [cv(n, a)["phi_s"] for a, _ in arches[2:]]
                if n == 18:
                    assert len(set(divided)) == 1
                    text = (
                        f"Unicameral Möbius / each divided constitution: "
                        f"{uni / divided[0]:.2f}x\n"
                        f"({uni:.3f} vs {divided[0]:.3f}, in all {len(states)} states)"
                    )
                else:
                    directed = [cv(n, "tripartite_directed_check_cycle", st) for st, _, _ in states]
                    recip = [cv(n, "tripartite_reciprocal_checks", st) for st, _, _ in states]
                    text = (
                        f"Directed cycle integrates in {sum(r['phi_s'] > 0 for r in directed)}/{len(directed)} states; "
                        f"reciprocal checks in {sum(r['phi_s'] > 0 for r in recip)}/{len(recip)}\n"
                        "Reciprocal checks collapse under dissent and deadlock"
                    )
                box(ax, 0.025, 0.885, text, fontsize=8.6)
            else:
                directed = cv(n, "tripartite_directed_check_cycle")["partition_score"]
                recip = cv(n, "tripartite_reciprocal_checks")["partition_score"]
                ld = one(c["architecture_structure"], n=n, architecture="tripartite_directed_check_cycle")["n_cross_group_links"]
                lr = one(c["architecture_structure"], n=n, architecture="tripartite_reciprocal_checks")["n_cross_group_links"]
                assert ld == lr
                text = (
                    f"Directed cycle / reciprocal checks: {directed / recip:.2f}x\n"
                    f"Consensus; both have {ld} cross-branch links"
                )
                box(ax, 0.025, 0.885, text, fontsize=8.6)

    families = [
        ("scale_free_hub_dominated", "Hub-Dominated"),
        ("flat_ring_3_regular", "Flat Ring"),
        ("mobius_heterarchy_3_regular", "Möbius Heterarchy"),
    ]
    colors = [C["crimson"], C["teal"], C["navy"]]
    ax = axes[2, 0]
    base = [
        one(h["rows"], n=16, family=f, mechanism="deliberative_parity", condition="consensus")
        for f, _ in families
    ]
    structure = [one(h["topology_structure"], n=16, family=f) for f, _ in families]
    values = [r["phi_s"] for r in base]
    x = np.arange(len(families))
    bs = ax.bar(x, values, width=0.52, color=colors, zorder=3)
    bar_labels(ax, bs, values, formatter=lambda v: f"{v:.4f}", fontsize=9.5)
    ax.set_xticks(x)
    ax.set_xticklabels([
        f"{label}\n({s['directed_edges_including_self']} directed edges)"
        for (_, label), s in zip(families, structure)
    ], fontsize=9)
    ax.set_xlim(-0.55, len(families) - 0.45)
    ax.set_ylim(0, max(values) * 1.30)
    ax.set_title("B. Hub-Dominated vs Regular Networks, n = 16")
    ax.set_ylabel("Whole-System φ_s (Deliberative Consensus)")
    ax.set_xlabel("Network Topology")
    ax.grid(axis="x", visible=False)
    box(
        ax, 0.025, 0.96,
        f"Möbius / hub-dominated: {values[2] / values[0]:.2f}x\n"
        f"Möbius / flat ring: {values[2] / values[1]:.2f}x",
        fontsize=8.8,
    )

    ax = axes[2, 1]
    attacks = [
        ("targeted_hub_attack_and_adversary", "AND attack on unit 0 (hub-designated)", C["crimson"]),
        ("periphery_attack_and_adversary", "AND attack on last unit (periphery)", C["indigo"]),
    ]
    attack_series = []
    for condition, label, color in attacks:
        attack_series.append((
            label,
            [one(h["attack_rows"], n=12, family=f, mechanism="deliberative_parity",
                 condition=condition)["phi_s"] for f, _ in families],
            color,
        ))
    hub_att = one(h["attack_rows"], n=12, family="scale_free_hub_dominated",
                  mechanism="deliberative_parity", condition=attacks[0][0])
    per_att = one(h["attack_rows"], n=12, family="scale_free_hub_dominated",
                  mechanism="deliberative_parity", condition=attacks[1][0])
    attack_series[0] = (
        f"AND attack on unit {hub_att['attack_target']} (hub in hub-dominated graph)",
        attack_series[0][1], attack_series[0][2],
    )
    attack_series[1] = (
        f"AND attack on unit {per_att['attack_target']} (periphery)",
        attack_series[1][1], attack_series[1][2],
    )
    shade(ax, -0.5, 0.5, C["crimson"], 0.055)
    draw_bars(ax, [label for _, label in families], attack_series,
              formatter=lambda v: f"{v:.4f}", fontsize=9, rotation=0, headroom=1.57)
    legend(ax, ncol=1, loc="upper left")
    ax.set_title("B. Targeted AND Attacks, n = 12")
    ax.set_ylabel("Whole-System φ_s (Deliberative Consensus)")
    ax.set_xlabel("Network Topology")
    reduction = 1 - hub_att["phi_s"] / per_att["phi_s"]
    box(
        ax, 0.975, 0.97,
        f"Hub-dominated network:\nhub attack leaves {reduction * 100:.1f}% less\n"
        "integration than periphery attack",
        color=C["crimson"], ha="right", fontsize=8.6,
    )

    return finish(
        fig, "Separation of Powers & Hub-Dominated Networks (IIT 4.0, 2026)",
        "fig19_separation_of_powers_and_hubs.png",
        "A: IIT minimizes the normalized partition score; n/a = partition score undefined in the source data. "
        "E = executive, L = legislature, J = judiciary.\n"
        "B: edge counts include self-loops. The unattacked hub-dominated consensus value at n = 12 is unresolved.",
    )


def fig20_herding_collapse_scaling() -> Path:
    d = load_summary("pyphi2_information_cascade_and_herding_collapse")
    fig, axes = plt.subplots(2, 2, figsize=(14.0, 10.0), layout="constrained")
    states = [
        ("consensus", "Consensus", C["navy"], "-", "o"),
        ("influencer_dissent", "Influencer dissent", C["crimson"], "--", "s"),
        ("late_adopter_dissent", "Late-adopter dissent", C["teal"], "-.", "^"),
    ]

    def th(n, state):
        return one(d["thresholds"], leader="deliberative", n=n,
                   formalism=d["formalism"], state_label=state)

    halves = {n: th(n, "consensus")["half"] for n in (6, 16)}
    for j, n in enumerate((6, 16)):
        panel = "A" if j == 0 else "B"
        for i in range(2):
            ax = axes[i, j]
            for idx, (state, label, color, ls, marker) in enumerate(states):
                grid = sorted(
                    [r for r in d["mixture_rows"] if r["leader"] == "deliberative"
                     and r["n"] == n and r["formalism"] == d["formalism"]
                     and r["state_label"] == state],
                    key=lambda r: r["alpha"],
                )
                points = {r["alpha"]: r["phi_s"] for r in grid}
                t = th(n, state)
                for criterion in ("half", "zero"):
                    item = t[criterion]
                    for b in item.get("bisection_trace", []):
                        if b["alpha"] in points:
                            assert abs(points[b["alpha"]] - b["phi_s"]) < 1e-8
                        points[b["alpha"]] = b["phi_s"]
                xs = sorted(points)
                ax.plot(xs, [points[a] for a in xs], color=color, ls=ls, lw=1.8,
                        label=label, zorder=3 + (2 - idx) * 0.1)
                ax.scatter([r["alpha"] for r in grid], [r["phi_s"] for r in grid],
                           color=color, marker=marker, s=25, zorder=4,
                           facecolor="white" if idx else color, linewidth=1.2)

            half = halves[n]
            a50 = half["alpha_upper"]
            ax.axvline(a50, ymin=0, ymax=0.86, color=C["navy"], ls="--", lw=1.3, zorder=2)
            initial = one(d["mixture_rows"], leader="deliberative", n=n,
                          formalism=d["formalism"], state_label="consensus", alpha=0.0)["phi_s"]
            ax.axhline(initial / 2, color=C["slate"], lw=1.0, ls=":", zorder=1)

            zi = th(n, "influencer_dissent")["zero"]
            zl = th(n, "late_adopter_dissent")["zero"]
            lo = min(zi["alpha_midpoint"], zl["alpha_midpoint"])
            hi = max(zi["alpha_midpoint"], zl["alpha_midpoint"])
            all_y = [r["phi_s"] for r in d["mixture_rows"]
                     if r["leader"] == "deliberative" and r["n"] == n]
            ymax = max(all_y)
            ax.set_ylim(-0.035 * ymax, ymax * (1.36 if i == 0 else 1.30))
            ax.set_ylabel("Whole-System φ_s")
            ax.set_xlabel("Feed-Herding Weight α   (0 = peer deliberation, 1 = copy unit 0)")

            if i == 0:
                ax.set_xlim(-0.02, 1.02)
                ax.set_xticks(np.linspace(0, 1, 11))
                ax.set_xticklabels([f"{a:.1f}" for a in np.linspace(0, 1, 11)], fontsize=8.5)
                ax.set_title(f"{panel}. Continuous Feed Herding, n = {n}: Full Range")
                if n == 6:
                    text = (
                        f"Consensus α₅₀% = {a50:.3f}\n"
                        f"(half of initial φ_s: {initial / 2:.3f})"
                    )
                    ax.annotate(
                        text, xy=(a50, ymax * 1.02),
                        xytext=(0.56, ymax * 1.04),
                        fontsize=8.7, color=C["navy"], fontweight="bold", va="center",
                        arrowprops=dict(arrowstyle="->", color=C["navy"], lw=1),
                        bbox=annotate_box(C["navy"]), zorder=9,
                    )
                else:
                    ratio = halves[6]["alpha_upper"] / halves[16]["alpha_upper"]
                    text = (
                        f"Consensus α₅₀% = {a50:.3f}\n"
                        f"{ratio:.1f}x lower than at n = 6 "
                        f"({halves[6]['alpha_upper']:.3f})"
                    )
                    ax.annotate(
                        text, xy=(a50, ymax * 1.02),
                        xytext=(0.20, ymax * 1.04),
                        fontsize=8.7, color=C["navy"], fontweight="bold", va="center",
                        arrowprops=dict(arrowstyle="->", color=C["navy"], lw=1),
                        bbox=annotate_box(C["navy"]), zorder=9,
                    )
                legend(ax, ncol=3, loc="upper center")
                box(
                    ax, 0.97, 0.57,
                    "Dissent integration reaches zero:\n"
                    f"Late adopter: α ≈ {zl['alpha_midpoint']:.3f}\n"
                    f"Influencer: α ≈ {zi['alpha_midpoint']:.3f}",
                    color=C["crimson"], ha="right", fontsize=8.7,
                )
            else:
                ax.axvspan(lo, hi, color=C["crimson"], alpha=0.12, lw=0, zorder=0,
                           label="Dissent extinction interval")
                if n == 6:
                    limit = max(0.6, hi + 0.1)
                    ax.set_xlim(0.18, limit)
                    ax.set_xticks([0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6])
                else:
                    limit = 0.25
                    ax.set_xlim(-0.004, limit)
                    ax.set_xticks([0, 0.05, 0.10, 0.15, 0.20, 0.25])
                ax.set_title(f"{panel}. Detail of the Herding Transition, n = {n}")
                ax.annotate(
                    f"α₅₀% = {a50:.3f}",
                    xy=(a50, initial / 2),
                    xytext=(0.68, 0.40) if n == 6 else (0.60, 0.73),
                    textcoords="axes fraction",
                    fontsize=8.7, color=C["navy"], va="center",
                    arrowprops=dict(arrowstyle="->", color=C["navy"], lw=1),
                    bbox=annotate_box(C["navy"]), zorder=9,
                )
                for z, color, name in (
                    (zl, C["teal"], "Late adopter"),
                    (zi, C["crimson"], "Influencer"),
                ):
                    ax.scatter([z["alpha_upper"]], [z["phi_upper"]], marker="X", s=55,
                               color=color, edgecolor="white", lw=0.6, zorder=7)
                box(
                    ax, 0.975, 0.95,
                    f"Dissent extinction: α ≈ {lo:.3f}–{hi:.3f}\n"
                    f"Late adopter α ≈ {zl['alpha_midpoint']:.3f}; "
                    f"influencer α ≈ {zi['alpha_midpoint']:.3f}",
                    color=C["crimson"], ha="right", fontsize=8.3,
                ) if n == 16 else ax.legend(frameon=True, facecolor="white", edgecolor="none", framealpha=1,
                                          fontsize=8.5, ncol=2, loc="upper left")

    return finish(
        fig, "Feed Herding & the Collapse of Deliberative Integration (IIT 4.0, 2026)",
        "fig20_herding_collapse_scaling.png",
        "Lines connect all recorded grid and bisection evaluations; larger markers denote the uniform 0.1 grid. "
        "Dotted horizontal line: half of initial consensus φ_s.\n"
        "α₅₀% is the upper end of the recorded bisection bracket (first recorded value below half). "
        "Consensus threshold bracket at n = 6: "
        f"[{halves[6]['alpha_lower']:.4f}, {halves[6]['alpha_upper']:.4f}].",
    )


def main() -> int:
    outs = [
        fig16_multilayer_and_memory(),
        fig17_hierarchy_depth_and_voting(),
        fig18_quorum_critical_mass(),
        fig19_separation_of_powers_and_hubs(),
        fig20_herding_collapse_scaling(),
    ]
    for p in outs:
        print(f"Wrote {p} ({p.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
