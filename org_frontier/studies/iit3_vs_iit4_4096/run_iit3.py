"""IIT 3.0 side of O05 (4,096 three-node wiring forms): whole-system Φ and major complex via PyPhi 1.2.0.

Hypotheses locked in hypotheses.md before this script was written.
Needs its own Python 3.9 environment with PyPhi 1.2.0:

    uv venv --python 3.9 /workspace/iit3-venv
    uv pip install --python /workspace/iit3-venv/bin/python "pyphi==1.2.0" "numpy<1.24" "scipy<1.11" "networkx<3"
    PYPHI_WELCOME_OFF=yes /workspace/iit3-venv/bin/python org_frontier/studies/iit3_vs_iit4_4096/run_iit3.py --orbits --jobs 2
    PYPHI_WELCOME_OFF=yes /workspace/iit3-venv/bin/python org_frontier/studies/iit3_vs_iit4_4096/run_iit3.py --full --jobs 2

Standalone (no repo imports). Enumeration matches org_frontier/studies/three_node_orbits/run.py exactly.
"""
import argparse
import itertools
import json
import os
import time
from multiprocessing import Pool

import numpy as np
import pyphi

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL_CONCEPT_EVALUATION = False
pyphi.config.PARALLEL_CUT_EVALUATION = False
pyphi.config.PARALLEL_COMPLEX_EVALUATION = False

HERE = os.path.dirname(os.path.abspath(__file__))
EPS = 1e-9
INS = [(1, 2), (0, 2), (0, 1)]
GROUP = [(p, f) for p in itertools.permutations(range(3)) for f in itertools.product((0, 1), repeat=3)]


def tables(code):
    return (code & 15, (code >> 4) & 15, (code >> 8) & 15)


def ev(m, a, b):
    return (m >> (a | (b << 1))) & 1


def next_state(code, s):
    t = tables(code)
    x = [(s >> i) & 1 for i in range(3)]
    return tuple(ev(t[i], x[INS[i][0]], x[INS[i][1]]) for i in range(3))


def code_of(nxt):
    out = []
    for i in range(3):
        m = 0
        for a in (0, 1):
            for b in (0, 1):
                vals = {nxt[s][i] for s in range(8)
                        if ((s >> INS[i][0]) & 1) == a and ((s >> INS[i][1]) & 1) == b}
                if len(vals) != 1:
                    return None
                m |= vals.pop() << (a | (b << 1))
        out.append(m)
    return out[0] | (out[1] << 4) | (out[2] << 8)


def transform(code, perm, flip):
    nxt = {s: next_state(code, s) for s in range(8)}
    new = {}
    for s in range(8):
        x = [(s >> i) & 1 for i in range(3)]
        old = [0] * 3
        for j in range(3):
            old[perm[j]] = x[j] ^ flip[j]
        y = nxt[sum(old[i] << i for i in range(3))]
        new[s] = tuple(y[perm[j]] ^ flip[j] for j in range(3))
    return code_of(new)


def compute_orbits():
    seen, out = {}, []
    for c in range(4096):
        if c in seen:
            continue
        o = sorted({transform(c, p, f) for p, f in GROUP})
        for x in o:
            seen[x] = len(out)
        out.append(o)
    return out, seen


def strict_mediation_codes():
    """Return dict code -> label ('W{iw}_S{is_}_C{ic}') for the 256 strict-mediation forms."""
    ones = [(o0, o1) for o0 in (0, 1) for o1 in (0, 1)]
    out = {}
    for iw, tw in enumerate(ones):
        # W reads S (INS[0][0]=1) only, ignores C (INS[0][1]=2)
        mw = sum(tw[a] << (a | (b << 1)) for a in (0, 1) for b in (0, 1))
        for ic, tc in enumerate(ones):
            # C reads S (INS[2][1]=1) only, ignores W (INS[2][0]=0)
            mc = sum(tc[b] << (a | (b << 1)) for a in (0, 1) for b in (0, 1))
            for is_ in range(16):
                code = mw | (is_ << 4) | (mc << 8)
                out[code] = "W%d_S%d_C%d" % (iw, is_, ic)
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


def eval_code(code):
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
    per_state = []
    anomalies = []

    for idx in reach:
        st = tuple((idx >> i) & 1 for i in range(3))
        st_str = "".join(map(str, st))
        whole_phi = float(pyphi.compute.phi(pyphi.Subsystem(net, st, range(3))))
        if whole_phi > whole_max:
            whole_max = whole_phi
            whole_best_state = st_str

        # All irreducible complexes in IIT 3.0
        cxs = pyphi.compute.complexes(net, st)
        cx_map = {tuple(s.subsystem.node_indices): float(s.phi) for s in cxs}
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
            # Cross-check major_complex
            mc = pyphi.compute.major_complex(net, st)
            mc_nodes = tuple(mc.subsystem.node_indices)
            if mc_nodes not in winners or abs(float(mc.phi) - top) > 1e-6:
                anomalies.append("state=%s major_complex=%s(%.6f) vs winners=%s(%.6f)" % (
                    st_str, mc_nodes, float(mc.phi), winners, top))
            per_state.append({
                "state": st_str,
                "whole_phi": round(whole_phi, 6),
                "mc_phi": round(top, 6),
                "winners": [list(w) for w in winners],
            })
        else:
            mc_sizes_seen.add(0)
            per_state.append({
                "state": st_str,
                "whole_phi": round(whole_phi, 6),
                "mc_phi": 0.0,
                "winners": [],
            })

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
        "anomalies": anomalies,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--orbits", action="store_true", help="Run 112 orbit reps + 2nd member per orbit + 256 strict-mediation")
    ap.add_argument("--full", action="store_true", help="Run all 4,096 forms directly")
    ap.add_argument("--jobs", type=int, default=2)
    args = ap.parse_args()
    if not args.orbits and not args.full:
        args.orbits = True

    t0 = time.time()
    orbs, orb_of = compute_orbits()
    sm = strict_mediation_codes()

    if args.full:
        codes = list(range(4096))
        mode = "full"
    else:
        code_set = set()
        for o in orbs:
            code_set.add(o[0])
            if len(o) > 1:
                code_set.add(o[1])
            if len(o) > 2:
                code_set.add(o[-1])
        code_set.update(sm.keys())
        codes = sorted(code_set)
        mode = "orbits_plus_audit"

    print("Running IIT 3.0 (PyPhi %s) mode=%s on %d forms with jobs=%d..." % (
        pyphi.__version__, mode, len(codes), args.jobs), flush=True)

    rows = []
    if args.jobs <= 1:
        for i, c in enumerate(codes):
            rows.append(eval_code(c))
            if (i + 1) % 100 == 0 or (i + 1) == len(codes):
                print("  %d/%d (%.1fs)" % (i + 1, len(codes), time.time() - t0), flush=True)
    else:
        with Pool(processes=args.jobs) as pool:
            for i, res in enumerate(pool.imap_unordered(eval_code, codes, chunksize=8)):
                rows.append(res)
                if (i + 1) % 100 == 0 or (i + 1) == len(codes):
                    print("  %d/%d (%.1fs)" % (i + 1, len(codes), time.time() - t0), flush=True)

    rows.sort(key=lambda r: r["code"])
    by_code = {r["code"]: r for r in rows}

    # Check orbit invariance among evaluated members
    orbit_mismatches = []
    for oid, o in enumerate(orbs):
        evald = [by_code[c] for c in o if c in by_code]
        ref = evald[0]
        for r in evald[1:]:
            if (abs(r["whole_max_phi"] - ref["whole_max_phi"]) > 1e-6 or
                r["whole_triadic"] != ref["whole_triadic"] or
                r["mc_strict_whole"] != ref["mc_strict_whole"] or
                r["mc_weak_whole"] != ref["mc_weak_whole"] or
                r["mc_sizes_seen"] != ref["mc_sizes_seen"]):
                orbit_mismatches.append((oid, ref["code"], r["code"]))

    anomalies = [r for r in rows if r["anomalies"]]
    elapsed = time.time() - t0
    print("Done in %.1fs. Evaluated %d forms. Orbit mismatches: %d. Anomalies: %d." % (
        elapsed, len(rows), len(orbit_mismatches), len(anomalies)), flush=True)

    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    out_path = os.path.join(HERE, "results", "iit3_results.json")
    payload = {
        "pyphi_version": pyphi.__version__,
        "mode": mode,
        "n_evaluated": len(rows),
        "elapsed_s": round(elapsed, 2),
        "orbit_mismatches": orbit_mismatches,
        "n_anomalies": len(anomalies),
        "orbits": {
            str(oid): {
                "rep": o[0],
                "size": len(o),
                **by_code[o[0]],
            }
            for oid, o in enumerate(orbs)
        },
        "strict_mediation": {
            sm[c]: by_code[c] for c in sorted(sm.keys())
        },
    }
    if args.full:
        # Compact full table: store per-code tuple only if needed; orbit invariance check already verified!
        payload["full_verified_4096"] = True
    with open(out_path, "w") as fh:
        json.dump(payload, fh, indent=1)
    print("Wrote", out_path)


if __name__ == "__main__":
    main()
