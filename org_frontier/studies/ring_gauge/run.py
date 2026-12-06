"""Why ring phi is the same in every present state: the gauge argument against PyPhi.

Run from the repo root: python org_frontier/studies/ring_gauge/run.py [--quick] [--write] [--jobs N]
Hypotheses and predictions: hypotheses.md, predictions.json (the first commit on the study branch), before any of these networks ran.
"""
import argparse
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import config, new_big_phi  # noqa: E402
from pyphi.direction import Direction  # noqa: E402
from pyphi.new_big_phi import evaluate_partition, system_partitions  # noqa: E402

from org_frontier.studies.ring_gauge.laws import tpm  # noqa: E402
from org_frontier.studies.system_phi_from_links.run import build  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
PRED = json.loads((Path(__file__).parent / "predictions.json").read_text())
TOL = 1e-9


def sb(s):
    return "".join(str(int(v)) for v in s)


def run_state(sub, n, want_cuts):
    state = new_big_phi.system_intrinsic_information(sub)
    sia = new_big_phi.sia(sub, system_state=state)
    out = dict(phi=float(sia.phi), c_star=sb(state[Direction.CAUSE].state), e_star=sb(state[Direction.EFFECT].state))
    if want_cuts:
        out["cuts"] = [round(float(evaluate_partition(p, sub, state).phi), 9)
                       for p in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme=config.SYSTEM_PARTITION_TYPE)]
    return out


def run_net(net):
    n = net["n"]
    network = pyphi.Network(np.array(tpm(net["A"], net["b"], net["q"])), cm=np.ones((n, n), dtype=int))
    res = {}
    for key in net["state_list"]:
        sub = pyphi.Subsystem(network, tuple(int(c) for c in key), tuple(range(n)))
        res[key] = run_state(sub, n, want_cuts=(n <= 4))
    return dict(tag=net["tag"], states=res)


def run_hub(h):
    m, k, p, q = h
    n = m + 1
    net = build(m, k, p, q).network
    res = {}
    for i in range(2 ** n):
        x = tuple((i >> j) & 1 for j in range(n))
        sub = pyphi.Subsystem(net, x, tuple(range(n)))
        res[sb(x)] = dict(phi=float(new_big_phi.sia(sub).phi))
    return dict(hub=list(h), states=res)


def spread(vals):
    return max(vals) - min(vals)


def score(res, hubs):
    sc, miss = {}, {}

    def rec(h, ok, lab):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        if ok:
            sc[h][0] += 1
        else:
            miss.setdefault(h, []).append(lab)

    nets = {n["tag"]: n for n in PRED["networks"]}
    for r in res:
        net = nets[r["tag"]]
        st = r["states"]
        phis = [v["phi"] for v in st.values()]
        if net["invertible"]:
            rec("H1", spread(phis) <= TOL, f"{r['tag']} spread={spread(phis):.3e}")
            for key, v in st.items():
                c = net["cells"][key]
                rec("H2", v["c_star"] == c["c_star"] and v["e_star"] == c["e_star"], f"{r['tag']} {key} c*={v['c_star']} pred={c['c_star']} e*={v['e_star']} pred={c['e_star']}")
            if net["n"] <= 4:
                lists = [v["cuts"] for v in st.values()]
                ok = all(len(l) == len(lists[0]) and max(abs(a - b) for a, b in zip(l, lists[0])) <= TOL for l in lists)
                rec("H3", ok, r["tag"])
        else:
            inim = [v["phi"] for k2, v in st.items() if net["cells"][k2]["in_image"]]
            outim = [v["phi"] for k2, v in st.items() if not net["cells"][k2]["in_image"]]
            if len(inim) >= 2:
                rec("H4", spread(inim) <= TOL, f"{r['tag']} in-image spread={spread(inim):.3e}")
            if inim and outim:
                rec("H5", spread(phis) > TOL, f"{r['tag']} all-state spread={spread(phis):.3e}")
    for h in hubs:
        phis = [v["phi"] for v in h["states"].values()]
        rec("C1", spread(phis) > 1e-6, f"hub {h['hub']} spread={spread(phis):.3e}")
    return sc, miss


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    nets = PRED["networks"]
    if a.quick:
        net = next(n for n in nets if n["tag"] == "ring3.0")
        r = run_net(dict(net, state_list=["000", "100", "111"]))
        for key, v in r["states"].items():
            print(f"ring3.0 state={key} phi={v['phi']:.6f} c*={v['c_star']} e*={v['e_star']}")
        return
    if a.jobs > 1:
        with ProcessPoolExecutor(a.jobs) as ex:
            res = list(ex.map(run_net, nets, chunksize=1))
            hubs = list(ex.map(run_hub, [tuple(h) for h in PRED["control_hubs"]], chunksize=1))
    else:
        res = [run_net(n) for n in nets]
        hubs = [run_hub(tuple(h)) for h in PRED["control_hubs"]]
    sc, miss = score(res, hubs)
    for h in sorted(sc):
        print(f"{h}: {sc[h][0]}/{sc[h][1]}")
        for lab in miss.get(h, [])[:6]:
            print("   miss:", lab)
    if a.write:
        out = Path(__file__).parent / "results"
        out.mkdir(exist_ok=True)
        slim = [dict(tag=r["tag"], states={k: dict(phi=v["phi"], c_star=v["c_star"], e_star=v["e_star"], n_cuts=len(v.get("cuts", []))) for k, v in r["states"].items()}) for r in res]
        (out / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), scores=sc, misses=miss, networks=slim, hubs=hubs), separators=(",", ":")))


if __name__ == "__main__":
    main()
