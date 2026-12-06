"""Fresh test of the 3k − 2 core-to-whole ratio on the median hub at k = 5.

Reuses the model of org_frontier/studies/ternary_majority_noise (uniform input noise, parties copy S).
Exact IIT 4.0 on the multivalued overlay third_party/pyphi_iit4_mv. Run from the repo root:
  python org_frontier/studies/median_ratio_k5/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. The maximal complex is computed at every whole-Φ state.
"""
import argparse
import json
import os
import sys
import time
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
for p in (ROOT / "third_party", ROOT):
    sys.path.insert(0, str(p))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

from org_frontier.studies.ternary_majority_noise.run import EPS, LABELS, RULES, build  # noqa: E402
from pyphi_iit4_mv import exact_phi, maximal_complex  # noqa: E402
from pyphi_iit4_mv.conditional_independence import decode_state  # noqa: E402

CASES = [("median", 5, r) for r in (0.0, 0.05, 0.1, 0.2)]
CONTROLS = {
    ("median", 2, 0.1): (0.026980608910464783, 4.0),
    ("median", 3, 0.1): (0.022208938187048426, 7.0),
    ("median", 4, 0.1): (0.01798510008052101, 10.0),
}
CACHE = Path("/workspace/gaps-notes/stream-f/k5_cache")
FULL = set(LABELS)


def cache_paths(rule, k, r):
    stem = CACHE / f"{rule}_k{k}_r{r}"
    return stem.with_name(stem.name + "_phi.json"), stem.with_name(stem.name + "_cores.json")


def read(rule, k, r, complexes=True):
    try:
        CACHE.mkdir(parents=True, exist_ok=True)
        cache_ok = True
    except OSError:
        cache_ok = False
    phi_path, cores_path = cache_paths(rule, k, r)
    net, ks = build(RULES[rule], k, r)
    sbs = net.sbs()
    if cache_ok and phi_path.exists():
        per_state = {s: float(v) for s, v in json.loads(phi_path.read_text()).items()}
    else:
        per_state = {}
        reachable = [j for j in range(len(sbs)) if sbs[:, j].sum() > 0]
        for n, j in enumerate(reachable, 1):
            st = decode_state(j, ks)
            key = "".join(map(str, st))
            per_state[key] = exact_phi(net, st)
            if cache_ok and (n == 1 or n == len(reachable) or n % 25 == 0):
                phi_path.write_text(json.dumps(per_state, indent=1) + "\n")
                print(f"  cache {rule} k={k} r={r} {n}/{len(reachable)}", flush=True)
        if cache_ok:
            phi_path.write_text(json.dumps(per_state, indent=1) + "\n")
    whole = max(per_state.values()) if per_state else 0.0
    peaks = [s for s, v in per_state.items() if whole > EPS and abs(v - whole) <= 1e-9]
    if cache_ok and cores_path.exists():
        cores = json.loads(cores_path.read_text())
    elif complexes and peaks:
        cores = {}
        for s in peaks:
            mc = maximal_complex(net, tuple(int(c) for c in s))
            idx = mc.node_indices if getattr(mc, "node_indices", None) is not None else ()
            cores[s] = dict(core=[LABELS[i] for i in idx], phi=float(mc.phi))
            if cache_ok:
                cores_path.write_text(json.dumps(cores, indent=1) + "\n")
            print(f"  core {rule} k={k} r={r} state {s} core={cores[s]['core']} phi={cores[s]['phi']:.6f}",
                  flush=True)
    else:
        cores = {}
    best = max(cores.values(), key=lambda c: c["phi"]) if cores else None
    ratio = (best["phi"] / whole) if best and whole > EPS else None
    return dict(rule=rule, k=k, r=r, whole_phi=whole, peak_states=peaks, peak_cores=cores,
                best_core=best, ratio=ratio, per_state=per_state)


def show(x):
    ratio = f"{x['ratio']:.6f}" if x["ratio"] is not None else "-"
    best = x["best_core"]
    core = "{" + ",".join(best["core"]) + "}" if best else "-"
    phi = f"{best['phi']:.6f}" if best else "-"
    print(f"{x['rule']:<6} k={x['k']} r={x['r']:<4} whole={x['whole_phi']:.6f} "
          f"n_peaks={len(x['peak_states'])} best_core={core} best_phi={phi} ratio={ratio}",
          flush=True)


def extreme_best(x, k):
    if not x["best_core"] or not x["peak_cores"]:
        return False
    top = x["best_core"]["phi"]
    for s, c in x["peak_cores"].items():
        if abs(c["phi"] - top) > 1e-9:
            continue
        med, parties = int(s[0]), [int(ch) for ch in s[1:]]
        if med in (0, k - 1) and parties and all(p == (k - 1 - med) for p in parties):
            return True
    return False


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    t0 = time.time()
    ctrl = {}
    ok = True
    for key, (whole_exp, ratio_exp) in CONTROLS.items():
        x = read(*key, complexes=True)
        ctrl[key] = x
        show(x)
        if abs(x["whole_phi"] - whole_exp) >= 1e-6 or x["ratio"] is None or abs(x["ratio"] - ratio_exp) >= 1e-6:
            ok = False
    print(f"C1 k=2,3,4 median r=0.1 controls (0.026981/4, 0.022209/7, 0.017985/10): {'PASS' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit("controls failed")
    if args.quick:
        # After the full run this stays a cheap control reprint; k=5 r=0 is added to CI once timed.
        return
    rows = []
    for c in CASES:
        rows.append(read(*c))
        show(rows[-1])
    g = {x["r"]: x for x in rows}
    noisy = [g[r] for r in (0.05, 0.1, 0.2)]
    ratios = [x["ratio"] for x in noisy]
    scores = {
        "H1": g[0.0]["whole_phi"] <= EPS,
        "H2": all(
            x["whole_phi"] > EPS and all(set(c["core"]) != FULL for c in x["peak_cores"].values())
            for x in noisy
        ),
        "H3": all(rt is not None for rt in ratios) and all(
            abs(rt - ratios[0]) <= 1e-6 * max(ratios[0], 1e-12) for rt in ratios
        ),
        "H4": all(rt is not None and abs(rt - 13.0) <= 1e-5 for rt in ratios),
        "H5": all(extreme_best(x, 5) for x in noisy),
    }
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    print(f"elapsed {time.time() - t0:.0f} s")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        slim_ctrl = {f"{k[0]} k={k[1]} r={k[2]}": dict(whole_phi=v["whole_phi"], ratio=v["ratio"],
                                                       best_core=v["best_core"]) for k, v in ctrl.items()}
        slim_rows = []
        for x in rows:
            slim = dict(x)
            # per-state values stay in the cache; keep peaks only in the committed file
            slim.pop("per_state", None)
            slim_rows.append(slim)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), eps=EPS,
            hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()},
            controls=slim_ctrl, rows=slim_rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
