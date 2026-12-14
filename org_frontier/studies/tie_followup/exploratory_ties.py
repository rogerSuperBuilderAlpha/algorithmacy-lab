"""Post hoc (after H1-H5 were scored): list the cut matrices of the tie set for the systems where H4 missed, and classify each tied cut by
its source set (voters that are sources) and its targets. Also count, over all systems, the tie sets by the number of tied cuts."""
import json, sys
from pathlib import Path
from multiprocessing import Pool
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
import numpy as np
import pyphi
from pyphi import new_big_phi
from pyphi.data_structures.pyphi_float import PyPhiFloat
from pyphi.partition import system_partitions
from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import cm_numeric, input_tpm
from org_frontier.studies.tie_followup import study as S

HERE = Path(__file__).parent
RES = json.loads((HERE / "results" / "results.json").read_text())["results"]


def tied_cuts(t):
    tpm = input_tpm(tuple(t["table"]), t["n"], t["eta"])
    nn = t["n"] + 1
    net = pyphi.Network(tpm, cm=cm_numeric(tpm))
    sub = pyphi.Subsystem(net, tuple(t["state"]), nodes=tuple(range(nn)))
    ss = new_big_phi.system_intrinsic_information(sub)
    cuts = []
    for i, p in enumerate(system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme="SET_UNI/BI")):
        s = new_big_phi.evaluate_partition(p, sub, ss)
        cm = np.asarray(p.cut_matrix(nn))
        cuts.append((i, float(s.normalized_phi), float(s.phi), [[int(a), int(b)] for a, b in zip(*np.nonzero(cm))], str(p).replace("\n", " ")))
    mn = min(c[1] for c in cuts)
    return [c for c in cuts if PyPhiFloat(c[1]) == PyPhiFloat(mn)]


if __name__ == "__main__":
    miss = [r for r in RES if r["key"] > 1e-9 and r["n_tied"] > 1 and not (set(r["tie_shapes"]) <= {"single_voter"} or r["tie_same_phi"])]
    out = []
    for t in miss:
        tc = tied_cuts(t)
        print(f"{t['id']}: table {t['table']}, {len(tc)} tied cuts, PyPhi-key winner index {t['key_index']}")
        rows = []
        for i, nphi, phi, ones, desc in tc:
            src = sorted(set(a for a, b in ones))
            rows.append(dict(index=i, normalized_phi=nphi, phi=phi, ones=ones, sources=src, n_ones=len(ones), partition=desc))
            print(f"   index {i}: sources {src}, ones {len(ones)}, phi {phi:.9f}, normalized {nphi:.12f}, {desc}")
        out.append(dict(id=t["id"], table=t["table"], tied=rows))
    json.dump(out, open(HERE / "results" / "exploratory_ties.json", "w"), indent=1)
