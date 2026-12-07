"""flip_point_formula: test a closed-form condition for the OR-hub sign flip point eta*.

python -m org_frontier.studies.flip_point_formula.run            # print (CI)
python -m org_frontier.studies.flip_point_formula.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit fd0b0892) before this file existed.
"""

import argparse
import json
import os
from math import log2
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

# final bisection brackets from or_sign_jump (#1382) results/results.json
BRACKETS = {2: (0.4090621948242189, 0.4090622425079347), 3: (0.35798927307128914, 0.3579892921447755),
            4: (0.3208302688598634, 0.32083028793334967)}


def ii_pair(n, eta):
    q = 1 - (1 - eta) ** n
    off = (1 - q) * log2((1 - q) * 2 ** (n + 1))
    on = q * log2(2 * q / (1 - 2 ** -n))
    return off, on


def eta_star(n):
    lo, hi = 0.05, 0.499
    for _ in range(200):
        m = (lo + hi) / 2
        off, on = ii_pair(n, m)
        if off > on:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def sub_of(n, eta):
    tpm = input_tpm(table_of((1,) * n, 1), n, eta)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    return pyphi.Subsystem(net, (0,) * (n + 1))


def eff(n, eta):
    ss = new_big_phi.system_intrinsic_information(sub_of(n, eta))
    return "".join(map(str, ss.effect.state)), float(ss.effect.intrinsic_information)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    star = {n: eta_star(n) for n in range(2, 8)}
    for n, e in star.items():
        print(f"OR{n} predicted eta*={e:.9f}")
    c1 = all(lo - 1e-7 <= star[n] <= hi + 1e-7 for n, (lo, hi) in BRACKETS.items())
    print(f"C1 predicted eta* inside #1382 brackets for n = 2, 3, 4: {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")
    p_lo = float(new_big_phi.sia(sub_of(5, star[5] - 1e-4)).phi)
    p_hi = float(new_big_phi.sia(sub_of(5, star[5] + 1e-4)).phi)
    print(f"OR5 phi at eta*-1e-4={p_lo:.6f} at eta*+1e-4={p_hi:.6f}", flush=True)
    rows = {}
    h2 = h3 = True
    for n in (5, 6, 7):
        s_lo, ii_lo = eff(n, star[n] - 1e-5)
        s_hi, ii_hi = eff(n, star[n] + 1e-5)
        f = max(ii_pair(n, star[n] - 1e-5))
        rows[n] = dict(eta_star=star[n], state_below=s_lo, ii_below=ii_lo, state_above=s_hi, ii_above=ii_hi,
                       formula_ii_below=f)
        off = "0" * (n + 1)
        on = "1" + "0" * n
        h2 &= s_lo == off and s_hi == on
        h3 &= abs(ii_lo - f) <= 1e-9
        print(f"OR{n} effect state below={s_lo} above={s_hi} II_e below={ii_lo:.12f} formula={f:.12f}", flush=True)
    h = {"H1": p_lo > 0 and p_hi < 0, "H2": h2, "H3": h3}
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
                 eta_star={f"OR{n}": e for n, e in star.items()}, or5_phi=dict(below=p_lo, above=p_hi),
                 rows={f"OR{n}": r for n, r in rows.items()}), indent=2) + "\n")


if __name__ == "__main__":
    main()
