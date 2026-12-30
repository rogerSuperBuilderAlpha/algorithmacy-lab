#!/usr/bin/env python3
"""Generate Publication Figure Pack 5 (fig21..fig25) at 300 DPI.

Reads Wave 11 and Wave 12 results/summary.json files from org_frontier/studies/.
Matches generate_figures_part4.py styling. Unresolved values and null partitions
are shown explicitly and are never converted to zero.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, to_rgb
from matplotlib.lines import Line2D
from matplotlib.patches import Patch, Rectangle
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
C = PALETTE
CMAPS = {
    name: LinearSegmentedColormap.from_list(name, ["#F8FAFC", "#C7D2E3" if name == "navy" else "#BFE0DD", C[name]])
    for name in ("navy", "teal", "purple")
}
CMAPS["purple"] = LinearSegmentedColormap.from_list("purple", ["#F8FAFC", "#DDD6FE", C["purple"]])


def load_summary(study_name: str) -> dict:
    return json.loads((STUDIES / study_name / "results" / "summary.json").read_text())


def one(rows, **conditions):
    matches = [r for r in rows if all(r.get(k) == v for k, v in conditions.items())]
    if len(matches) != 1:
        raise ValueError(f"Expected one record for {conditions}, found {len(matches)}")
    return matches[0]


def f4(v) -> str:
    if v is None:
        return "unres."
    if v == 0:
        return "0"
    return f"{v:.4f}"


def f5(v) -> str:
    if v is None:
        return "null"
    if v == 0:
        return "0"
    return f"{v:.5f}"


def nan(v):
    return np.nan if v is None else v


def units(us, n=None) -> str:
    if not us:
        return "None"
    if n is not None and sorted(us) == list(range(n)):
        return f"All {n} units"
    return "{" + ", ".join(str(u) for u in us) + "}"


def tint(color, amount):
    return tuple(1 - amount * (1 - c) for c in to_rgb(color))


def annotate_box(color):
    return dict(boxstyle="round,pad=0.35", facecolor="#F8FAFC", edgecolor=color, alpha=0.95)


def box(ax, x, y, text, color=None, ha="left", va="top", fontsize=8.7):
    color = color or C["navy"]
    return ax.text(
        x, y, text, transform=ax.transAxes, ha=ha, va=va, fontsize=fontsize,
        color=color, multialignment="left", linespacing=1.4,
        bbox=annotate_box(color), zorder=10,
    )


def cell(ax, x, y, text, color="#F8FAFC", text_color=None, fontsize=8.5,
         width=0.96, height=0.94, edge="white", lw=0.8, weight="normal", hatch=None):
    ax.add_patch(Rectangle(
        (x - width / 2, y - height / 2), width, height,
        facecolor=color, edgecolor=edge, linewidth=lw, hatch=hatch, zorder=2,
        clip_on=False,
    ))
    if text_color is None:
        rgb = to_rgb(color)
        # Approximate relative luminance for readable cell labels.
        lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
        lum = 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]
        text_color = "white" if lum < 0.19 else "#1F2937"
    ax.text(x, y, text, ha="center", va="center", fontsize=fontsize,
            color=text_color, fontweight=weight, zorder=6, linespacing=1.35)


def matrix(ax, xlabels, ylabels, show_y=True, fontsize=8.7, top=True):
    ax.set_xlim(-0.5, len(xlabels) - 0.5)
    ax.set_ylim(len(ylabels) - 0.5, -0.5)
    ax.set_xticks(range(len(xlabels)))
    ax.set_xticklabels(xlabels, fontsize=fontsize)
    ax.set_yticks(range(len(ylabels)))
    ax.set_yticklabels(ylabels if show_y else [""] * len(ylabels), fontsize=fontsize)
    ax.tick_params(axis="both", length=0, pad=5)
    ax.grid(False)
    for sp in ax.spines.values():
        sp.set_visible(False)
    if top:
        ax.xaxis.tick_top()
        ax.xaxis.set_label_position("top")


def heat(ax, x, y, value, vmax, text, cmap="navy", missing_color="#E5E7EB",
         fontsize=8.5, highlight=None):
    if value is None:
        cell(ax, x, y, text, color=missing_color, text_color=C["slate"], fontsize=fontsize)
    else:
        frac = 0 if vmax == 0 else value / vmax
        cell(ax, x, y, text, color=CMAPS[cmap](min(max(frac, 0), 1)), fontsize=fontsize)
    if highlight:
        ax.add_patch(Rectangle((x - 0.48, y - 0.47), 0.96, 0.94, fill=False,
                               edgecolor=highlight, linewidth=2.2, zorder=7, clip_on=False))


def legend_handles(series):
    return [Patch(facecolor=color, edgecolor="none", label=label) for label, color in series]


def hbars(ax, labels, series, xmax=None, fontsize=8.2, show_y=True,
          formatter=f4, extra_top=0.0):
    """Horizontal grouped bars; series entries are (label, values, color)."""
    y = np.arange(len(labels))
    count = len(series)
    height = 0.78 / count
    vals = [v for _, values, _ in series for v in values if v is not None]
    top = max(vals) if vals else 1
    for i, (label, values, color) in enumerate(series):
        pos = y + (i - (count - 1) / 2) * height
        ax.barh(pos, [0 if v is None else v for v in values], height=height * 0.86,
                color=color, label=label, zorder=3)
        for p, v in zip(pos, values):
            if v == 0:
                ax.plot([0, 0], [p - height * 0.34, p + height * 0.34],
                        color=color, lw=2.5, clip_on=False, zorder=5)
            ax.annotate(
                formatter(v), xy=(0 if v is None else v, p), xytext=(4, 0),
                textcoords="offset points", ha="left", va="center", fontsize=fontsize,
                color=C["crimson"] if v is None else "#1F2937", zorder=6,
            )
    ax.set_yticks(y)
    ax.set_yticklabels(labels if show_y else [""] * len(labels), fontsize=8.8)
    ax.set_ylim(len(labels) - 0.5, -0.5 - extra_top)
    ax.set_xlim(0, (xmax if xmax is not None else top) * 1.20)
    ax.grid(axis="y", visible=False)
    if not show_y:
        ax.tick_params(axis="y", length=0)


def check_text_overlap(fig, name):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    items = []
    hidden = set()
    # Include subfigures and every axis.
    def all_axes(parent):
        result = list(parent.axes)
        for sf in getattr(parent, "subfigs", []):
            result.extend(all_axes(sf))
        return result
    for ax in all_axes(fig):
        for axis, lim in ((ax.xaxis, ax.get_xlim()), (ax.yaxis, ax.get_ylim())):
            lo, hi = sorted(lim)
            for tick in axis.get_major_ticks() + axis.get_minor_ticks():
                loc = tick.get_loc()
                if loc < lo - 1e-9 or loc > hi + 1e-9:
                    hidden.update([id(tick.label1), id(tick.label2)])
    for t in fig.findobj(matplotlib.text.Text):
        if not t.get_visible() or not t.get_text().strip() or id(t) in hidden:
            continue
        if t.axes is not None and not t.axes.get_visible():
            continue
        bb = t.get_window_extent(renderer)
        if bb.width <= 0 or bb.height <= 0:
            continue
        items.append((t, bb))
    count = 0
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            a, ba = items[i]
            b, bb = items[j]
            dx = min(ba.x1, bb.x1) - max(ba.x0, bb.x0)
            dy = min(ba.y1, bb.y1) - max(ba.y0, bb.y0)
            if dx > 2 and dy > 2:
                count += 1
                print(f"OVERLAP {name}: {a.get_text()!r} <> {b.get_text()!r}")
    print(f"Text overlap check {name}: {count}")


def finish(fig, title, name, note=None):
    fig.suptitle(title, fontsize=13, fontweight="bold")
    fig.get_layout_engine().set(w_pad=0.10, h_pad=0.12, wspace=0.06, hspace=0.06)
    if note:
        fig.supxlabel(note, fontsize=9, color=C["slate"])
    for ax in fig.findobj(matplotlib.axes.Axes):
        ax.set_axisbelow(True)
    check_text_overlap(fig, name)
    out = OUT_DIR / name
    fig.savefig(out, facecolor="white")
    plt.close(fig)
    return out


def fig21_adaptive_rewiring() -> Path:
    d = load_summary("pyphi2_adaptive_rewiring_cooptation_trajectory")
    rows = d["rows"]
    states = [
        ("consensus", "Consensus (d = 0)", C["navy"], "-", "o", 11),
        ("controller_flip", "Controller dissent (d = 1)", C["teal"], "--", "s", 7.5),
        ("peer_flip", "Peer dissent (d = 1)", C["amber"], "-.", "D", 4.2),
    ]
    fig = plt.figure(figsize=(14.4, 11.4), layout="constrained")
    upper, lower = fig.subfigures(2, 1, hspace=0.035, height_ratios=[1.08, 1])
    top = list(upper.subplots(1, 3))
    bottom = list(lower.subplots(1, 2, width_ratios=[1.15, 1]))

    def get(n, s, state):
        return one(rows, n=n, trajectory="A", subordinated_units=s,
                   mechanism="deliberative_parity", state_label=state)

    handles = []
    for j, (ax, n) in enumerate(zip(top, (6, 16, 20))):
        ss = d["sweeps"][f"n{n}"]
        base = get(n, 0, "consensus")["phi_s"]
        for i, (state, label, color, ls, marker, ms) in enumerate(states):
            vals = [get(n, s, state)["phi_s"] for s in ss]
            h, = ax.plot(
                ss, [nan(v) for v in vals], color=color, ls=ls if i == 0 else ("--" if i == 1 else ":"),
                lw=2.2 if i == 0 else 1.8, marker=marker, ms=ms,
                mfc="none" if i < 2 else color, mew=1.7 if i < 2 else 1,
                label=label, zorder=3 + i,
            )
            if j == 0:
                handles.append(h)

        # Each recorded step is labeled from its computed values.
        for s in ss:
            vals = [get(n, s, st[0])["phi_s"] for st in states]
            computed = [v for v in vals if v is not None]
            positive = sorted(set(v for v in computed if v > 0))
            for v in positive:
                color = "#1F2937"
                if n == 20 and s == 4 and v == vals[1]:
                    color = C["teal"]
                below = n == 20 and s in (4, 8) and v < 0.5
                ax.annotate(f4(v), (s, v), xytext=(0, -8 if below else 11),
                                textcoords="offset points", ha="center",
                                va="top" if below else "bottom", fontsize=7.7,
                                color=color, zorder=8, rotation=90 if n != 6 else 0)

        if n != 6:
            strip_lo = base * 1.40
            strip_hi = base * 2.12
            ax.axhspan(strip_lo, strip_hi, color="#FDE8C8", alpha=0.32, lw=0, zorder=0)
            ax.text(-0.6, base * 1.99, "Unresolved state ties (gaps in the curves)",
                    fontsize=8.2, color="#92400E", va="center")
            for i, (state, _, color, _, _, _) in enumerate(states):
                unresolved = [s for s in ss if get(n, s, state)["phi_s"] is None]
                ax.scatter(unresolved, [base * (1.78 - i * 0.0) ] * len(unresolved),
                           marker="X", s=[110, 65, 25][i], color=color,
                           edgecolor="white", linewidth=0.35, zorder=5 + i)
            ax.set_ylim(-base * 0.10, strip_hi)
            ticks = [0, 0.4, 0.8, 1.2]
            ax.set_yticks(ticks)
        else:
            peer = get(6, 4, "peer_flip")["phi_s"]
            ax.annotate(f"Peer dissent\nφ_s = {f4(peer)}", xy=(4, peer),
                        xytext=(1.5, base * 0.43), ha="center", va="center",
                        fontsize=8.3, color="#92400E",
                        arrowprops=dict(arrowstyle="->", color=C["amber"], lw=1),
                        bbox=annotate_box(C["amber"]), zorder=9)
            end = get(6, 6, "consensus")
            box(ax, 0.03, 0.97,
                f"Maximal complex at s = 0 and s = 5: {units(get(6, 0, 'consensus')['maximal_complex_units'], 6)}\n"
                "s = 6: controller loses both peer inputs\n"
                f"Whole-system φ_s = {f4(end['phi_s'])}; remaining complex "
                f"{units(end['maximal_complex_units'])}, φ = {f4(end['maximal_complex_phi'])}",
                fontsize=8.0)
            ax.set_ylim(-base * 0.10, base * 1.65)
            ax.set_yticks([0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7])

        if any(v == 0 for s in ss for v in [get(n, s, "controller_flip")["phi_s"]]):
            ax.annotate("0", (n, 0), xytext=(-2, -7), textcoords="offset points",
                        ha="center", va="top", fontsize=8, color="#1F2937")
        ax.set_xticks(ss)
        ax.set_xlim(-0.75, n + 0.75)
        ax.set_xlabel("Subordination Step s")
        if j == 0:
            ax.set_ylabel("Whole-System φ_s")
        ax.set_title(f"{chr(65+j)}. Subordination, n = {n} ({d['mip_search'][f'n{n}']})", fontsize=10.8)

    handles.append(Line2D([], [], color=C["slate"], marker="X", ls="none", ms=7,
                          label="Unresolved state tie"))
    upper.legend(handles=handles, frameon=False, fontsize=9, ncol=4, loc="outside upper center")

    # D. Controller accountability at n = 6.
    conditions = [
        ("B", 0, "k_cut = 0\nController reads 1 and 3"),
        ("B", 1, "k_cut = 1\nCut 3 → 0\nController reads 1"),
        ("B", 2, "k_cut = 2\nCut both inputs\nController reads self"),
        ("B_reverse", 1, "Reverse order\nk_cut = 1\nCut 1 → 0"),
    ]
    recs = [
        [one(rows, n=6, trajectory=t, k_cut=k, mechanism="deliberative_parity", state_label=st[0])
         for t, k, _ in conditions]
        for st in states
    ]
    ax = bottom[0]
    x = np.arange(len(conditions))
    width = 0.25
    for i, st in enumerate(states):
        vals = [r["phi_s"] for r in recs[i]]
        pos = x + (i - 1) * width
        ax.bar(pos, vals, width=width * 0.88, color=st[2], label=st[1], zorder=3)
        for p, v in zip(pos, vals):
            if v == 0:
                ax.plot([p-width*.38, p+width*.38], [0, 0], color=st[2], lw=2.5,
                        clip_on=False, zorder=5)
            ax.annotate(f4(v), (p, v), xytext=(0, 4), textcoords="offset points",
                        ha="center", va="bottom", fontsize=7.8, rotation=90, zorder=6)
    ax.set_xticks(x)
    ax.set_xticklabels([c[2] for c in conditions], fontsize=8.3)
    ax.set_xlim(-0.5, 3.5)
    ax.set_ylim(0, 0.79)
    ax.set_yticks([0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7])
    ax.grid(axis="x", visible=False)
    ax.axvline(2.5, color=C["slate"], lw=0.9, ls=":", alpha=0.7)
    ax.set_ylabel("Whole-System φ_s")
    ax.set_title("D. Severing Controller Accountability, n = 6 (s = 5)")
    box(ax, 0.025, 0.97,
        "Starting point: all 5 peers subordinated; controller still reads units 1 and 3.\n"
        "Cutting 3 → 0 first leaves consensus integrated but ends both dissent cases.",
        fontsize=8.2)

    # E. Maximal complexes and partition scores across the same conditions.
    ax = bottom[1]
    for yi in range(len(conditions)):
        for i, st in enumerate(states):
            r = recs[i][yi]
            cu = r["maximal_complex_units"]
            color = C["navy"] if len(cu) == 6 else (C["crimson"] if len(cu) <= 1 else C["purple"])
            text = f"{units(cu)}\nφ = {f4(r['maximal_complex_phi'])}\nScore: {f5(r['partition_score'])}"
            cell(ax, i, yi, text, color=tint(color, 0.10), text_color="#1F2937", fontsize=8.5)
    matrix(ax, ["Consensus", "Controller dissent", "Peer dissent"],
           ["k_cut = 0", "k_cut = 1\n(cut 3 → 0)", "k_cut = 2", "Reverse order\nk_cut = 1\n(cut 1 → 0)"],
           fontsize=8.7)
    ax.set_title("E. Maximal Complexes & Partition Scores, n = 6", pad=12)
    ax.legend(handles=legend_handles([
        ("Whole system", tint(C["navy"], 0.35)),
        ("Partial complex", tint(C["purple"], 0.35)),
        ("Single unit", tint(C["crimson"], 0.35)),
    ]), loc="upper center", bbox_to_anchor=(0.5, -0.015), ncol=3, frameon=False, fontsize=8.5)

    majority = [r for r in rows if r["mechanism"] == "conformist_majority"]
    zeros = sum(r["phi_s"] == 0 for r in majority)
    return finish(
        fig, "Progressive Subordination & Loss of Controller Accountability (IIT 4.0, 2026)",
        "fig21_adaptive_rewiring_capture_cliff.png",
        "A–C: deliberative parity; coincident state curves use nested markers. Lines do not bridge unresolved state ties. "
        f"Conformist majority: φ_s = 0 in {zeros}/{len(majority)} evaluations.\n"
        "E: braces list maximal-complex units; φ is the complex value; Score is the whole-system partition score. "
        "null = no partition returned.",
    )

def fig22_spatial() -> Path:
    d = load_summary("pyphi2_spatial_2d_lattice_vs_torus_vs_mobius")
    f = d["formalism"]
    states = ["consensus", "corner_dissent", "interior_dissent"]
    primary = [r for r in d["rows"] if r["formalism"] == f]
    directed = [r for r in d["directed_control_rows"] if r["formalism"] == f]
    center = [r for r in d["center_capital_control_rows"] if r["formalism"] == f]

    defs = [
        ("1D Möbius (3-parent)", primary, "1d_mobius_benchmark", "deliberative_parity"),
        ("Open 2D grid", primary, "open_2d_grid", "deliberative_parity"),
        ("Periodic 2D torus", primary, "periodic_2d_torus", "deliberative_parity"),
        ("Klein-twisted 2D torus", primary, "twisted_2d_mobius_torus", "deliberative_parity"),
        ("One-way capital (corner)", primary, "grid_with_one_way_capital", "deliberative_parity"),
        ("One-way capital (center)", center, "grid_with_one_way_center_capital", "deliberative_parity"),
        ("Directed 3-parent grid", directed, "open_2d_grid", "deliberative_parity"),
        ("Directed 3-parent torus", directed, "periodic_2d_torus", "deliberative_parity"),
        ("Directed 3-parent Klein torus", directed, "twisted_2d_mobius_torus", "deliberative_parity"),
        ("Directed 3-parent capital", directed, "grid_with_one_way_capital", "deliberative_parity"),
        ("Majority: 1D Möbius", primary, "1d_mobius_benchmark", "conformist_majority"),
        ("Majority: open 2D grid", primary, "open_2d_grid", "conformist_majority"),
        ("Majority: periodic 2D torus", primary, "periodic_2d_torus", "conformist_majority"),
        ("Majority: Klein-twisted torus", primary, "twisted_2d_mobius_torus", "conformist_majority"),
        ("Majority: one-way capital", primary, "grid_with_one_way_capital", "conformist_majority"),
    ]

    fig = plt.figure(figsize=(14.4, 15.0), layout="constrained")
    subs = fig.subfigures(2, 1, hspace=0.035)
    all_primary_majority = [r for r in primary if r["mechanism"] == "conformist_majority"]
    for mi, (sub, metric, cmap) in enumerate((
        (subs[0], "phi_s", "navy"),
        (subs[1], "partition_score", "teal"),
    )):
        axes = list(sub.subplots(1, 3))
        vmax = max(r[metric] for rows in (primary, directed, center) for r in rows if r[metric] is not None)
        for j, (ax, n) in enumerate(zip(axes, (6, 9, 16))):
            for yi, (_, rows, arch, mech) in enumerate(defs):
                for xi, state in enumerate(states):
                    r = one(rows, n=n, architecture=arch, mechanism=mech, state_label=state)
                    v = r[metric]
                    if r["status"] != "computed":
                        cell(ax, xi, yi, "unresolved", color="#FDE8C8", text_color="#92400E", fontsize=8.2)
                    elif v is None:
                        cell(ax, xi, yi, "null", color="#E5E7EB", text_color=C["slate"], fontsize=8.5)
                    else:
                        heat(ax, xi, yi, v, vmax, f4(v) if metric == "phi_s" else f5(v),
                             cmap=cmap, fontsize=8.5)
            matrix(ax, ["Consensus", "Corner dissent", "Interior dissent"],
                   [z[0] for z in defs], show_y=j == 0, fontsize=8.5)
            gr = d["grids"][f"n{n}"]
            letter = "A" if mi == 0 else "B"
            name = "Whole-System φ_s" if mi == 0 else "Partition Score"
            ax.set_title(
                f"{letter}. {name}, n = {n} ({gr['rows']} × {gr['columns']}, {d['mip_search'][f'n{n}']})",
                fontsize=10.8, pad=10,
            )
        cmap_obj = CMAPS[cmap]
        sm = plt.cm.ScalarMappable(norm=matplotlib.colors.Normalize(0, vmax), cmap=cmap_obj)
        cb = sub.colorbar(sm, ax=axes, location="bottom", shrink=0.48, aspect=45, pad=0.025,
                          fraction=0.035)
        cb.set_label("Whole-System φ_s" if mi == 0 else "Partition Score", fontsize=8.7)
        cb.ax.tick_params(labelsize=8)
        cb.outline.set_visible(False)

    extra = [r for rows in (directed, center) for r in rows if r["mechanism"] == "conformist_majority"]
    mobius = [r for r in primary if r["architecture"] == "1d_mobius_benchmark"
              and r["mechanism"] == "deliberative_parity"]
    return finish(
        fig, "Spatial Grids, Tori, Klein Twists & the 1D Möbius Benchmark (IIT 4.0, 2026)",
        "fig22_spatial_2d_lattice_vs_torus_vs_mobius.png",
        f"Deliberative 1D Möbius: positive φ_s in {sum(r['phi_s'] > 0 for r in mobius)}/{len(mobius)} evaluations. "
        f"Primary majority controls: φ_s = 0 in {sum(r['phi_s'] == 0 for r in all_primary_majority)}/{len(all_primary_majority)}; "
        f"directed and center-capital majority controls: {sum(r['phi_s'] == 0 for r in extra)}/{len(extra)}.\n"
        "Primary 2D grids use von Neumann neighborhoods (center cells have 5 parents, including self). "
        "Each metric uses one color scale across all three sizes.\nOrange: unresolved state tie. Gray (null): no partition returned.",
    )


def fig23_causal_emergence() -> Path:
    d = load_summary("pyphi2_causal_emergence_macro_vs_micro_gap")
    rows = d["rows"]
    eps = d["design"]["eps"]
    for r in rows:
        assert abs(r["delta_ce_phi_s"] - (r["phi_s_macro"] - r["phi_s_micro"])) < 1e-8

    families = [
        ("redundant_deliberative_pairs", "Redundant deliberative pairs", C["navy"]),
        ("conformist_ising_micro", "Symmetric conformist Ising", C["teal"]),
        ("coercive_one_way_micro", "Coercive one-way control", C["crimson"]),
    ]
    fig = plt.figure(figsize=(14.4, 12.0), layout="constrained")
    upper, lower = fig.subfigures(2, 1, hspace=0.035, height_ratios=[0.95, 1.15])
    top = list(upper.subplots(1, 3))
    bottom = list(lower.subplots(1, 3))

    peaks = []
    for family, _, _ in families:
        fr = [r for r in rows if r["family"] == family]
        peaks.append(max(fr, key=lambda r: r["delta_ce_phi_s"]))

    for j, ax in enumerate(top[:2]):
        family, label, _ = families[j]
        for rule, color, ls, marker in (
            ("OR", C["teal"], "-", "o"),
            ("AND", C["navy"], "--", "s"),
            ("XOR", C["purple"], ":", "^"),
        ):
            vals = [one(rows, n_micro=6, family=family, coarse_grain_rule=rule, eps=e, d=0)["phi_s_macro"]
                    for e in eps]
            ax.plot(eps, vals, color=color, ls=ls, lw=2, marker=marker, ms=5.5,
                    mfc=color if rule != "AND" else "white", mew=1.6,
                    label=f"Macro φ_s: {rule}", zorder=4)
            if family == "redundant_deliberative_pairs" or rule == "OR":
                for e, v in zip(eps, vals):
                    if rule == "XOR":
                        continue
                    other_rule = "AND" if rule == "OR" else "OR"
                    other = one(rows, n_micro=6, family=family, coarse_grain_rule=other_rule, eps=e, d=0)["phi_s_macro"]
                    above = v >= other
                    # Keep labels on small values above the baseline.
                    if v < 0.13 and above is False:
                        above = True
                    offset = (0, 12 if above else -12)
                    ha = "center"
                    va = "bottom" if above else "top"
                    if family == "redundant_deliberative_pairs" and e == 0.25:
                        offset = (0, 24) if rule == "AND" else (2, -12)
                    if family == "redundant_deliberative_pairs" and e == 0.35:
                        if rule == "OR":
                            offset = (0, 11)
                        else:
                            offset = (8, 0)
                            ha, va = "left", "center"
                    if family == "redundant_deliberative_pairs" and e == 0.05 and rule == "OR":
                        offset = (-2, 12)
                    ax.annotate(f4(v), (e, v), xytext=offset,
                                textcoords="offset points", ha=ha,
                                va=va, fontsize=7.6, color=color, zorder=8,
                                bbox=dict(facecolor="white", edgecolor="none", pad=0.6, alpha=0.9))
        micro = [one(rows, n_micro=6, family=family, coarse_grain_rule="OR", eps=e, d=0)["phi_s_micro"] for e in eps]
        ax.plot(eps, micro, color=C["slate"], lw=2.5, marker="x", ms=7, label="Micro φ_s", zorder=6)
        p = peaks[j]
        ax.scatter([p["eps"]], [p["phi_s_macro"]], s=230, facecolor="none",
                   edgecolor=C["amber"], lw=1.7, zorder=7)
        box(ax, 0.03, 0.97,
            f"Peak Δ_CE = {p['delta_ce_phi_s']:+.4f}\n"
            f"{p['coarse_grain_rule']}, ε = {p['eps']:.2f}, consensus",
            color=families[j][2], fontsize=8.7)
        ax.set_xticks(eps)
        ax.set_xticklabels([f"{e:.2f}" for e in eps])
        ax.set_xlim(0.015, 0.415)
        ax.set_ylim(-0.16, 0.98)
        ax.set_yticks([0, 0.2, 0.4, 0.6, 0.8])
        ax.set_xlabel("Noise ε")
        ax.set_ylabel("Integrated Information φ_s")
        ax.set_title(f"{chr(65+j)}. {label}, n = 6")

    ax = top[2]
    hbars(
        ax,
        ["Redundant\ndeliberative", "Symmetric\nIsing", "Coercive\none-way"],
        [
            ("Micro φ_s", [p["phi_s_micro"] for p in peaks], C["slate"]),
            ("Macro φ_s", [p["phi_s_macro"] for p in peaks], C["navy"]),
            ("Δ_CE = macro − micro", [p["delta_ce_phi_s"] for p in peaks], C["teal"]),
        ],
        fontsize=8.2,
    )
    ax.set_xlabel("Integrated Information φ_s")
    ax.set_title("C. Micro, Macro & Δ_CE at Family Peaks")
    ax.set_ylim(2.5, -1.20)
    ax.legend(frameon=False, fontsize=8.3, loc="upper left", ncol=1,
              handlelength=1.5, borderaxespad=0.2)

    h, l = top[0].get_legend_handles_labels()
    upper.legend(h, l, loc="outside upper center", ncol=4, frameon=False, fontsize=9)

    rules = ["OR", "AND", "XOR"]
    line_defs = [(n, rule) for n in (4, 6) for rule in rules]
    deltas_max = max(r["delta_ce_phi_s"] for r in rows)
    for j, (ax, (family, label, color)) in enumerate(zip(bottom, families)):
        # Show both states: rows combine size, rule and state would be too many.
        # Columns alternate? Columns: consensus for four noise levels.
        for yi, (n, rule) in enumerate(line_defs):
            for xi, e in enumerate(eps):
                r0 = one(rows, n_micro=n, family=family, coarse_grain_rule=rule, eps=e, d=0)
                r1 = one(rows, n_micro=n, family=family, coarse_grain_rule=rule, eps=e, d=1)
                v = r0["delta_ce_phi_s"]
                def signed(z):
                    return "0" if z == 0 else f"{z:+.4f}"
                highlight = None
                if r0 is peaks[j] and j < 2:
                    highlight = C["amber"]
                text = f"{signed(v)}\n{signed(r1['delta_ce_phi_s'])}"
                # Use the maximum of the two states only for the background color.
                heat(ax, xi, yi, max(v, r1["delta_ce_phi_s"]), deltas_max, text,
                     cmap="navy", fontsize=8.0, highlight=highlight)
        matrix(ax, [f"ε = {e:.2f}" for e in eps],
               [f"n = {n}, {rule}" for n, rule in line_defs],
               show_y=j == 0, fontsize=8.5)
        fr = [r for r in rows if r["family"] == family]
        emergent = sum(r["delta_ce_phi_s"] > 0 for r in fr)
        if j == 2:
            coh = sum(r["phi_s_micro"] == 0 and r["phi_s_macro"] == 0 and r["delta_ce_phi_s"] == 0 for r in fr)
            assert coh == len(fr)
            title = f"F. No-Coercive-Emergence Law\n{coh}/{len(fr)}: micro = macro = Δ_CE = 0"
            ax.set_title(title, color=C["crimson"], pad=10)
        else:
            ax.set_title(f"{chr(68+j)}. Δ_CE: {label}\nPositive in {emergent}/{len(fr)} evaluations", pad=10)

    micro_zero = sum(r["phi_s_micro"] == 0 for r in rows)
    return finish(
        fig, "Causal Emergence between Micro & Macro Systems (IIT 4.0, 2026)",
        "fig23_causal_emergence_macro_vs_micro.png",
        f"Δ_CE = macro φ_s − micro φ_s. Micro φ_s = 0 in {micro_zero}/{len(rows)} evaluations; all computations use EXACT search.\n"
        "A–B: consensus, orange ring marks the family peak. D–F: upper value in each cell is consensus (d = 0); "
        "lower value is dissent in block 0 (d = 1).\n"
        "D–F color represents the larger of the two Δ_CE values in each cell. "
        "C: coercive row uses the first coercive condition (all coercive values are identical).",
    )

def fig24_timescales() -> Path:
    d = load_summary("pyphi2_heterogeneous_timescales_fast_algo_vs_slow_delib")
    rows = [r for r in d["rows"] if r["formalism"] == d["formalism"]]
    states = [
        ("consensus", "Consensus (d = 0)", C["navy"]),
        ("fast_unit_dissent", "Fast-unit dissent (d = 1)", C["teal"]),
        ("slow_unit_dissent", "Slow-unit dissent (d = 1)", C["amber"]),
    ]
    rates = [0.1, 0.25, 0.5, 0.75, 1.0]
    fig = plt.figure(figsize=(14.4, 11.4), layout="constrained")
    upper, lower = fig.subfigures(2, 1, hspace=0.035, height_ratios=[1.08, 1])
    top = list(upper.subplots(1, 2))
    bottom = list(lower.subplots(1, 2))
    classes = {
        "unified": ("Includes all units", C["navy"]),
        "fast_only": ("Fast units only", C["amber"]),
        "slow_only": ("Slow units only", C["purple"]),
        "mixed_partial": ("Mixed partial complex", C["teal"]),
    }

    for j, n in enumerate((6, 16)):
        records = {}
        for state, _, _ in states:
            for rate in rates:
                if rate == 1.0:
                    r = one(rows, n=n, regime="uniform_fast_mobius", state_label=state)
                else:
                    r = one(rows, n=n, regime="fast_algo_slow_humans_mobius",
                            r_slow=rate, state_label=state)
                records[(state, rate)] = r

        ax = top[j]
        x = np.arange(len(rates))
        # Equal category spacing keeps the three series readable; labels retain actual rates.
        shade_x = rates.index(0.75)
        ax.axvspan(shade_x - 0.5, shade_x + 0.5, color=C["emerald"], alpha=0.09, lw=0)
        ax.axvspan(-0.5, 0.5, color=C["amber"], alpha=0.08, lw=0)
        width = 0.26
        for i, (state, label, color) in enumerate(states):
            vals = [records[(state, rate)]["phi_s"] for rate in rates]
            pos = x + (i - 1) * width
            ax.bar(pos, vals, width=width * 0.87, color=color, label=label, zorder=3)
            for p, v in zip(pos, vals):
                if v == 0:
                    ax.plot([p-width*.38, p+width*.38], [0, 0], color=color, lw=2.5,
                            clip_on=False, zorder=5)
                ax.annotate(f4(v), (p, v), xytext=(0, 4), textcoords="offset points",
                            ha="center", va="bottom", fontsize=7.8,
                            rotation=90 if v > 0 else 0, zorder=6)
        r0 = records[("consensus", 0.1)]
        st = one(d["structure"], n=n, condition=r0["condition"])
        box(ax, 0.02, 0.97,
            f"r = 0.10 ({r0['timescale_ratio']:.0f}x slower humans), consensus:\n"
            f"Complex ejects all {len(st['slow_units'])} slow units; retains fast units "
            f"{units(r0['complex_units'])} (φ = {f4(r0['complex_phi'])})",
            color="#B45309", fontsize=8.5)
        topval = max(r["phi_s"] for r in records.values())
        ax.set_ylim(0, topval * 1.62)
        ax.set_xticks(x)
        ax.set_xticklabels([
            "0.10", "0.25", "0.50", "0.75", "1.00\n(uniform baseline)"
        ], fontsize=9)
        ax.get_xticklabels()[shade_x].set_color(C["emerald"])
        ax.get_xticklabels()[shade_x].set_fontweight("bold")
        ax.set_xlim(-0.5, len(rates) - 0.5)
        ax.grid(axis="x", visible=False)
        ax.set_xlabel("Human Deliberation Rate r (fast algorithmic units: 1.00)")
        ax.set_ylabel("Whole-System φ_s")
        ax.set_title(f"{chr(65+j)}. Whole-System Integration, n = {n} ({d['mip_search'][f'n{n}']})")

        first = [
            rate for rate in rates
            if all(records[(s[0], rate)]["phi_s"] > 0 for s in states)
        ][0]
        box(ax, 0.02, 0.82,
            f"First tested rate with both dissent types integrated: r = {first:.2f}",
            color=C["emerald"], fontsize=8.5)

        ax = bottom[j]
        for yi, (state, _, _) in enumerate(states):
            for xi, rate in enumerate(rates):
                r = records[(state, rate)]
                _, color = classes[r["complex_classification"]]
                cu = r["complex_units"]
                text = f"{units(cu, n)}\nφ = {f4(r['complex_phi'])}"
                cell(ax, xi, yi, text, color=tint(color, 0.16), text_color="#1F2937",
                     fontsize=9)
        matrix(ax, ["0.10", "0.25", "0.50", "0.75", "1.00"],
               [s[1] for s in states], show_y=True, fontsize=9)
        ax.set_xlabel("Human Deliberation Rate r", fontsize=10, labelpad=5)
        # Keep rate labels at the bottom for this panel to separate them from the title.
        ax.xaxis.tick_bottom()
        ax.xaxis.set_label_position("bottom")
        name = "Maximal Complexes" if n == 6 else "Strongest Tested Complexes"
        ax.set_title(f"{chr(67+j)}. {name}, n = {n}", pad=12)
        ax.text(0.0, -0.17,
                f"Fast units: {units(st['fast_units'])}; slow units: {units(st['slow_units'])}",
                transform=ax.transAxes, fontsize=8.4, color=C["slate"], va="top", wrap=True)

    upper.legend(handles=legend_handles([(s[1], s[2]) for s in states]),
                 loc="outside upper center", ncol=3, frameon=False, fontsize=9)
    lower.legend(handles=legend_handles([
        (label, tint(color, 0.30)) for key, (label, color) in classes.items() if key != "mixed_partial"
    ]), loc="outside lower center", ncol=3, frameon=False, fontsize=9)

    coercive = [r for r in d["rows"] if r["regime"] == "fast_coercive_algo_slow_humans"]
    assert all(r["phi_s"] == 0 for r in coercive)
    return finish(
        fig, "Heterogeneous Timescales: Fast Algorithms & Slow Deliberation (IIT 4.0, 2026)",
        "fig24_heterogeneous_timescales_ejection.png",
        "Rate columns are equally spaced; r = 1.00 is the uniformly fast baseline. "
        "n = 6 searches all subsets; n = 16 compares a restricted set of candidate complexes.\n"
        f"Coercive fast control: whole-system φ_s = 0 in {sum(r['phi_s'] == 0 for r in coercive)}/{len(coercive)} "
        "evaluations across both sizes and both recorded IIT versions (r = 0.25).",
    )


def fig25_institutions() -> Path:
    h = load_summary("pyphi2_exit_voice_loyalty_hirschman_dynamics")
    g = load_summary("pyphi2_incentive_misalignment_goodhart_proxy_capture")
    hr = [r for r in h["rows"] if r["formalism"] == "IIT_4_0_2026"]
    gr = [r for r in g["rows"] if r["formalism"] == "IIT_4_0_2026"]

    fig, (a, b) = plt.subplots(1, 2, figsize=(14.4, 9.2), layout="constrained",
                               width_ratios=[1.05, 1])

    # A: show n = 16 at consensus, where isolated and collective exit have matched sizes.
    # Use three metrics to distinguish whole-system integration from internal subgroups.
    conditions = [
        ("voice_reciprocal_mobius_parity", "Reciprocal voice"),
        ("loyalty_silent_majority_conformist_majority", "Silent loyalty (majority)"),
        ("loyalty_silent_majority_one_way_obedience", "Silent loyalty (obedience)"),
        ("voice_suppressed_oneway_upward_out_only", "Suppressed voice (upward only)"),
        ("voice_suppressed_oneway_majority_overridden", "Suppressed voice (overridden)"),
        ("exit_isolated_singletons_singletons_k4", "Isolated exit (4 units)"),
        ("exit_isolated_singletons_singletons_k8", "Isolated exit (8 units)"),
        ("exit_counterpublic_enclave_unbridged_k4", "Counterpublic enclave (4 units)"),
        ("exit_counterpublic_enclave_unbridged_k8", "Counterpublic enclave (8 units)"),
        ("exit_counterpublic_enclave_bridged_k4", "Bridged enclave (4 units)"),
        ("exit_counterpublic_enclave_bridged_k8", "Bridged enclave (8 units)"),
    ]
    selected = [one(hr, n=16, condition=c, state_label="consensus") for c, _ in conditions]
    whole, exiting = [], []
    for r in selected:
        whole.append(r["phi_s"])
        subs = r["subsystems"]
        if any(s["group"] == "enclave" for s in subs):
            vals = [s["phi_s"] for s in subs if s["group"] == "enclave"]
            exiting.append(max(vals))
        elif any(s["group"] == "exited_singleton" for s in subs):
            vals = [s["phi_s"] for s in subs if s["group"] == "exited_singleton"]
            assert len(set(vals)) == 1
            exiting.append(vals[0])
        else:
            exiting.append(None)

    # Only draw exiting-group bars where an exiting group exists.
    y = np.arange(len(conditions))
    height = 0.34
    for i, r in enumerate(selected):
        entries = [(whole[i], C["navy"])]
        if exiting[i] is not None:
            entries.append((exiting[i], C["teal"]))
        for k, (v, color) in enumerate(entries):
            yy = i if len(entries) == 1 else i + (k - 0.5) * height
            hh = height * 1.25 if len(entries) == 1 else height * 0.86
            a.barh(yy, v, height=hh, color=color, zorder=3)
            if v == 0:
                a.plot([0, 0], [yy-hh*.42, yy+hh*.42], color=color, lw=2.5,
                       clip_on=False, zorder=5)
            a.annotate(f4(v), (v, yy), xytext=(4, 0), textcoords="offset points",
                       ha="left", va="center", fontsize=8.2, zorder=6)
    a.axhline(4.5, color=C["slate"], lw=0.9, ls=":", alpha=0.65)
    a.set_yticks(y)
    a.set_yticklabels([c[1] for c in conditions], fontsize=9)
    a.set_ylim(len(conditions)-0.5, -0.5)
    a.set_xlim(0, max(whole) * 1.18)
    a.grid(axis="y", visible=False)
    a.set_xlabel("Integrated Information φ_s")
    a.set_title("A. Hirschman Exit, Voice & Loyalty, n = 16", pad=12)
    a.legend(handles=legend_handles([
        ("Whole system", C["navy"]),
        ("Exiting group (enclave or one isolated leaver)", C["teal"]),
    ]), loc="upper center", bbox_to_anchor=(0.5, -0.075), ncol=2, frameon=False, fontsize=8.5)

    regimes = [
        ("direct_mobius_peer_accountability", "Direct peer accountability"),
        ("single_kpi_bottleneck_parity", "Single parity KPI bottleneck"),
        ("dual_kpi_balanced_scorecard", "Dual-KPI balanced scorecard"),
        ("single_kpi_bottleneck_majority_goodhart", "Majority KPI"),
        ("gamed_kpi_constant_saturation", "Saturated KPI"),
        ("hybrid_kpi_plus_peer_backchannel", "Hybrid KPI + peer backchannel"),
        ("control_gamed_kpi_plus_peer_backchannel", "Captured hybrid KPI\n+ peer backchannel"),
    ]
    sizes = [(6, C["teal"]), (12, C["indigo"]), (16, C["navy"])]
    # Worker dissent is chosen to avoid... use consensus, which is the main reference.
    series = []
    for n, color in sizes:
        vals = [one(gr, n=n, regime=reg, state_label="consensus")["phi_s"] for reg, _ in regimes]
        series.append((f"n = {n} ({g['mip_search'][f'n{n}']})", vals, color))
    hbars(b, [label for _, label in regimes], series,
          formatter=lambda v: "unresolved" if v is None else f4(v), fontsize=8.1)
    b.axhline(4.5, color=C["slate"], lw=0.9, ls=":", alpha=0.65)
    b.set_xlabel("Whole-System φ_s")
    b.set_title("B. Goodhart KPI Bottlenecks & Peer Backchannels", pad=12)
    b.legend(handles=legend_handles([(lab, col) for lab, _, col in series]),
             loc="upper center", bbox_to_anchor=(0.5, -0.075), ncol=3, frameon=False,
             fontsize=8.5, columnspacing=1.1, handlelength=1.4)

    direct = one(gr, n=16, regime="direct_mobius_peer_accountability", state_label="consensus")
    single = one(gr, n=16, regime="single_kpi_bottleneck_parity", state_label="consensus")
    hybrid = one(gr, n=16, regime="hybrid_kpi_plus_peer_backchannel", state_label="consensus")
    captured = [r for r in gr if r["regime"] == "control_gamed_kpi_plus_peer_backchannel"]

    def counts(regime):
        rs = [r for r in hr if r["regime"] == regime]
        return sum(r["phi_s"] > 0 for r in rs), len(rs)

    vp, vn = counts("voice_reciprocal_mobius")
    # Place legends outside the plotting areas so no data are covered.
    return finish(
        fig, "Exit, Voice & Loyalty and the Limits of KPI Proxies (IIT 4.0, 2026)",
        "fig25_hirschman_evl_and_goodhart_kpi.png",
        f"Both panels show consensus. A: reciprocal voice integrates the whole system in {vp}/{vn} evaluations across n = 6, 16, 20.\n"
        f"B, n = 16 partition score: direct peers {direct['partition_score']:.5f}; "
        f"single parity KPI {single['partition_score']:.5f}; hybrid KPI + peers {hybrid['partition_score']:.5f}. "
        f"Captured hybrid: φ_s = 0 in {sum(r['phi_s']==0 for r in captured)}/{len(captured)}.\n"
        "unresolved = specified-state tie with no recorded value; dual-KPI results at n = 12 and 16 vary by state.",
    )


def main() -> int:
    outs = [
        fig21_adaptive_rewiring(),
        fig22_spatial(),
        fig23_causal_emergence(),
        fig24_timescales(),
        fig25_institutions(),
    ]
    for p in outs:
        print(f"Wrote {p} ({p.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
