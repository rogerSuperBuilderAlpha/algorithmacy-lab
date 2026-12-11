"""or_sign_jump: locate the sign jump of the all-off Phi of symmetric OR hubs and name its cut.

python -m org_frontier.studies.or_sign_jump.run            # print (CI)
python -m org_frontier.studies.or_sign_jump.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit 131517a8) before this file existed.
"""

import argparse
import json
import os
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402
from pyphi.conf import config  # noqa: E402
from pyphi.partition import system_partitions  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

BRACKETS = {2: (0.40, 0.45), 3: (0.34, 0.36), 4: (0.32, 0.34)}
STEPS = 20
TIE = 1e-12


def form(p):
    return " / ".join(line.strip() for line in str(p).splitlines())


def sub_of(n, eta):
    tpm = input_tpm(table_of((1,) * n, 1), n, eta)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    return pyphi.Subsystem(net, (0,) * (n + 1))


def sia_of(n, eta):
    s = new_big_phi.sia(sub_of(n, eta))
    return float(s.phi), form(s.partition), float(s.normalized_phi)


def full_min(n, eta):
    sub = sub_of(n, eta)
    ss = new_big_phi.system_intrinsic_information(sub)
    sc = []
    for part in system_partitions(sub.node_indices, node_labels=sub.node_labels,
                                  partition_scheme=config.SYSTEM_PARTITION_TYPE):
        e = new_big_phi.evaluate_partition(part, sub, ss)
        sc.append((float(e.normalized_phi), float(e.phi), form(part)))
    mn = min(x[0] for x in sc)
    best = max((x for x in sc if x[0] - mn <= TIE), key=lambda x: x[1])
    return mn, best, len(sc)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    c1 = (abs(sia_of(3, 0.34)[0] - 0.345459) < 5e-7 and abs(sia_of(3, 0.36)[0] + 0.181471) < 5e-7)
    print(f"C1 OR3 all-off 0.345459 at 0.34 and -0.181471 at 0.36: {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")
    rows = {}
    for n, (lo, hi) in BRACKETS.items():
        for _ in range(STEPS):
            mid = (lo + hi) / 2
            if sia_of(n, mid)[0] > 0:
                lo = mid
            else:
                hi = mid
        pa, ca, na = sia_of(n, lo)
        pb, cb, nb = sia_of(n, hi)
        mn, best, npart = full_min(n, hi)
        star = (lo + hi) / 2
        rows[n] = dict(a=lo, b=hi, eta_star=star, phi_a=pa, cut_a=ca, phi_b=pb, cut_b=cb, nphi_b=nb,
                       full_min_nphi=mn, full_min_phi=best[1], full_min_cut=best[2], n_partitions=npart)
        print(f"OR{n} eta*={star:.6f} (n+1)eta*={(n + 1) * star:.4f} phi(a)={pa:.6f} phi(b)={pb:.6f}", flush=True)
        print(f"   cut at a: {ca}\n   cut at b: {cb}", flush=True)
        print(f"   at b reported nphi={nb:.6f} full-search min nphi={mn:.6f} phi={best[1]:.6f} of {npart}: {best[2]}",
              flush=True)
    sc = [(n + 1) * r["eta_star"] for n, r in rows.items()]
    h = {
        "H1": all(r["phi_a"] > 0.2 and r["phi_b"] < -0.1 for r in rows.values()),
        "H2": all(r["cut_a"] != r["cut_b"] for r in rows.values()),
        "H3": all(abs(r["full_min_nphi"] - r["nphi_b"]) <= TIE for r in rows.values()),
        "H4": max(sc) - min(sc) <= 0.02,
    }
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
                 rows={f"OR{n}": r for n, r in rows.items()}), indent=2) + "\n")


if __name__ == "__main__":
    main()
