"""Silent-unit follow-up to shared_flip: does an always-off unit change PyPhi's verdict about the other units?

Run from the repo root: python org_frontier/studies/silent_unit/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. If a control fails the run stops without scoring.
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
from pyphi import new_big_phi  # noqa: E402

from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, gate_c1, labels_for, table_of  # noqa: E402
from org_frontier.studies.noisy_readers import run as base  # noqa: E402
from org_frontier.studies.shared_flip import run as sf  # noqa: E402

N = 3
PAIR = (2, 1)
R = 0.1
LABELS6 = labels_for(N) + ("L", "Z")
REF_WANT, WIRE_WANT = 1.2363795, 0.2906019
EXPECT = {"REF": REF_WANT, "WIRE": WIRE_WANT}


def phi(tpm, labels, state, nodes):
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels)
    return float(new_big_phi.sia(pyphi.Subsystem(net, state, nodes)).phi)


def tpm_iso(variant):
    t5 = base.learner_tpm(*PAIR, R, variant, 0.0)
    t6 = np.zeros((64, 6))
    for s in range(64):
        t6[s, :5] = t5[s & 31]
    return t6


def tpm_gate():
    """P' = S AND (L OR Z); Z always 0."""
    qc, qt = PAIR
    tables = {0: table_of((1, 1, 1), qc), 1: table_of((1, 1, 1), qt)}
    tpm = np.zeros((64, 6))
    for state in range(64):
        s, learner, z = state & 1, (state >> 4) & 1, (state >> 5) & 1
        actual = (state >> 1) & 0b111
        for observed, output in enumerate(tables[learner]):
            d = (actual ^ observed).bit_count()
            tpm[state, 0] += output * R ** d * (1 - R) ** (N - d)
        tpm[state, 1:N + 1] = s * (learner | z)
        tpm[state, 4] = float(learner or (s == 1 and actual == 0b111))
        tpm[state, 5] = 0.0
    return tpm


def compute():
    st5, st6, sub = (0, 0, 0, 0, 1), (0, 0, 0, 0, 1, 0), (0, 1, 2)
    t_ref = base.learner_tpm(*PAIR, R, "and", 0.0)
    out = {"REF": phi(t_ref, base.LABELS, st5, sub)}
    out["WIRE"] = phi(sf.shared_tpm("and", 0.0), sf.LABELS, st6, sub)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    st5, st6, sub = (0, 0, 0, 0, 1), (0, 0, 0, 0, 1, 0), (0, 1, 2)
    ctl = compute()
    for k, want in EXPECT.items():
        ok = abs(ctl[k] - want) <= 1e-6
        print(f"control {k}: {ctl[k]:.7f} vs {want}: {'PASS' if ok else 'FAIL'}", flush=True)
    failed = [k for k, want in EXPECT.items() if abs(ctl[k] - want) > 1e-6]
    if failed:
        if args.write:
            out = Path(__file__).with_name("results")
            out.mkdir(exist_ok=True)
            (out / "results.json").write_text(json.dumps(dict(
                pyphi_version=version("pyphi"), stopped="control failed", control=ctl, failed=failed), indent=1) + "\n")
        raise SystemExit(f"STOP: control failed {failed}; nothing scored (as pre-registered)")
    if args.quick:  # CI: the two controls (narrower than the full run)
        print(f"REF {ctl['REF']:.7f} WIRE {ctl['WIRE']:.7f}")
        return
    v = dict(ctl)
    v["ISO"] = phi(tpm_iso("and"), LABELS6, st6, sub)
    v["GATE"] = phi(tpm_gate(), LABELS6, st6, sub)
    v["WIREE"] = {e: phi(sf.shared_tpm("and", e), sf.LABELS, st6, sub) for e in (0.1, 0.3, 0.5)}
    v["WIRE1"] = phi(sf.shared_tpm("and", 0.5), sf.LABELS, (0, 0, 0, 0, 1, 1), sub)  # amended: e = 0.5 so that N = 1 is reachable
    sub4 = (0, 1, 2, 3)
    v["ORREF"] = phi(base.learner_tpm(*PAIR, R, "or", 0.0), base.LABELS, (0, 0, 0, 0, 0), sub4)  # amended: reachable state
    v["ORWIRE"] = phi(sf.shared_tpm("or", 0.0), sf.LABELS, (0, 0, 0, 0, 0, 0), sub4)
    for k, x in v.items():
        print(k, x if isinstance(x, dict) else f"{x:.7f}", flush=True)
    scores = {
        "H1": abs(v["ISO"] - v["REF"]) <= 1e-6,
        "H2": v["GATE"] < v["REF"] - 1e-6,
        "H3": all(abs(x - v["WIRE"]) <= 1e-9 for x in v["WIREE"].values()),
        "H4": abs(v["WIRE1"] - v["WIREE"][0.5]) > 1e-6,
        "H5": v["ORWIRE"] < v["ORREF"] - 1e-6,
        "H6": abs(v["REF"] - v["ISO"]) <= 1e-6 and v["ISO"] > v["GATE"] > v["WIRE"],
    }
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    # Post-hoc exploration (NOT pre-registered; run after the six outcomes above were seen)
    tr, tw, tg = base.learner_tpm(*PAIR, R, "and", 0.0), sf.shared_tpm("and", 0.0), tpm_gate()
    expl = {}
    for L in (0, 1):
        expl[f"L={L} state 0,0,0,0,L"] = dict(REF=phi(tr, base.LABELS, (0, 0, 0, 0, L), sub),
                                              WIRE=phi(tw, sf.LABELS, (0, 0, 0, 0, L, 0), sub),
                                              GATE=phi(tg, LABELS6, (0, 0, 0, 0, L, 0), sub))
    for st in ((1, 0, 0, 0, 1), (1, 1, 1, 1, 1), (0, 1, 1, 1, 1)):
        expl[f"state {''.join(map(str, st))}"] = dict(REF=phi(tr, base.LABELS, st, sub), WIRE=phi(tw, sf.LABELS, st + (0,), sub))
    for k, x in expl.items():
        print("explore", k, {a: round(b, 7) for a, b in x.items()})
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), post_hoc_exploration=expl, hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()},
            values={k: ({str(a): b for a, b in x.items()} if isinstance(x, dict) else x) for k, x in v.items()}), indent=1) + "\n")


if __name__ == "__main__":
    main()
