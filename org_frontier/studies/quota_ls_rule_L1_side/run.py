"""The L -> S rule at states with the learner on: does the second quota matter for partitions that do not cut L -> S?

Run from the repo root: python org_frontier/studies/quota_ls_rule_L1_side/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Each cell's result is saved to /workspace/partials (or $PARTIALS) and reused on a rerun.
"""
import argparse
import json
import os
import sys
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import gate_c1  # noqa: E402
from org_frontier.studies.noisy_readers.run import NN  # noqa: E402
from org_frontier.studies.quota_equality_cause.run import STORED, sub_for  # noqa: E402
from org_frontier.studies.quota_ls_rule_other_pairs.run import analyse  # noqa: E402

PAIRS = [(2, 1), (2, 3), (3, 1), (3, 2), (1, 2), (2, 2)]
CELLS = [("and", 0.0), ("and", 0.5), ("or", 0.0), ("or", 0.5)]


def pick_state(v, e):
    """First state with L = 1 (stored (2,1) row, ordered by stored `top`, ties by list order) reachable for all pairs."""
    row = next(r for r in STORED if (r["qc"], r["qt"]) == (2, 1) and r["variant"] == v and r["e"] == e)
    for s in sorted((s for s in row["states"] if s["state"][4] == 1), key=lambda s: -s["top"]):
        st = tuple(s["state"])
        idx = sum(1 << i for i, b in enumerate(st))
        if all(idx in set(reachable_states(sub_for(p, v, e, st)[0], NN)) for p in PAIRS):
            return st
    return None


def cell_result(v, e, pdir):
    f = pdir / f"ql1_{v}_{e}.json"
    if f.exists():
        return json.loads(f.read_text())
    st = pick_state(v, e)
    cell = dict(variant=v, e=e, state=list(st) if st else None)
    if st is None:
        cell["skipped"] = "no L=1 state reachable for all pairs"
    else:
        res = {p: analyse(p, v, e, st) for p in PAIRS}
        base = res[(2, 1)]
        nol = [k for k in base["parts"] if not base["parts"][k][1]]
        cell["n_partitions"], cell["noLS_n"] = len(base["parts"]), len(nol)
        cell["phi"] = {str(p): res[p]["phi"] for p in PAIRS}

        def ndiff(p, q):
            return sum(1 for k in nol if abs(res[p]["parts"][k][0] - res[q]["parts"][k][0]) > 1e-12)
        cell["noLS_ndiff"] = {"(2,1)v(2,3)": ndiff((2, 1), (2, 3)), "(3,1)v(3,2)": ndiff((3, 1), (3, 2)), "(2,1)v(3,1)": ndiff((2, 1), (3, 1))}
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(cell))
    return cell


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    st0 = (0, 1, 1, 1, 0)
    ctl = analyse((2, 1), "or", 0.0, st0)
    if abs(ctl["phi"] - 0.02278508083296072) > 1e-6:
        raise SystemExit(f"CONTROL failed: (2,1) or e=0.0 state 01110 sia {ctl['phi']:.9f} vs stored 0.022785081")
    if args.quick:  # CI: the control cell only plus the L = 1 state choice for one cell (narrower than the full run)
        print(f"(2,1) or e=0.0 state=01110 full-group phi={ctl['phi']:.6f}; L=1 state chosen for or e=0.0: {''.join(map(str, pick_state('or', 0.0)))}", flush=True)
        return
    pdir = Path(os.environ.get("PARTIALS", "/workspace/partials"))
    cells = []
    for v, e in CELLS:
        c = cell_result(v, e, pdir)
        cells.append(c)
        print(c, flush=True)
    print("CONTROL ((2,1) or e = 0.0 state 01110 reproduces stored phi 0.022785): PASS")
    ok = [c for c in cells if "skipped" not in c]
    h1 = bool(ok) and all(c["noLS_ndiff"]["(2,1)v(2,3)"] > 0 and c["noLS_ndiff"]["(3,1)v(3,2)"] > 0 for c in ok)
    h2 = bool(ok) and all(c["noLS_ndiff"]["(2,1)v(3,1)"] == 0 for c in ok)
    h3 = bool(ok) and all(max(c["phi"].values()) <= 1e-9 for c in ok)
    scores = dict(H1=h1, H2=h2, H3=h3)
    for h, s in scores.items():
        print(f"{h}: {'SUPPORTED' if s else 'REFUTED'}")
    print("analysed cells:", len(ok), "skipped:", len(cells) - len(ok))
    if args.write:
        o = Path(__file__).with_name("results")
        o.mkdir(exist_ok=True)
        (o / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), hypotheses={h: "SUPPORTED" if s else "REFUTED" for h, s in scores.items()},
            cells=cells), indent=1) + "\n")


if __name__ == "__main__":
    main()
