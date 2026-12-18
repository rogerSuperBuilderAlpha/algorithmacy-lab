"""Post hoc (after H1-H6 were scored): re-do the all-cuts minimum with PyPhi's own comparison.
PyPhi compares keys with PyPhiFloat, i.e. up to PRECISION = 13 (relative/absolute 1e-13); values equal to that are ties and
ties are broken by the LARGER phi, and the first tied cut in enumeration order is returned. study.py compared plain floats.
For every evaluation: scan all cuts again, keep the minimum normalized phi up to 1e-13, among those take the largest phi; also
record how many cuts tie, and whether the true minimum below the onset is a tie between cuts with different phi."""
import json, sys
from pathlib import Path
from multiprocessing import Pool
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
import numpy as np
import pyphi
from pyphi import new_big_phi, utils
from pyphi.partition import system_partitions
from pyphi.data_structures.pyphi_float import PyPhiFloat
from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import cm_numeric, input_tpm

HERE = Path(__file__).parent
RES = json.loads((HERE / "results" / "results.json").read_text())["results"]
TABLES = {(x["name"]): x for x in json.loads((HERE / "tables.json").read_text())["tables"]}
TOL13 = 1e-13


def scan(rec):
    x = TABLES[rec["name"]]
    n, t, e = x["n"], tuple(x["table"]), rec["eta"]
    tpm = input_tpm(t, n, e)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm))
    sub = pyphi.Subsystem(net, (0,) * (n + 1), nodes=tuple(range(n + 1)))
    ss = new_big_phi.system_intrinsic_information(sub)
    cands = []
    replay = None
    stopped = False
    for i, p in enumerate(system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme="SET_UNI/BI")):
        s = new_big_phi.evaluate_partition(p, sub, ss)
        cm = np.asarray(p.cut_matrix(n + 1))
        ones = [[int(a), int(b)] for a, b in zip(*np.nonzero(cm))]
        cands.append((i, float(s.normalized_phi), float(s.phi), ones))
        if not stopped:
            k = (PyPhiFloat(s.normalized_phi), PyPhiFloat(-s.phi))
            if replay is None or k < replay[0]:
                replay = (k, float(s.phi))
            if not s.phi > 0:
                stopped = True
    mn = min(c[1] for c in cands)
    tied = [c for c in cands if PyPhiFloat(c[1]) == PyPhiFloat(mn)]
    best_phi = max(c[2] for c in tied)
    winners = [c for c in tied if PyPhiFloat(c[2]) == PyPhiFloat(best_phi)]
    w = winners[0]
    return dict(name=rec["name"], label=rec["label"], tier=rec["tier"], n=n, reported=rec["reported"]["phi"], reported_cut=rec["reported"]["cut_ones"],
                pyphi_all_cuts_phi=w[2], pyphi_all_cuts_index=w[0], pyphi_all_cuts_cut=w[3], n_tied_normalized=len(tied), n_tied_winners=len(winners),
                min_phi_among_normalized_ties=min(c[2] for c in tied), replay_pyphi_key=replay[1], plain_true=rec["true"]["phi"])


if __name__ == "__main__":
    with Pool(2) as pool:
        out = pool.map(scan, RES, chunksize=2)
    agree = sum(abs(o["reported"] - o["pyphi_all_cuts_phi"]) < 1e-9 for o in out)
    print(f"reported Phi equals the all-cuts minimum under PyPhi's own key in {agree} of {len(out)}")
    for tier in ("below", "just_above", "above"):
        s = [o for o in out if o["tier"] == tier]
        print(f"  {tier}: {sum(abs(o['reported'] - o['pyphi_all_cuts_phi']) < 1e-9 for o in s)} of {len(s)}")
    rep_agree = sum(abs(o["replay_pyphi_key"] - o["reported"]) < 1e-9 for o in out)
    print(f"early-stop replay with PyPhi's key reproduces reported Phi in {rep_agree} of {len(out)}")
    diff = [o for o in out if abs(o["reported"] - o["plain_true"]) >= 1e-9]
    print(f"evaluations where the plain-float all-cuts scan differed from reported: {len(diff)}")
    for o in diff:
        print(f"  {o['name']} {o['label']}: reported {o['reported']:.9f}, plain scan {o['plain_true']:.9f}, PyPhi-key all-cuts {o['pyphi_all_cuts_phi']:.9f}, "
              f"cuts tied on normalized phi {o['n_tied_normalized']}, winners {o['n_tied_winners']}, smallest phi among the normalized ties {o['min_phi_among_normalized_ties']:.9f}, "
              f"winner cut ones {len(o['pyphi_all_cuts_cut'])}, reported cut ones {len(o['reported_cut'])}")
    ties = [o for o in out if o["n_tied_normalized"] > 1]
    print(f"evaluations with more than one cut tied on the minimum normalized phi (to 1e-13): {len(ties)}; with tied winners of equal phi: {sum(o['n_tied_winners'] > 1 for o in out)}")
    json.dump(out, open(HERE / "results" / "exploratory_pyphi_key.json", "w"), indent=1)
