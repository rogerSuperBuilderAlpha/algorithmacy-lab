"""heavy_and_any_cut: is the naive weighted ratio law's failure tied to 'heavy AND any light' rules?

python -m org_frontier.studies.heavy_and_any_cut.run            # print (CI)
python -m org_frontier.studies.heavy_and_any_cut.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit 44437138) before this file existed.
"""

import argparse
import json
import os
import re
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402
from org_frontier.studies.heavy_and_any_cut.naive import predicted  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

HEAVY_AND_ANY = (((3, 1, 1, 1), 4), ((4, 1, 1, 1, 1), 5))
OTHER = (((2, 1, 1, 1), 4),)
ETAS = (0.1, 0.2)


def run_one(w, q, eta):
    n = len(w)
    tpm = input_tpm(table_of(w, q), n, eta)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    s = new_big_phi.sia(pyphi.Subsystem(net, (0,) * (n + 1)))
    return float(s.phi), float(s.cause.phi), " / ".join(x.strip() for x in str(s.partition).splitlines())


def all_lights_split(cut, n):
    return cut.startswith(f"{n} parts: {{SP1," + ",".join(f"P{i}" for i in range(2, n + 1)) + "}")


def single_light(cut, w):
    m = re.match(r"2 parts: \{P(\d+),S", cut) or re.match(r"2 parts: \{S[P\d]*,P(\d+)\}", cut)
    return bool(m) and w[int(m.group(1)) - 1] == 1


def name(w, q):
    return f"({','.join(map(str, w))}) q{q}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    phi, _, cut = run_one((2, 1, 1), 3, 0.1)
    c1 = abs(phi - 0.016637715) < 1e-8 and all_lights_split(cut, 3)
    print(f"C1 (2,1,1) q3 at 0.1 Phi = {phi:.9f}, cut {cut.split(' / ')[0]}: {'PASS' if c1 else 'FAIL'}", flush=True)
    if not c1:
        raise SystemExit("C1 FAILED")
    rows, h1, h2, h3 = [], True, True, True
    for group, rules in (("heavy-and-any", HEAVY_AND_ANY), ("other", OTHER)):
        for w, q in rules:
            for e in ETAS:
                phi, pc, cut = run_one(w, q, e)
                p = predicted(w, q, e)
                split, single = all_lights_split(cut, len(w)), single_light(cut, w)
                if group == "heavy-and-any":
                    h1 &= phi - p > 1e-6
                    h2 &= split
                else:
                    h3 &= abs(phi - p) <= 1e-9 and single
                rows.append(dict(group=group, w=w, q=q, eta=e, phi=phi, naive=p, cause_phi=pc, cut=cut))
                print(f"{name(w, q)} eta={e:.1f} Phi={phi:.9f} naive={p:.9f} ratio={phi / p:.6f} "
                      f"all-lights-split={'yes' if split else 'no'} single-light={'yes' if single else 'no'}", flush=True)
                print(f"   cut: {cut}", flush=True)
    h = {"H1": h1, "H2": h2, "H3": h3}
    for k_, v in h.items():
        print(f"{k_}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        res = Path(__file__).with_name("results")
        res.mkdir(exist_ok=True)
        (res / "results.json").write_text(json.dumps(
            dict(hypotheses={k_: "SUPPORTED" if v else "REFUTED" for k_, v in h.items()}, rows=rows), indent=2) + "\n")


if __name__ == "__main__":
    main()
