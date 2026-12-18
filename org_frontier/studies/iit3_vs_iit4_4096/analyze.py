"""O05 backlog: IIT 3.0 (PyPhi 1.2.0) vs IIT 4.0 (PyPhi b78d0e342) across all 4,096 three-node wiring forms.

Compares both whole-system Φ verdicts and major-complex verdicts across the full 4,096-form family
(112 symmetry orbits under S_3 x Z_2^3) and the 256-form strict-mediation slice (40 all-links-live forms).

Reads committed results/iit3_results.json (produced by run_iit3.py under PyPhi 1.2.0) and recomputes
the IIT 4.0 side live using the repo's pinned PyPhi.

Run from repo root:
    PYPHI_WELCOME_OFF=true PYTHONPATH=. python org_frontier/studies/iit3_vs_iit4_4096/analyze.py --quick
    PYPHI_WELCOME_OFF=true PYTHONPATH=. python org_frontier/studies/iit3_vs_iit4_4096/analyze.py --full --write --jobs 2
"""
import argparse
import csv
import itertools
import json
import os
import sys
import time
import warnings
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
warnings.filterwarnings("ignore")

import numpy as np
import pyphi
from pyphi import new_big_phi
from scipy.stats import spearmanr

from org_frontier.studies.three_node_orbits.run import (
    INS,
    node_type,
    orbits as compute_orbits,
    reads_edges,
    strongly_connected,
    tables,
    ev,
)

HERE = Path(__file__).resolve().parent
EPS = 1e-9


def strict_mediation_codes():
    ones = [(o0, o1) for o0 in (0, 1) for o1 in (0, 1)]
    out = {}
    for iw, tw in enumerate(ones):
        mw = sum(tw[a] << (a | (b << 1)) for a in (0, 1) for b in (0, 1))
        for ic, tc in enumerate(ones):
            mc = sum(tc[b] << (a | (b << 1)) for a in (0, 1) for b in (0, 1))
            for is_ in range(16):
                code = mw | (is_ << 4) | (mc << 8)
                out[code] = f"W{iw}_S{is_}_C{ic}"
    return out


def tpm_cm(code):
    t = tables(code)
    tpm = np.zeros((8, 3))
    for s in range(8):
        x = [(s >> i) & 1 for i in range(3)]
        for j in range(3):
            tpm[s, j] = ev(t[j], x[INS[j][0]], x[INS[j][1]])
    cm = np.zeros((3, 3), dtype=int)
    for j in range(3):
        for k in range(2):
            i = INS[j][k]
            for s in range(8):
                x = [(s >> b) & 1 for b in range(3)]
                fl = list(x)
                fl[i] ^= 1
                if ev(t[j], x[INS[j][0]], x[INS[j][1]]) != ev(t[j], fl[INS[j][0]], fl[INS[j][1]]):
                    cm[i, j] = 1
                    break
    return tpm, cm


def eval_iit4_code(code):
    tpm, cm = tpm_cm(code)
    net = pyphi.Network(tpm, cm=cm)
    reach = sorted({int(sum(int(tpm[s, j]) << j for j in range(3))) for s in range(8)})
    whole_max = 0.0
    whole_best_state = ""
    mc_max_phi = 0.0
    mc_strict_whole = False
    mc_weak_whole = False
    mc_max_size = 0
    mc_sizes_seen = set()
    mc_ties = 0
    neg_phi_count = 0

    for idx in reach:
        st = tuple((idx >> i) & 1 for i in range(3))
        st_str = "".join(map(str, st))
        whole_sia = new_big_phi.sia(pyphi.Subsystem(net, st, (0, 1, 2)))
        whole_phi = float(whole_sia.phi)
        if whole_phi < -EPS:
            neg_phi_count += 1
        if whole_phi > whole_max:
            whole_max = whole_phi
            whole_best_state = st_str

        # Evaluate all reachable nonempty subsets via all_complexes
        cx_map = {}
        for s_sia in new_big_phi.all_complexes(net, st):
            p = float(s_sia.phi)
            if p < -EPS:
                neg_phi_count += 1
            if p > EPS:
                cx_map[tuple(s_sia.node_indices)] = p

        if cx_map:
            top = max(cx_map.values())
            winners = sorted([k for k, v in cx_map.items() if abs(v - top) <= EPS], key=lambda k: (len(k), k))
            if len(winners) > 1:
                mc_ties += 1
            if top > mc_max_phi:
                mc_max_phi = top
            for w in winners:
                mc_sizes_seen.add(len(w))
                if len(w) > mc_max_size:
                    mc_max_size = len(w)
            if (0, 1, 2) in winners and top > EPS:
                mc_weak_whole = True
                if len(winners) == 1:
                    mc_strict_whole = True
        else:
            mc_sizes_seen.add(0)

    return {
        "code": code,
        "whole_max_phi": round(whole_max, 6),
        "whole_triadic": whole_max > EPS,
        "whole_best_state": whole_best_state,
        "mc_max_phi": round(mc_max_phi, 6),
        "mc_strict_whole": mc_strict_whole,
        "mc_weak_whole": mc_weak_whole,
        "mc_max_size": mc_max_size,
        "mc_sizes_seen": sorted(mc_sizes_seen),
        "mc_tied_states": mc_ties,
        "n_reach": len(reach),
        "neg_phi_count": neg_phi_count,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true", help="Recompute IIT 4.0 on all 112 orbit reps + 256 strict-mediation forms")
    ap.add_argument("--full", action="store_true", help="Recompute IIT 4.0 on all 4,096 forms directly")
    ap.add_argument("--write", action="store_true", help="Write results/results.json, orbits_table.csv, analyze_output.txt")
    ap.add_argument("--jobs", type=int, default=2)
    args = ap.parse_args()
    if not args.quick and not args.full:
        args.quick = True

    t0 = time.time()
    orbs, orb_of = compute_orbits()
    sm = strict_mediation_codes()

    with open(HERE / "results" / "iit3_results.json") as fh:
        iit3_data = json.load(fh)

    # Load baseline controls from earlier studies
    pop_path = ROOT / "org_frontier" / "corpus" / "results" / "population.csv"
    pop_csv = {r["label"]: r for r in csv.DictReader(open(pop_path))}
    v3_path = ROOT / "org_frontier" / "studies" / "iit3_vs_iit4_verdict" / "results" / "iit3_phi.csv"
    v3_csv = {r["label"]: r for r in csv.DictReader(open(v3_path))}

    if args.full:
        codes = list(range(4096))
    else:
        code_set = {o[0] for o in orbs}
        code_set.update(sm.keys())
        codes = sorted(code_set)

    if args.jobs <= 1:
        iit4_rows = [eval_iit4_code(c) for c in codes]
    else:
        with Pool(processes=args.jobs) as pool:
            iit4_rows = list(pool.map(eval_iit4_code, codes, chunksize=16))

    by4 = {r["code"]: r for r in iit4_rows}

    # Check IIT 4.0 orbit invariance across evaluated members
    orb4_mismatches = []
    for oid, o in enumerate(orbs):
        evald = [by4[c] for c in o if c in by4]
        ref = evald[0]
        for r in evald[1:]:
            if (abs(r["whole_max_phi"] - ref["whole_max_phi"]) > 1e-6 or
                r["whole_triadic"] != ref["whole_triadic"] or
                r["mc_strict_whole"] != ref["mc_strict_whole"] or
                r["mc_weak_whole"] != ref["mc_weak_whole"] or
                r["mc_sizes_seen"] != ref["mc_sizes_seen"]):
                orb4_mismatches.append((oid, ref["code"], r["code"]))

    # Build orbit-level comparison table (112 orbits summing to 4,096 forms)
    orbit_rows = []
    for oid, o in enumerate(orbs):
        rep = o[0]
        sz = len(o)
        r3 = iit3_data["orbits"][str(oid)]
        r4 = by4[rep]
        sc = strongly_connected(rep)
        t = tables(rep)
        ntypes = tuple(sorted(node_type(m) for m in t))
        n_edges = len(reads_edges(rep))
        orbit_rows.append({
            "orbit_id": oid,
            "rep_code": rep,
            "size": sz,
            "strongly_connected": sc,
            "n_edges": n_edges,
            "node_types": "+".join(ntypes),
            "iit3_whole_phi": r3["whole_max_phi"],
            "iit3_whole_triadic": r3["whole_triadic"],
            "iit4_whole_phi": r4["whole_max_phi"],
            "iit4_whole_triadic": r4["whole_triadic"],
            "iit3_mc_phi": r3["mc_max_phi"],
            "iit3_mc_strict_whole": r3["mc_strict_whole"],
            "iit3_mc_weak_whole": r3["mc_weak_whole"],
            "iit3_mc_max_size": r3["mc_max_size"],
            "iit3_mc_sizes": r3["mc_sizes_seen"],
            "iit4_mc_phi": r4["mc_max_phi"],
            "iit4_mc_strict_whole": r4["mc_strict_whole"],
            "iit4_mc_weak_whole": r4["mc_weak_whole"],
            "iit4_mc_max_size": r4["mc_max_size"],
            "iit4_mc_sizes": r4["mc_sizes_seen"],
        })

    # Controls
    n_total = sum(r["size"] for r in orbit_rows)
    assert n_total == 4096
    t4_4096 = sum(r["size"] for r in orbit_rows if r["iit4_whole_triadic"])
    t4_orbits = sum(1 for r in orbit_rows if r["iit4_whole_triadic"])
    sm_t4 = sum(1 for c in sm if by4[c]["whole_triadic"])
    sm_pop_match = all(
        ("triadic" if by4[c]["whole_triadic"] else "dyadic") == pop_csv[lbl]["structure"]
        for c, lbl in sm.items()
    )
    c1 = (t4_4096 == 2288 and t4_orbits == 61 and sm_t4 == 24 and sm_pop_match)

    sm_t3 = sum(1 for lbl, r in iit3_data["strict_mediation"].items() if r["whole_triadic"])
    sm_v3_max_diff = max(
        abs(iit3_data["strict_mediation"][lbl]["whole_max_phi"] - float(v3_csv[lbl]["iit3_max_phi"]))
        for lbl in sm.values()
    )
    c2 = (sm_t3 == 40 and sm_v3_max_diff <= 1e-6)

    c3 = (len(iit3_data["orbit_mismatches"]) == 0 and len(orb4_mismatches) == 0)

    # Whole-system 2x2 across 4,096
    w_both = sum(r["size"] for r in orbit_rows if r["iit3_whole_triadic"] and r["iit4_whole_triadic"])
    w_only3 = sum(r["size"] for r in orbit_rows if r["iit3_whole_triadic"] and not r["iit4_whole_triadic"])
    w_only4 = sum(r["size"] for r in orbit_rows if not r["iit3_whole_triadic"] and r["iit4_whole_triadic"])
    w_neither = sum(r["size"] for r in orbit_rows if not r["iit3_whole_triadic"] and not r["iit4_whole_triadic"])
    w_agree = w_both + w_neither
    w_rate = w_agree / 4096.0
    t3_4096 = w_both + w_only3
    t3_orbits = sum(1 for r in orbit_rows if r["iit3_whole_triadic"])

    h1 = w_rate >= 0.90
    h2 = (w_only4 == 0)

    # H3: strong connectivity vs IIT 3.0 whole-system triadic
    sc_total = sum(r["size"] for r in orbit_rows if r["strongly_connected"])
    sc_3_yes = sum(r["size"] for r in orbit_rows if r["strongly_connected"] and r["iit3_whole_triadic"])
    sc_3_no = sum(r["size"] for r in orbit_rows if r["strongly_connected"] and not r["iit3_whole_triadic"])
    nsc_3_yes = sum(r["size"] for r in orbit_rows if not r["strongly_connected"] and r["iit3_whole_triadic"])
    h3 = (sc_3_no == 0 and nsc_3_yes == 0)

    # H4: Spearman rho among both-triadic forms (expanded by orbit multiplicity across all 4,096)
    p3_both, p4_both = [], []
    for r in orbit_rows:
        if r["iit3_whole_triadic"] and r["iit4_whole_triadic"]:
            p3_both.extend([r["iit3_whole_phi"]] * r["size"])
            p4_both.extend([r["iit4_whole_phi"]] * r["size"])
    rho_whole = float(spearmanr(p3_both, p4_both)[0]) if len(p3_both) >= 5 else float("nan")
    h4 = rho_whole >= 0.5

    # H5: Major complex on the 40 all-links-live strict-mediation forms
    all_live_sm = [c for c in sorted(sm.keys()) if strongly_connected(c)]
    assert len(all_live_sm) == 40
    sm40_w_both = sm40_w_only3 = sm40_w_only4 = sm40_w_neither = 0
    sm40_s_both = sm40_s_only3 = sm40_s_only4 = sm40_s_neither = 0
    for c in all_live_sm:
        lbl = sm[c]
        r3 = iit3_data["strict_mediation"][lbl]
        r4 = by4[c]
        # Weak whole-system major complex
        if r3["mc_weak_whole"] and r4["mc_weak_whole"]:
            sm40_w_both += 1
        elif r3["mc_weak_whole"] and not r4["mc_weak_whole"]:
            sm40_w_only3 += 1
        elif not r3["mc_weak_whole"] and r4["mc_weak_whole"]:
            sm40_w_only4 += 1
        else:
            sm40_w_neither += 1
        # Strict whole-system major complex
        if r3["mc_strict_whole"] and r4["mc_strict_whole"]:
            sm40_s_both += 1
        elif r3["mc_strict_whole"] and not r4["mc_strict_whole"]:
            sm40_s_only3 += 1
        elif not r3["mc_strict_whole"] and r4["mc_strict_whole"]:
            sm40_s_only4 += 1
        else:
            sm40_s_neither += 1
    sm40_w_agree = sm40_w_both + sm40_w_neither
    h5 = (sm40_w_agree >= 24 and sm40_w_only4 == 0)

    # H6: Major complex across all 4,096 forms (strict and weak)
    mc_s_both = sum(r["size"] for r in orbit_rows if r["iit3_mc_strict_whole"] and r["iit4_mc_strict_whole"])
    mc_s_only3 = sum(r["size"] for r in orbit_rows if r["iit3_mc_strict_whole"] and not r["iit4_mc_strict_whole"])
    mc_s_only4 = sum(r["size"] for r in orbit_rows if not r["iit3_mc_strict_whole"] and r["iit4_mc_strict_whole"])
    mc_s_neither = sum(r["size"] for r in orbit_rows if not r["iit3_mc_strict_whole"] and not r["iit4_mc_strict_whole"])
    mc_s_agree = mc_s_both + mc_s_neither
    mc_s_rate = mc_s_agree / 4096.0
    mc_s_3 = mc_s_both + mc_s_only3
    mc_s_4 = mc_s_both + mc_s_only4

    mc_w_both = sum(r["size"] for r in orbit_rows if r["iit3_mc_weak_whole"] and r["iit4_mc_weak_whole"])
    mc_w_only3 = sum(r["size"] for r in orbit_rows if r["iit3_mc_weak_whole"] and not r["iit4_mc_weak_whole"])
    mc_w_only4 = sum(r["size"] for r in orbit_rows if not r["iit3_mc_weak_whole"] and r["iit4_mc_weak_whole"])
    mc_w_neither = sum(r["size"] for r in orbit_rows if not r["iit3_mc_weak_whole"] and not r["iit4_mc_weak_whole"])
    mc_w_agree = mc_w_both + mc_w_neither
    mc_w_rate = mc_w_agree / 4096.0
    mc_w_3 = mc_w_both + mc_w_only3
    mc_w_4 = mc_w_both + mc_w_only4

    h6 = (mc_s_3 < t3_4096 and mc_s_4 < t4_4096 and mc_s_rate >= 0.85)

    verdict = ("VERSION_ROBUST" if h1 and w_agree == 4096 else
               "VERSION_ROBUST_MOSTLY" if h1 else
               "VERSION_DEPENDENT")

    lines = []
    def p(s=""):
        lines.append(s)
        print(s)

    p("O05 backlog — IIT 3.0 (PyPhi 1.2.0) vs IIT 4.0 (PyPhi b78d0e342) on all 4,096 wiring forms")
    p("=" * 88)
    p(f"Mode: {'full (4,096 direct)' if args.full else 'quick (112 orbits + 256 strict-mediation)'}   elapsed: {time.time() - t0:.2f}s")
    p(f"C1 IIT 4.0 baseline (2288/4096, 61/112 orbits, 24/256 strict, pop match): {'PASS' if c1 else 'FAIL'} ({t4_4096}/4096, {t4_orbits}/112, {sm_t4}/256)")
    p(f"C2 IIT 3.0 strict-mediation baseline (40/256, max diff <= 1e-6): {'PASS' if c2 else 'FAIL'} ({sm_t3}/256, max_diff={sm_v3_max_diff:.2e})")
    p(f"C3 Orbit invariance (0 mismatches in 3.0 and 4.0): {'PASS' if c3 else 'FAIL'} (3.0={len(iit3_data['orbit_mismatches'])}, 4.0={len(orb4_mismatches)})")
    p("")
    p("Whole-system verdict crosstab (4,096 forms):")
    p("                      3.0 triadic   3.0 dyadic")
    p(f"  4.0 triadic         {w_both:>11}   {w_only4:>10}")
    p(f"  4.0 dyadic          {w_only3:>11}   {w_neither:>10}")
    p(f"  3.0 triadic: {t3_4096}/4096 ({t3_orbits}/112 orbits)   4.0 triadic: {t4_4096}/4096 ({t4_orbits}/112 orbits)")
    p(f"  H1 whole-system agreement >= 0.90: {w_agree}/4096 = {w_rate:.4f} -> {'SUPPORTED' if h1 else 'REFUTED'}")
    p(f"  H2 one-sided (0 forms 4.0-only triadic): 4.0-only={w_only4}, 3.0-only={w_only3} -> {'SUPPORTED' if h2 else 'REFUTED'}")
    p(f"  H3 strong connectivity iff 3.0 triadic (SC={sc_total}): SC&3.0-no={sc_3_no}, nonSC&3.0-yes={nsc_3_yes} -> {'SUPPORTED' if h3 else 'REFUTED'}")
    p(f"  H4 Spearman rho (max Φ, both triadic, n={len(p3_both)}): {rho_whole:.4f} -> {'SUPPORTED' if h4 else 'REFUTED'}")
    p("")
    p("Major-complex comparison — 40 all-links-live strict-mediation forms:")
    p(f"  weak   (3-node tied-or-strict): both={sm40_w_both} 3.0-only={sm40_w_only3} 4.0-only={sm40_w_only4} neither={sm40_w_neither} (agree {sm40_w_agree}/40)")
    p(f"  strict (3-node unique winner):  both={sm40_s_both} 3.0-only={sm40_s_only3} 4.0-only={sm40_s_only4} neither={sm40_s_neither} (agree {sm40_s_both + sm40_s_neither}/40)")
    p(f"  H5 40-form weak major-complex agree >= 24 and 4.0-only == 0 -> {'SUPPORTED' if h5 else 'REFUTED'}")
    p("")
    p("Major-complex comparison — all 4,096 wiring forms:")
    p(f"  strict whole-system MC: 3.0={mc_s_3}/4096  4.0={mc_s_4}/4096")
    p(f"    both={mc_s_both}  3.0-only={mc_s_only3}  4.0-only={mc_s_only4}  neither={mc_s_neither}  agree={mc_s_agree}/4096 ({mc_s_rate:.4f})")
    p(f"  weak   whole-system MC: 3.0={mc_w_3}/4096  4.0={mc_w_4}/4096")
    p(f"    both={mc_w_both}  3.0-only={mc_w_only3}  4.0-only={mc_w_only4}  neither={mc_w_neither}  agree={mc_w_agree}/4096 ({mc_w_rate:.4f})")
    p(f"  H6 strict MC reduces both counts and agree >= 0.85 -> {'SUPPORTED' if h6 else 'REFUTED'}")
    p("")
    p(f"verdict: {verdict}")
    p("=" * 88)

    # Print disagreeing orbits (whole-system)
    p("\nWhole-system disagreeing orbits:")
    for r in orbit_rows:
        if r["iit3_whole_triadic"] != r["iit4_whole_triadic"]:
            tag = "3.0-only" if r["iit3_whole_triadic"] else "4.0-only"
            p(f"  [{tag}] orbit {r['orbit_id']:>3} (size={r['size']:>2}, rep={r['rep_code']:>4}, SC={int(r['strongly_connected'])}, "
              f"edges={r['n_edges']}, types={r['node_types']}): Φ3={r['iit3_whole_phi']:.6f} Φ4={r['iit4_whole_phi']:.6f} "
              f"MC3={r['iit3_mc_sizes']} MC4={r['iit4_mc_sizes']}")

    p("\nStrongly connected orbits where IIT 3.0 has Φ3 = 0:")
    for r in orbit_rows:
        if r["strongly_connected"] and not r["iit3_whole_triadic"]:
            p(f"  orbit {r['orbit_id']:>3} (size={r['size']:>2}, rep={r['rep_code']:>4}, edges={r['n_edges']}, "
              f"types={r['node_types']}): Φ3={r['iit3_whole_phi']:.6f} Φ4={r['iit4_whole_phi']:.6f}")

    p("\nStrict major-complex disagreeing orbits (top 30):")
    mc_dis = [r for r in orbit_rows if r["iit3_mc_strict_whole"] != r["iit4_mc_strict_whole"]]
    p(f"  total strict-MC disagreeing orbits: {len(mc_dis)} (covering {sum(r['size'] for r in mc_dis)} forms)")
    for r in mc_dis[:30]:
        tag = "3.0-only-MC" if r["iit3_mc_strict_whole"] else "4.0-only-MC"
        p(f"  [{tag}] orbit {r['orbit_id']:>3} (size={r['size']:>2}, rep={r['rep_code']:>4}, types={r['node_types']}): "
          f"Φ3={r['iit3_whole_phi']:.4f}(MC={r['iit3_mc_phi']:.4f},{r['iit3_mc_sizes']}) "
          f"Φ4={r['iit4_whole_phi']:.4f}(MC={r['iit4_mc_phi']:.4f},{r['iit4_mc_sizes']})")

    if args.write:
        out_dir = HERE / "results"
        out_dir.mkdir(exist_ok=True)
        with open(out_dir / "orbits_table.csv", "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(orbit_rows[0].keys()))
            w.writeheader()
            w.writerows(orbit_rows)
        summary = {
            "controls": {"C1": c1, "C2": c2, "C3": c3},
            "verdicts": {"H1": h1, "H2": h2, "H3": h3, "H4": h4, "H5": h5, "H6": h6, "overall": verdict},
            "whole_system_4096": {
                "both": w_both, "only3": w_only3, "only4": w_only4, "neither": w_neither,
                "agree": w_agree, "agreement_rate": w_rate,
                "iit3_triadic": t3_4096, "iit3_triadic_orbits": t3_orbits,
                "iit4_triadic": t4_4096, "iit4_triadic_orbits": t4_orbits,
                "spearman_rho_both": rho_whole,
            },
            "strong_connectivity": {
                "sc_total": sc_total, "sc_3_yes": sc_3_yes, "sc_3_no": sc_3_no, "nsc_3_yes": nsc_3_yes,
            },
            "major_complex_sm40": {
                "weak": {"both": sm40_w_both, "only3": sm40_w_only3, "only4": sm40_w_only4, "neither": sm40_w_neither},
                "strict": {"both": sm40_s_both, "only3": sm40_s_only3, "only4": sm40_s_only4, "neither": sm40_s_neither},
            },
            "major_complex_4096": {
                "strict": {"both": mc_s_both, "only3": mc_s_only3, "only4": mc_s_only4, "neither": mc_s_neither,
                           "agree": mc_s_agree, "agreement_rate": mc_s_rate, "iit3": mc_s_3, "iit4": mc_s_4},
                "weak": {"both": mc_w_both, "only3": mc_w_only3, "only4": mc_w_only4, "neither": mc_w_neither,
                         "agree": mc_w_agree, "agreement_rate": mc_w_rate, "iit3": mc_w_3, "iit4": mc_w_4},
            },
            "orbits": orbit_rows,
        }
        with open(out_dir / "results.json", "w") as fh:
            json.dump(summary, fh, indent=1)
        with open(out_dir / "analyze_output.txt", "w") as fh:
            fh.write("\n".join(lines) + "\n")

    return 0 if (c1 and c2 and c3) else 1


if __name__ == "__main__":
    raise SystemExit(main())
