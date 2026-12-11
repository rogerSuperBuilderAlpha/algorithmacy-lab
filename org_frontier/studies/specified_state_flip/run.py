"""specified_state_flip: does the specified cause/effect state change at the OR-hub sign jump?

python -m org_frontier.studies.specified_state_flip.run            # print (CI)
python -m org_frontier.studies.specified_state_flip.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit dec397f6) before this file existed.
"""

import argparse
import json
import os
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

# bracket ends (a: Phi > 0, b: Phi < 0) and Phi there, from or_sign_jump (#1382) results/results.json
ENDS = {
    2: (0.4090621948242189, 0.4090622425079347, 0.168373, -0.133213),
    3: (0.35798927307128914, 0.3579892921447755, 0.286324, -0.184431),
    4: (0.3208302688598634, 0.32083028793334967, 0.376047, -0.198410),
}


def look(n, eta):
    tpm = input_tpm(table_of((1,) * n, 1), n, eta)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    sub = pyphi.Subsystem(net, (0,) * (n + 1))
    ss = new_big_phi.system_intrinsic_information(sub)
    return dict(cause="".join(map(str, ss.cause.state)), ii_c=float(ss.cause.intrinsic_information),
                effect="".join(map(str, ss.effect.state)), ii_e=float(ss.effect.intrinsic_information),
                phi=float(new_big_phi.sia(sub).phi))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    R, c1 = {}, True
    for n, (ea, eb, pa, pb) in ENDS.items():
        A, B = look(n, ea), look(n, eb)
        R[n] = dict(a=A, b=B)
        c1 &= abs(A["phi"] - pa) < 5e-7 and abs(B["phi"] - pb) < 5e-7
        for tag, x in (("a", A), ("b", B)):
            print(f"OR{n} {tag} phi={x['phi']:.6f} cause={x['cause']} II_c={x['ii_c']:.9f} "
                  f"effect={x['effect']} II_e={x['ii_e']:.9f}", flush=True)
    print(f"C1 sia reproduces #1382 at a and b: {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")
    ch_c = {n: r["a"]["cause"] != r["b"]["cause"] for n, r in R.items()}
    ch_e = {n: r["a"]["effect"] != r["b"]["effect"] for n, r in R.items()}
    h = {
        "H1": all(ch_c[n] or ch_e[n] for n in R),
        "H2": all(ch_e[n] and not ch_c[n] for n in R),
        "H3": all(abs(r["a"]["ii_c"] - r["b"]["ii_c"]) < 1e-4 and abs(r["a"]["ii_e"] - r["b"]["ii_e"]) < 1e-4
                  for r in R.values()),
    }
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
                 rows={f"OR{n}": r for n, r in R.items()}), indent=2) + "\n")


if __name__ == "__main__":
    main()
