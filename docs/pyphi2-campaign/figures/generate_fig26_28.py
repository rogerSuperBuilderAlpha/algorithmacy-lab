#!/usr/bin/env python3
"""Generate Publication Figure Pack 6 (fig26..fig28) at 300 DPI.

Reads Wave 13 results/summary.json files from org_frontier/studies/.
Matches generate_fig21_25.py styling. Unresolved values and null partitions
are shown explicitly and are never converted to zero.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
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
        text_color = "white" if (1.05 / (lum + 0.05)) > ((lum + 0.05) / (0.025 + 0.05)) else "#1F2937"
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


def check_cell_fit(fig, name):
    """Report text that extends beyond, or sits too close to, its matrix cell."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    count = 0
    for ax in fig.findobj(matplotlib.axes.Axes):
        patches = [p for p in ax.patches if isinstance(p, Rectangle)]
        if not patches or ax.axison is False:
            continue
        for t in ax.texts:
            if t.get_transform() != ax.transData:
                continue
            x, y = t.get_position()
            for p in patches:
                px, py = p.get_xy()
                if px <= x <= px + p.get_width() and py <= y <= py + p.get_height():
                    pb = p.get_window_extent(renderer)
                    tb = t.get_window_extent(renderer)
                    margin = 3
                    if (tb.x0 < pb.x0 + margin or tb.x1 > pb.x1 - margin or
                            tb.y0 < pb.y0 + margin or tb.y1 > pb.y1 - margin):
                        print(f"CELL FIT {name}: {t.get_text()!r} at ({x}, {y}); "
                              f"text width {tb.width:.0f}, cell width {pb.width:.0f}")
                        count += 1
                    break
    print(f"Cell fit check {name}: {count}")


def finish(fig, title, name, note=None):
    fig.suptitle(title, fontsize=13, fontweight="bold")
    fig.get_layout_engine().set(w_pad=0.10, h_pad=0.12, wspace=0.06, hspace=0.06)
    if note:
        fig.supxlabel(note, fontsize=9, color=C["slate"])
    for ax in fig.findobj(matplotlib.axes.Axes):
        ax.set_axisbelow(True)
    check_text_overlap(fig, name)
    check_cell_fit(fig, name)
    out = OUT_DIR / name
    fig.savefig(out, facecolor="white")
    plt.close(fig)
    return out

UNRESOLVED = "#FDE8C8"
NULL_GRAY = "#E5E7EB"


def collapsed(r) -> bool:
    return r["phi_s"] is not None and r["phi_s"] <= 1e-9


def positive(r) -> bool:
    return r["phi_s"] is not None and r["phi_s"] > 1e-9


def colorbar(parent, axes, vmax, cmap, label):
    sm = plt.cm.ScalarMappable(norm=matplotlib.colors.Normalize(0, vmax), cmap=CMAPS[cmap])
    cb = parent.colorbar(sm, ax=axes, location="bottom", shrink=0.48, aspect=45,
                         pad=0.08, fraction=0.035)
    cb.set_label(label, fontsize=8.7)
    cb.ax.tick_params(labelsize=8)
    cb.outline.set_visible(False)


def value_cell(ax, x, y, r, metric, vmax, cmap="navy", suffix="", fontsize=8.5,
               highlight=None):
    v = r[metric]
    fmt = f5 if metric == "partition_score" else f4
    if r["status"] != "computed":
        cell(ax, x, y, "unresolved", color=UNRESOLVED, text_color="#92400E", fontsize=fontsize)
    elif v is None:
        cell(ax, x, y, "null", color=NULL_GRAY, text_color=C["slate"], fontsize=fontsize)
    else:
        heat(ax, x, y, v, vmax, fmt(v) + suffix, cmap=cmap, fontsize=fontsize,
             highlight=highlight)


def stacked_counts(ax, labels, entries, categories, xlabel="Evaluations"):
    y = np.arange(len(labels))
    left = np.zeros(len(labels))
    for ci, (name, color) in enumerate(categories):
        vals = np.array([e[ci] for e in entries], dtype=float)
        bars = ax.barh(y, vals, left=left, height=0.64, color=color, label=name,
                       edgecolor="white", linewidth=0.8, zorder=3)
        for yi, (v, l) in enumerate(zip(vals, left)):
            if v > 0:
                ax.text(l + v / 2, yi, f"{int(v)}", ha="center", va="center",
                        fontsize=8.5, color="white", fontweight="bold", zorder=6)
        left += vals
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8.8)
    ax.set_ylim(len(labels) - 0.5, -0.5)
    ax.set_xlim(0, max(left) * 1.04)
    ax.grid(axis="y", visible=False)
    ax.set_xlabel(xlabel)
    ax.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
    ax.tick_params(axis="y", length=0)


def fig26_veto_players() -> Path:
    d = load_summary("pyphi2_coalition_formation_and_veto_players")
    rows = d["rows"] + d["comparison_2023_rows"]
    primary = [r for r in rows if r["variant"] == "primary"]
    states = [s["state_label"] for s in d["states"]]

    fig = plt.figure(figsize=(14.4, 12.0), layout="constrained")
    upper, lower = fig.subfigures(2, 1, hspace=0.035, height_ratios=[1, 1.15])
    a, b = upper.subplots(1, 2, width_ratios=[1.08, 1])

    families = [
        ("No-veto Möbius (v = 0)", ["baseline"]),
        ("Unilateral veto, v = 1", ["unilateral_v1"]),
        ("Unilateral veto, v = 2", ["unilateral_v2"]),
        ("Unilateral veto, v = 3", ["unilateral_v3"]),
        ("Suspensive veto, v = 1", ["suspensive_v1"]),
        ("Suspensive veto, v = 2", ["suspensive_v2"]),
        ("Suspensive veto, v = 3", ["suspensive_v3"]),
        ("Parity-coupled coalitions", ["coalition_parity"]),
    ]
    entries = []
    for _, conds in families:
        rs = [r for r in primary if r["condition"] in conds]
        entries.append([
            sum(positive(r) for r in rs),
            sum(collapsed(r) and not r["veto_triggered"] for r in rs),
            sum(collapsed(r) and r["veto_triggered"] for r in rs),
        ])
    uni = [r for r in primary if r["condition"].startswith("unilateral_")]
    susp = [r for r in primary if r["condition"].startswith("suspensive_")]
    coal = [r for r in primary if r["condition"] == "coalition_parity"]
    uni_unused = [r for r in uni if not r["veto_triggered"]]
    stacked_counts(a, [x[0] for x in families], entries, [
        ("Positive whole-system φ_s", C["teal"]),
        ("φ_s = 0, veto not triggered", C["crimson"]),
        ("φ_s = 0, veto triggered", C["slate"]),
    ])
    a.set_title(
        f"A. Outcomes: {sum(collapsed(r) for r in uni)}/{len(uni)} Unilateral Vetoes Collapse",
        pad=10,
    )
    a.legend(loc="upper center", bbox_to_anchor=(0.46, -0.12), ncol=2,
             frameon=False, fontsize=8.6)

    def get(n, cond, state, formalism=None):
        return one(rows, n=n, condition=cond, state_label=state,
                   formalism=formalism or d["formalism"])

    # Consensus at n = 20: no veto is triggered in this state.
    assert all(not r["veto_triggered"] for r in primary if r["state_label"] == "consensus")
    groups = [
        ("v = 0\nNo veto", get(20, "baseline", "consensus"), None),
        ("v = 1", get(20, "suspensive_v1", "consensus"), get(20, "unilateral_v1", "consensus")),
        ("v = 2", get(20, "suspensive_v2", "consensus"), get(20, "unilateral_v2", "consensus")),
        ("v = 3", get(20, "suspensive_v3", "consensus"), get(20, "unilateral_v3", "consensus")),
        ("Parity-coupled\ncoalitions", get(20, "coalition_parity", "consensus"), None),
    ]
    for i, (_, good, bad) in enumerate(groups):
        color = C["navy"] if i == 0 else (C["purple"] if i == 4 else C["teal"])
        v = good["phi_s"]
        p = i - 0.18 if bad is not None else i
        b.bar(p, v, width=0.34 if bad is not None else 0.50, color=color, zorder=3)
        b.annotate(f"{f4(v)}\n({f5(good['partition_score'])})", (p, v), xytext=(0, 5),
                   textcoords="offset points", ha="center", va="bottom",
                   fontsize=8.2, linespacing=1.3, zorder=6)
        if bad is not None:
            q = i + 0.18
            z = bad["phi_s"]
            b.bar(q, z, width=0.34, color=C["crimson"], zorder=3)
            if z == 0:
                b.plot([q - 0.17, q + 0.17], [0, 0], color=C["crimson"], lw=3,
                       clip_on=False, zorder=5)
            b.annotate(f4(z), (q, z), xytext=(0, 5), textcoords="offset points",
                       ha="center", va="bottom", fontsize=8.2, color=C["crimson"], zorder=6)
    b.axvspan(3.5, 4.5, color=C["purple"], alpha=0.05, lw=0)
    b.set_xlim(-0.5, 4.5)
    b.set_xticks(range(5))
    b.set_xticklabels([g[0] for g in groups], fontsize=9)
    b.set_ylim(0, max(g[1]["phi_s"] for g in groups) * 1.45)
    b.set_ylabel("Whole-System φ_s")
    
    b.grid(axis="x", visible=False)
    b.set_title("B. Veto Ladder at Consensus, n = 20 (UPPER_BOUND)", pad=10)
    box(b, 0.02, 0.97,
        f"No veto is active in this state. Unilateral vetoes also collapsed\n"
        f"{sum(collapsed(r) for r in uni_unused)}/{len(uni_unused)} evaluations in which the veto was unused.\n"
        "Numbers in parentheses are partition scores.",
        color=C["navy"], fontsize=8.4)
    b.legend(handles=legend_handles([
        ("No-veto Möbius", C["navy"]),
        ("Suspensive co-signed veto", C["teal"]),
        ("Unilateral veto", C["crimson"]),
        ("Parity-coupled coalitions", C["purple"]),
    ]), loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=2, frameon=False, fontsize=8.6)

    axes = list(lower.subplots(1, 3))
    conds = [x[1][0] for x in families]
    labels = [x[0] for x in families]
    primary26 = [r for r in d["rows"] if r["variant"] == "primary"]
    vmax = max(r["phi_s"] for r in primary26 if r["phi_s"] is not None)
    state_desc = {
        "consensus": "Consensus\nd = 0",
        "veto_active": "Unit 0\nd = 1",
        "peer_dissent": "Unit 1\nd = 1",
        "paired_veto_cosigner": "Units\n0, n−1",
        "paired_peers": "Units\n1, n−1",
    }
    for j, (ax, n) in enumerate(zip(axes, (6, 16, 20))):
        for yi, cond in enumerate(conds):
            for xi, st in enumerate(states):
                r = get(n, cond, st)
                value_cell(ax, xi, yi, r, "phi_s", vmax, "navy",
                           suffix="\ntriggered" if r["veto_triggered"] else "",
                           fontsize=8.3,
                           highlight=C["purple"] if cond == "coalition_parity" else None)
        matrix(ax, [state_desc[s] for s in states], labels, show_y=j == 0, fontsize=8.1)
        ax.set_title(f"{chr(67+j)}. φ_s, n = {n} ({d['mip_search'][f'n{n}']})", pad=10)
    colorbar(lower, axes, vmax, "navy", "Whole-System φ_s (IIT 4.0, 2026)")

    susp_trig = [r for r in susp if r["veto_triggered"]]
    agreement = sum(
        positive(r) == positive(one(d["rows"], n=r["n"], condition=r["condition"],
                                    state_label=r["state_label"]))
        for r in d["comparison_2023_rows"]
    )
    c20 = [r for r in d["rows"] if r["n"] == 20 and r["condition"] == "coalition_parity"]
    sizes20 = sorted(set(r["complex_size"] for r in c20))
    controls = [r for r in rows if r["variant"] == "control"]
    agree_ctrl = [r for r in controls if r["condition"] == "coalition_agreement"]
    unbridged = [r for r in controls if r["condition"] == "coalition_unbridged"]

    return finish(
        fig, "Tsebelis Veto Players, Suspensive Vetoes & Parity-Coupled Coalitions (IIT 4.0)",
        "fig26_tsebelis_veto_players_gridlock.png",
        f"A includes both IIT versions at n = 6 and IIT 4.0 (2026) at n = 16, 20; the two versions agree on zero versus positive φ_s in "
        f"{agreement}/{len(d['comparison_2023_rows'])} matched comparisons.\n"
        f"Suspensive vetoes: positive in {sum(positive(r) for r in susp)}/{len(susp)}; "
        f"{sum(collapsed(r) for r in susp_trig)}/{len(susp_trig)} triggered suspensive vetoes collapsed the whole system. "
        f"Parity-coupled coalitions: positive in {sum(positive(r) for r in coal)}/{len(coal)} (purple outline).\n"
        f"At n = 20, the strongest tested coalition complex contains {', '.join(str(s) for s in sizes20)} of 20 units. "
        f"Coalition controls at n = 6: agreement boundary {sum(collapsed(r) for r in agree_ctrl)}/{len(agree_ctrl)} zero; "
        f"unbridged {sum(collapsed(r) for r in unbridged)}/{len(unbridged)} zero.\n"
        "State columns name the dissenting units (the two paired columns have d = 2). 'triggered' marks an active veto in that state.",
    )


def fig27_reputation() -> Path:
    d = load_summary("pyphi2_reputation_and_shaming_feedback_loops")
    rows = d["rows"] + d["comparison_2023_rows"]
    states = list(d["states"])
    state_names = {
        "consensus": "Consensus\n(d = 0)",
        "target_dissent": "Target dissent\n(d = 1)",
        "observer_dissent": "Observer dissent\n(d = 1)",
        "paired_dissent": "Paired dissent\n(d = 2)",
    }
    ledger = {}
    for st in d["structure"]:
        ledger[(st["n"], st["regime"], st["variant"])] = st

    def get(n, reg, var, state, formalism=None):
        return one(rows, n=n, regime=reg, variant=var, state_label=state,
                   formalism=formalism or d["formalism"])

    def ledger_in(r):
        st = ledger[(r["n"], r["regime"], r["variant"])]
        return any(u in (r["maximal_complex_units"] or []) for u in st["ledger_units"])

    def rate(reg, var):
        st = ledger[(6, reg, var)]
        return st["rates"][st["ledger_units"][0]]

    fast = ("reputation_ledger_fast_forgiveness", "parity")
    slow = ("reputation_ledger_permanent_scar", "slow_inertia")
    lock = ("reputation_ledger_permanent_scar", "majority_lockout")

    comp = d["reply_comparisons"]
    one_excluded = sum(r["oneway_target_ejected"] for r in comp)
    restored = sum(bool(r["reply_restores_unity"]) for r in comp)

    categories = {
        "unified": ("All units unified", tint(C["teal"], 0.25), "#1F2937"),
        "partial": ("Partial complex; target or ledger included", tint(C["purple"], 0.18), "#1F2937"),
        "excluded": ("Target or ledger excluded", tint(C["crimson"], 0.15), "#1F2937"),
        "unresolved": ("Unresolved state tie", UNRESOLVED, "#92400E"),
    }

    fig = plt.figure(figsize=(14.4, 15.0), layout="constrained")
    upper, middle, lower = fig.subfigures(3, 1, hspace=0.035, height_ratios=[0.70, 1.85, 1.10])

    # A and B summarize matched reply comparisons and primary ledger evaluations.
    a, b = upper.subplots(1, 2)
    shaming = [
        ("One-way shaming: parity", "oneway_shaming_pileon", "parity"),
        ("One-way shaming: majority", "oneway_shaming_pileon", "majority"),
        ("Right of reply: parity", "reciprocal_right_of_reply", "parity"),
        ("Right of reply: majority", "reciprocal_right_of_reply", "majority"),
    ]
    ledgers = [
        ("Direct peer trust (no ledger)", "direct_peer_trust_mobius", "parity"),
        (f"Fast forgiveness (r = {rate(*fast):.1f})", *fast),
        (f"Permanent scar (r = {rate(*slow):.2f})", *slow),
        (f"Majority lockout (r = {rate(*lock):.1f})", *lock),
    ]

    def classify(r, is_ledger):
        if r["status"] != "computed" or r["maximal_complex_units"] is None:
            return "unresolved", "unresolved"
        cx = r["maximal_complex_units"]
        if r["unified"]:
            return "unified", "unified"
        if is_ledger and ledger[(r["n"], r["regime"], r["variant"])]["ledger_units"]:
            if not ledger_in(r):
                return "excluded", "excluded"
            return "partial", "partial"
        if r["target_integrated_with_others"]:
            return "partial", "partial"
        return "excluded", "excluded"

    def select(rr, reg, var):
        return [r for r in rr if r["regime"] == reg and r["variant"] == var]

    for ax, defs, rr, is_ledger in (
        (a, shaming, rows, False),
        (b, ledgers, d["rows"], True),
    ):
        entries = []
        for _, reg, var in defs:
            rs = select(rr, reg, var)
            cl = [classify(r, is_ledger)[0] for r in rs]
            entries.append([cl.count(k) for k in categories])
        stacked_counts(ax, [z[0] for z in defs], entries, [
            (categories["unified"][0], C["teal"]),
            (categories["partial"][0], C["purple"]),
            (categories["excluded"][0], C["crimson"]),
            (categories["unresolved"][0], "#A16207"),
        ], xlabel="Evaluations by Complex Membership")

    a.set_title(
        f"A. Shaming Excludes Target {one_excluded}/{len(comp)}; Reply Unifies {restored}/{len(comp)}",
        fontsize=11, pad=10,
    )
    slow_rows = select(d["rows"], *slow)
    slow_out = sum(not ledger_in(r) for r in slow_rows if r["maximal_complex_units"] is not None)
    fast_rows = select(d["rows"], *fast)
    b.set_title(
        f"B. Fast Ledger Unifies {sum(bool(r['unified']) for r in fast_rows)}/{len(fast_rows)}; "
        f"Slow Ledger Out {slow_out}/{len(slow_rows)}",
        fontsize=11, pad=10,
    )
    upper.legend(handles=legend_handles([
        (categories["unified"][0], C["teal"]),
        (categories["partial"][0], C["purple"]),
        (categories["excluded"][0], C["crimson"]),
        (categories["unresolved"][0], "#A16207"),
    ]), loc="outside lower center", ncol=4, frameon=False, fontsize=8.7)

    def draw_group(sub, defs, groups, letter, title, is_ledger):
        grid_rows = 2 if len(groups) == 4 else 1
        axes = list(sub.subplots(grid_rows, len(groups) // grid_rows).flat)
        for j, (ax, (n, fo)) in enumerate(zip(axes, groups)):
            for yi, (_, reg, var) in enumerate(defs):
                for xi, state in enumerate(states):
                    r = get(n, reg, var, state, fo)
                    key, status = classify(r, is_ledger)
                    _, bg, fg = categories[key]
                    if key == "unresolved":
                        txt = "unresolved\nstate tie"
                    else:
                        size = len(r['maximal_complex_units'])
                        txt = f"{f4(r['phi_s'])}\n{status}\n{size}/{n}"
                    cell(ax, xi, yi, txt, color=bg, text_color=fg, fontsize=8.8)
            short_names = {
                "consensus": "Consensus\n(d = 0)",
                "target_dissent": "Target\ndissent",
                "observer_dissent": "Observer\ndissent",
                "paired_dissent": "Paired\ndissent",
            }
            names_here = short_names if is_ledger else state_names
            matrix(ax, [names_here[s] for s in states], [z[0] for z in defs],
                   show_y=(j % (len(groups) // grid_rows) == 0), fontsize=8.7)
            suffix = fo[-4:]
            ax.set_title(
                (f"{letter}. " if j == 0 else "") + f"n = {n}, IIT {suffix} ({d['mip_search'][f'n{n}']})",
                fontsize=10.5, pad=10,
            )
        sub.suptitle(title, fontsize=11.5, fontweight="bold")
        return axes

    draw_group(
        middle, shaming,
        [(6, "IIT_4_0_2026"), (12, "IIT_4_0_2026"), (16, "IIT_4_0_2026"), (6, "IIT_4_0_2023")],
        "C", "C. One-Way Shaming & the Right of Reply", False,
    )
    draw_group(
        lower, ledgers,
        [(6, "IIT_4_0_2026"), (12, "IIT_4_0_2026"), (16, "IIT_4_0_2026")],
        "D", "D. Reputation Ledgers: Fast Forgiveness & Permanent Scars", True,
    )
    # The subfigure titles already carry the panel letters.
    for sub, letter in ((middle, "C. "), (lower, "D. ")):
        for ax in sub.axes:
            t = ax.get_title()
            if t.startswith(letter):
                ax.set_title(t[len(letter):], fontsize=10.5, pad=10)

    parity = select(rows, "reciprocal_right_of_reply", "parity")
    majority = select(rows, "reciprocal_right_of_reply", "majority")
    ones = [r for r in rows if r["regime"] == "oneway_shaming_pileon"]

    return finish(
        fig, "Algorithmic Reputation, One-Way Shaming & the Right of Reply (IIT 4.0)",
        "fig27_reputation_shaming_and_right_of_reply.png",
        f"A, C: both IIT versions at n = 6 and IIT 4.0 (2026) at n = 12, 16. "
        f"One-way shaming gives whole-system φ_s = 0 in {sum(collapsed(r) for r in ones)}/{len(ones)} evaluations.\n"
        f"Right of reply unifies all units in {sum(bool(r['unified']) for r in parity)}/{len(parity)} parity evaluations and "
        f"{sum(bool(r['unified']) for r in majority)}/{len(majority)} majority evaluations. "
        f"B, D: IIT 4.0 (2026); r is the ledger update rate.\n"
        "C and D: each cell lists whole-system φ_s, membership status, and the number of units in the strongest complex. "
        "The shaming target is unit 0.\n"
        "C: a target is excluded when it shares the strongest complex with no other unit. D: a ledger is excluded when it is absent from the strongest complex. "
        "n = 12 and 16 use restricted candidates.",
    )


def fig28_ostrom() -> Path:
    d = load_summary("pyphi2_ostrom_polycentric_commons_governance")
    all_rows = d["rows"]
    rows = [r for r in all_rows if r["formalism"] == d["formalism"]]
    states = [
        ("consensus", "Consensus\n(d = 0)"),
        ("single_dissenter", "Single\ndissenter"),
        ("two_dissenters_same_commons", "Two units\nsame group"),
        ("two_dissenters_different_commons", "Two units\ntwo groups"),
    ]
    regimes = [
        ("privatized_atomism", "Privatized atomism"),
        ("centralized_leviathan", "Centralized Leviathan"),
        ("polycentric_unaccountable_federation", "Unaccountable federation"),
        ("monocentric_mobius", "Monocentric Möbius"),
        ("polycentric_nested_b1", "Ostrom polycentric: 1 bridge"),
        ("polycentric_nested_b2", "Ostrom polycentric: 2 bridges"),
    ]
    sizes = (8, 16, 20)

    def get(n, reg, state):
        return one(rows, n=n, regime=reg, state_label=state)

    def struct(n, reg):
        return one(d["structure"], n=n, regime=reg)

    fig = plt.figure(figsize=(14.4, 15.2), layout="constrained")
    upper, middle, lower = fig.subfigures(3, 1, hspace=0.035, height_ratios=[1, 1, 0.94])

    controls = ["privatized_atomism", "centralized_leviathan", "polycentric_unaccountable_federation"]
    ctrl = [r for r in all_rows if r["regime"] in controls]

    for mi, (sub, metric, cmap, label) in enumerate((
        (upper, "phi_s", "navy", "Whole-System φ_s"),
        (middle, "partition_score", "teal", "Partition Score"),
    )):
        axes = list(sub.subplots(1, 3))
        vmax = max(r[metric] for r in rows if r[metric] is not None)
        for j, (ax, n) in enumerate(zip(axes, sizes)):
            for yi, (reg, _) in enumerate(regimes):
                for xi, (state, _) in enumerate(states):
                    r = get(n, reg, state)
                    highlight = None
                    if n == 16 and reg == "polycentric_nested_b2":
                        highlight = C["crimson"]
                    elif n == 20 and reg == "polycentric_nested_b2":
                        highlight = C["emerald"]
                    value_cell(ax, xi, yi, r, metric, vmax, cmap, fontsize=8.5,
                               highlight=highlight)
                    matrix(ax, [s[1] for s in states], [name for _, name in regimes],
                   show_y=j == 0, fontsize=8.2)
            ax.set_title(f"{chr(65+mi)}. {label}, n = {n} ({d['mip_search'][f'n{n}']})",
                         fontsize=10.8, pad=10)
        colorbar(sub, axes, vmax, cmap, label)

    connected = ["monocentric_mobius", "polycentric_nested_b1", "polycentric_nested_b2"]
    names = {
        "monocentric_mobius": "Monocentric Möbius",
        "polycentric_nested_b1": "Ostrom: 1 bridge",
        "polycentric_nested_b2": "Ostrom: 2 bridges",
    }
    colors = {
        "monocentric_mobius": C["navy"],
        "polycentric_nested_b1": C["purple"],
        "polycentric_nested_b2": C["teal"],
    }
    c, e = lower.subplots(1, 2, width_ratios=[1.15, 1])

    x = np.arange(len(sizes))
    width = 0.26
    for i, reg in enumerate(connected):
        pos = x + (i - 1) * width
        ranks = [struct(n, reg)["parity_gf2_rank"] for n in sizes]
        vals = [rank / n for rank, n in zip(ranks, sizes)]
        for p, n, rank, v in zip(pos, sizes, ranks, vals):
            col = colors[reg]
            bar = c.bar(p, v, width=width * 0.87, color=col, zorder=3)
            if n == 16 and reg == "polycentric_nested_b2":
                bar[0].set_hatch("///")
                bar[0].set_edgecolor("white")
            c.annotate(f"{rank}/{n}", (p, v), xytext=(0, 4), textcoords="offset points",
                       ha="center", va="bottom", fontsize=8.5,
                       color=C["crimson"] if rank < n else "#1F2937",
                       fontweight="bold" if rank < n else "normal", zorder=6)
    c.set_xticks(x)
    c.set_xticklabels([
        f"n = {n}\n{len(struct(n, 'monocentric_mobius')['commons'])} commons × "
        f"{len(struct(n, 'monocentric_mobius')['commons'][0])} units"
        for n in sizes
    ], fontsize=9)
    c.set_xlim(-0.5, len(sizes) - 0.5)
    c.set_ylim(0, 1.43)
    c.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    c.set_ylabel("Fraction of Full Rank over GF(2)")
    c.grid(axis="x", visible=False)
    r16 = struct(16, "polycentric_nested_b2")["parity_gf2_rank"]
    c.set_title(f"C. Parity Rank: Two Bridges at n = 16 Drop to {r16}/16", fontsize=11, pad=10)
    c.legend(handles=legend_handles([(names[r], colors[r]) for r in connected]),
             loc="upper center", ncol=3, frameon=False, fontsize=8.5)

    # Compare the monocentric and two-bridge designs at n = 20 under dissent.
    dissent = [s for s, _ in states if s != "consensus"]
    pair = ["monocentric_mobius", "polycentric_nested_b2"]
    for reg in pair:
        for metric in ("phi_s", "partition_score"):
            assert len(set(get(20, reg, s)[metric] for s in dissent)) == 1
    labels = ["Whole-System φ_s", "Partition Score"]
    metrics = ["phi_s", "partition_score"]
    # Normalize each metric to monocentric Möbius so both appear on one axis.
    for i, reg in enumerate(pair):
        for k, metric in enumerate(metrics):
            val = get(20, reg, dissent[0])[metric]
            base = get(20, "monocentric_mobius", dissent[0])[metric]
            p = k + (i - 0.5) * 0.32
            ratio = val / base
            e.bar(p, ratio, width=0.28, color=colors[reg], zorder=3)
            txt = f4(val) if metric == "phi_s" else f5(val)
            e.annotate(txt, (p, ratio), xytext=(0, 4), textcoords="offset points",
                       ha="center", va="bottom", fontsize=8.6, zorder=6)
        e.set_xticks([0, 1])
    e.set_xticklabels(labels, fontsize=9.5)
    e.set_xlim(-0.55, 1.55)
    maxratio = max(
        get(20, reg, dissent[0])[m] / get(20, "monocentric_mobius", dissent[0])[m]
        for reg in pair for m in metrics
    )
    e.set_ylim(0, maxratio * 1.43)
    e.set_ylabel("Value Relative to Monocentric Möbius")
    e.grid(axis="x", visible=False)
    e.set_title("D. Two-Bridge Polycentric Commons at n = 20", fontsize=11, pad=10)
    e.legend(handles=legend_handles([(
        f"{names[r]} ({struct(20, r)['directed_edges_excluding_self']} edges)", colors[r]
    ) for r in pair]), loc="upper center", ncol=2, frameon=False, fontsize=8.5)

    fed_parts = []
    for n in sizes:
        vals = sorted(set(
            x["phi_s"] for r in rows
            if r["n"] == n and r["regime"] == "polycentric_unaccountable_federation"
            for x in r["subsystems"] if x["candidate"].startswith("commons_")
        ))
        fed_parts.append(f"{' / '.join(f4(v) for v in vals)} (n = {n})")

    return finish(
        fig, "Ostrom's Polycentric Commons, Atomism & Centralized Governance (IIT 4.0, 2026)",
        "fig28_ostrom_polycentric_commons_governance.png",
        f"Atomism, Leviathan and unaccountable federation: whole-system φ_s = 0 in {sum(collapsed(r) for r in ctrl)}/{len(ctrl)} "
        "evaluations across both IIT versions and all three sizes.\n"
        f"Unaccountable federation retains local commons integration: {', '.join(fed_parts)}. "
        "Each bridge is a reciprocal connection between neighboring commons.\n"
        "A, B: red outlines mark two bridges at n = 16 (deficient parity rank); green outlines mark two bridges at n = 20. "
        "Orange: unresolved state tie. Gray (null): no partition returned.\n"
        "A, B: columns are consensus (d = 0), a single dissenter (d = 1), and two dissenters (d = 2) in the same commons or in two different commons. "
        "C: red labels mark deficient rank.\n"
        "D: labels give recorded values, identical across all three dissent states; bars divide each value by the monocentric Möbius value.",
    )


def main() -> int:
    outs = [
        fig26_veto_players(),
        fig27_reputation(),
        fig28_ostrom(),
    ]
    for p in outs:
        print(f"Wrote {p} ({p.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
