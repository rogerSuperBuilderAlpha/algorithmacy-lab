"""Does the L -> S rule (quota_equality_cause) explain other quota pairs? Groups C: (2,1),(2,2),(2,3); D: (1,2),(1,1),(1,3).

Run from the repo root: python org_frontier/studies/quota_ls_rule_other_pairs/run.py [--quick] [--write]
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

from org_frontier.probes.weighted_quorum.probe_weighted_quorum import gate_c1  # noqa: E402
import numpy as np  # noqa: E402
from pyphi import config, new_big_phi  # noqa: E402
from pyphi.new_big_phi import evaluate_partition, system_partitions  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.studies.noisy_readers.run import NN  # noqa: E402
from org_frontier.studies.quota_equality_cause.run import ES, LS, VARIANTS, stored_best, sub_for  # noqa: E402


def analyse(pair, variant, e, state):
    """As quota_equality_cause.analyse, but a null SIA (no partition) gives cut = None and cuts_LS = None instead of crashing."""
    tpm, sub = sub_for(pair, variant, e, state)
    if sum(1 << i for i, b in enumerate(state)) not in set(reachable_states(tpm, NN)):
        return None
    sia = new_big_phi.sia(sub)
    sysst = new_big_phi.system_intrinsic_information(sub)
    parts = {}
    for part in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme=config.SYSTEM_PARTITION_TYPE):
        cm = np.array(part.cut_matrix(NN)) > 0
        parts["".join(map(str, cm.astype(int).ravel()))] = (float(evaluate_partition(part, sub, sysst).phi), bool(cm[LS]))
    if sia.partition is None:
        return dict(phi=float(sia.phi), cut=None, cuts_LS=None, parts=parts)
    cm = np.array(sia.partition.cut_matrix(NN)) > 0
    return dict(phi=float(sia.phi), cut="".join(map(str, cm.astype(int).ravel())), cuts_LS=bool(cm[LS]), parts=parts)


GROUPS = {"C": ((2, 1), [(2, 2), (2, 3)], (2, 2)), "D": ((1, 2), [(1, 1), (1, 3)], (1, 1))}
QUICK = ((2, 2), "or", 0.1, (1, 0, 0, 0, 0))


def cell_result(g, v, e, base, others, equal, pdir):
    f = pdir / f"qp_{g}_{v}_{e}.json"
    if f.exists():
        return json.loads(f.read_text())
    st, ph = stored_best(base, v, e)
    cell = dict(group=g, variant=v, e=e, state=list(st), stored_phi=ph, L=st[4], positive=ph > 1e-9)
    if not cell["positive"]:
        cell["skipped"] = "no positive state"
    else:
        res = {p: analyse(p, v, e, st) for p in [base] + others}
        if any(a is None for a in res.values()):
            cell["skipped"] = "state unreachable for one pair"
        else:
            b = res[base]
            if abs(b["phi"] - ph) > 1e-9:
                raise SystemExit(f"CONTROL failed: {g} {v} e={e}: sia {b['phi']:.9f} vs stored {ph:.9f}")
            cell["phi"] = {str(p): res[p]["phi"] for p in res}
            cell["cuts_LS"] = {str(p): res[p]["cuts_LS"] for p in res}
            common = set.intersection(*[set(a["parts"]) for a in res.values()])
            nol = [k for k in common if not res[base]["parts"][k][1]]
            cell["n_partitions"], cell["noLS_n"] = len(common), len(nol)
            cell["noLS_all_equal"] = all(max(res[p]["parts"][k][0] for p in res) - min(res[p]["parts"][k][0] for p in res) <= 1e-12 for k in nol)
            ep = res[equal]["parts"]
            # keys are the flattened 5x5 cut matrix; the L -> S entry [4][0] is character 20
            nn = 5
            ls = 4 * nn + 0
            groups = {}
            for k, (phi, _) in ep.items():
                kk = k[:ls] + "0" + k[ls + 1:]
                groups.setdefault(kk, []).append(phi)
            cell["equal_LS_bit_invariant"] = all(max(x) - min(x) <= 1e-12 for x in groups.values())
            cell["equal_LS_pairs"] = sum(1 for x in groups.values() if len(x) > 1)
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
    if args.quick:  # CI: sia in one state of one cell for the equal pair (2,2) (narrower than the full run)
        p, v, e, st = QUICK
        a = analyse(p, v, e, st)
        print(f"({p[0]},{p[1]}) r=0.1 {v} e={e} state={''.join(map(str, st))} full-group phi={a['phi']:.6f} cuts L->S={a['cuts_LS']}", flush=True)
        return
    pdir = Path(os.environ.get("PARTIALS", "/workspace/partials"))
    cells = []
    for g, (base, others, equal) in GROUPS.items():
        for v in VARIANTS:
            for e in ES:
                c = cell_result(g, v, e, base, others, equal, pdir)
                cells.append(c)
                print({k: x for k, x in c.items()}, flush=True)
    print("CONTROL (sia reproduces stored full-group phi of the base pair in every analysed cell): PASS")
    ok = [c for c in cells if "skipped" not in c]
    out = {}
    for g, (base, others, equal) in GROUPS.items():
        cg = [c for c in ok if c["group"] == g]
        l0 = [c for c in cg if c["L"] == 0]
        out[g] = dict(analysed=len(cg), L0=len(l0), skipped=sum(1 for c in cells if c["group"] == g and "skipped" in c))
    c0 = [c for c in ok if c["group"] == "C" and c["L"] == 0]
    o3 = str((2, 3))
    nn_ = lambda c: all(v is not None for v in c['cuts_LS'].values())  # noqa: E731  (cells with a null SIA are excluded from H1 and H4)
    c0 = [c for c in c0 if nn_(c)]
    h1 = bool(c0) and all(
        (abs(c["phi"][str((2, 1))] - c["phi"][o3]) <= 1e-9) == (not c["cuts_LS"][str((2, 1))] and not c["cuts_LS"][o3]) for c in c0)
    h2 = bool([c for c in ok if c["L"] == 0]) and all(c["noLS_all_equal"] for c in ok if c["L"] == 0)
    h3 = bool(ok) and all(c["equal_LS_bit_invariant"] for c in ok)
    ok4 = [c for c in ok if c["cuts_LS"][str(GROUPS[c["group"]][2])] is not None]
    h4 = bool(ok4) and all(c["cuts_LS"][str(GROUPS[c["group"]][2])] for c in ok4)
    scores = dict(H1=h1, H2=h2, H3=h3, H4=h4)
    for h, s in scores.items():
        print(f"{h}: {'SUPPORTED' if s else 'REFUTED'}")
    print(out)
    if args.write:
        o = Path(__file__).with_name("results")
        o.mkdir(exist_ok=True)
        (o / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), hypotheses={h: "SUPPORTED" if s else "REFUTED" for h, s in scores.items()},
            summary=out, cells=cells), indent=1) + "\n")


if __name__ == "__main__":
    main()
