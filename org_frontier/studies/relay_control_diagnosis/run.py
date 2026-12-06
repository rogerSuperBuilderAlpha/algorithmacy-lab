"""Diagnosis of the three_relays failed control: wrong expectation, code bug, or PyPhi early stop?

Run from the repo root: python org_frontier/studies/relay_control_diagnosis/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. If the control fails the run stops without scoring.
"""
import argparse
import json
import sys
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import numpy as np  # noqa: E402
import pyphi  # noqa: E402

from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, gate_c1, labels_for, table_of  # noqa: E402
from org_frontier.studies.delay_quorum.run import delay_tpm  # noqa: E402
from org_frontier.studies.full_search_cut.run import analyse  # noqa: E402
from org_frontier.studies.three_relays import run as tr  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
N = 3
DQ = json.loads((ROOT / "org_frontier/studies/delay_quorum/results/results.json").read_text())["rows"]
DQV = {(r["form"], r["r"], r["d"]): r["whole_phi"] for r in DQ}


def zeros(k):
    return (0,) * (N + 1 + k)


def links(cut_bits):
    return sum(int(c) for c in cut_bits) if cut_bits else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    ctl = dict(d0=DQV[("OR3", 0.0, 0)], d1=DQV[("OR3", 0.0, 1)], d1_r=DQV[("OR3", 0.1, 1)])
    want = dict(d0=3.0, d1=1.0, d1_r=0.729)
    bad = [k for k in want if abs(ctl[k] - want[k]) > 1e-6]
    print("control", {k: round(v, 6) for k, v in ctl.items()}, "FAIL" if bad else "PASS", flush=True)
    out = Path(__file__).with_name("results")
    if bad:
        if args.write:
            out.mkdir(exist_ok=True)
            (out / "results.json").write_text(json.dumps(dict(pyphi_version=version("pyphi"), stopped="control failed", control=ctl), indent=1) + "\n")
        raise SystemExit(f"STOP: control failed {bad}; nothing scored (as pre-registered)")
    d_rows = sorted({r["d"] for r in DQ})
    tpm_equal = {k: bool(np.allclose(tr.relay_tpm(table_of((1, 1, 1), 1), 0.0, (0.0,) * k), delay_tpm(table_of((1, 1, 1), 1), 0.0, k), atol=1e-12, rtol=0))
                 for k in (1, 2, 3)}
    h1 = d_rows == [0, 1, 2]
    print("delay_quorum d rows:", d_rows, "| relay_tpm == delay_tpm at q=0:", tpm_equal, flush=True)
    if args.quick:  # CI: inspection items and the one-relay all-zero state (narrower than the full run)
        print(f"d_rows={d_rows} tpm_equal={all(tpm_equal.values())} k1_phi={tr.phi_at('OR3', 1, 0.0, (0.0,), zeros(1)):.6f}")
        return
    # H2: whole phi at one and two relays vs delay_quorum
    h2 = {}
    for name, quota, r in tr.CELLS:
        for k in (1, 2):
            x = tr.whole_phi(name, quota, r, (0.0,) * k)["whole_phi"]
            h2[f"{name} r={r} k={k}"] = dict(three_relays=x, delay_quorum=DQV[(name, r, k)], ok=abs(x - DQV[(name, r, k)]) <= 1e-6)
            print("H2", f"{name} r={r} k={k}", f"{x:.6f}", f"{DQV[(name, r, k)]:.6f}", flush=True)
    # H3/H4/H5 at the all-zero state, OR3 r = 0
    h345 = {}
    table = table_of((1, 1, 1), 1)
    for k in (1, 2, 3):
        tpm = delay_tpm(table, 0.0, k)  # delay_quorum's own builder
        nn = N + 1 + k
        labels = labels_for(N) + tuple(f"B{j + 1}" for j in range(k))
        net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels)
        sub = pyphi.Subsystem(net, zeros(k), tuple(range(nn)))
        a = analyse(sub, nn)
        h345[k] = dict(phi_delay_tpm=a["pyphi_phi"], full_search_phi=a["full_phi"], pyphi_cut=a["pyphi_cut"], links_cut=links(a["pyphi_cut"]),
                       n_cuts=a["n_cuts"], stop_index=a["stop_index"])
        print("k", k, {x: h345[k][x] for x in ("phi_delay_tpm", "full_search_phi", "links_cut", "n_cuts")}, flush=True)
    wrap3 = tr.phi_at("OR3", 1, 0.0, (0.0, 0.0, 0.0), zeros(3))
    scores = {
        "H1": h1,
        "H2": all(v["ok"] for v in h2.values()),
        "H3": abs(h345[3]["phi_delay_tpm"] - 2.0) <= 1e-6 and abs(wrap3 - h345[3]["phi_delay_tpm"]) <= 1e-6,
        "H4": abs(h345[3]["full_search_phi"] - h345[3]["phi_delay_tpm"]) <= 1e-9,
        "H5": all(h345[k]["links_cut"] == round(h345[k]["phi_delay_tpm"]) and h345[k]["phi_delay_tpm"] > 0 for k in (1, 2, 3)),
    }
    if scores["H1"] and scores["H2"] and scores["H3"] and scores["H4"]:
        verdict = "wrong control expectation"
    elif not scores["H2"] or not scores["H3"]:
        verdict = "code bug"
    elif scores["H2"] and scores["H3"] and not scores["H4"]:
        verdict = "PyPhi early stop"
    else:
        verdict = "unresolved"
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    print("verdict:", verdict)
    if args.write:
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), control=ctl, delay_quorum_d_rows=d_rows, tpm_equal=tpm_equal,
            hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()}, verdict=verdict,
            H2=h2, all_zero_state=h345, wrapper_phi_k3=wrap3), indent=1) + "\n")


if __name__ == "__main__":
    main()
