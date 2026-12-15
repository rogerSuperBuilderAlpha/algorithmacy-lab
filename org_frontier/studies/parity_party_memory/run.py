"""parity_party_memory: parties with all 16 two-input memory rules under XOR, XNOR and AND mediators.

python -m org_frontier.studies.parity_party_memory.run            # deterministic and eta = 0.1
python -m org_frontier.studies.parity_party_memory.run --write    # also save results/results.json
python -m org_frontier.studies.parity_party_memory.run --quick    # deterministic only
Hypotheses fixed in hypotheses.md (commit fc758c20) before this file existed.
"""
import argparse
import json
from collections import Counter
from pathlib import Path

from org_frontier.studies.parity_party_memory._core import analyze, noisy_tpm

LABELS = ("W", "S", "C")
TOL = 1e-9
MEDS = {"XOR": lambda w, c: w ^ c, "XNOR": lambda w, c: 1 - (w ^ c), "AND": lambda w, c: w & c}
COPY = 0b1010      # h(s, o) = s   (bit index s + 2*o)
TOGGLE = 0b0110    # h(s, o) = s xor o


def h_of(g):
    return lambda s, o: (g >> (s + 2 * o)) & 1


def name(g):
    return "".join(str((g >> i) & 1) for i in range(4))  # h(0,0) h(1,0) h(0,1) h(1,1)


def reads_s(g):
    h = h_of(g)
    return any(h(0, o) != h(1, o) for o in (0, 1))


def flip_s(g):
    h = h_of(g)
    return sum(h(1 - s, o) << (s + 2 * o) for s in (0, 1) for o in (0, 1))


def rules(med, gw, gc):
    m, hw, hc = MEDS[med], h_of(gw), h_of(gc)
    return [lambda x: hw(x[1], x[0]), lambda x: m(x[0], x[2]), lambda x: hc(x[1], x[2])]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--quick", action="store_true", help="deterministic only")
    a = ap.parse_args()
    etas = (0.0,) if a.quick else (0.0, 0.1)
    res = {}
    for eta in etas:
        for med in MEDS:
            for gw in range(16):
                for gc in range(16):
                    r = analyze(noisy_tpm(rules(med, gw, gc), (eta,) * 3), LABELS)
                    r.update(eta=eta, mediator=med, h_W=name(gw), h_C=name(gc))
                    res[(eta, med, gw, gc)] = r
                    print(f"eta={eta:.1f} med={med:<4} hW={name(gw)} hC={name(gc)} whole={r['whole_phi']:.6f} "
                          f"core={r['core'] or '-'} core_phi={r['core_phi']:.6f}", flush=True)
    d = lambda med, gw, gc: res[(0.0, med, gw, gc)]
    c1 = (abs(d("AND", COPY, COPY)["whole_phi"] - 2) < 1e-6 and d("AND", COPY, COPY)["core"] == "W+S+C"
          and abs(d("XOR", COPY, COPY)["whole_phi"] - 0.5) < 1e-6 and abs(d("XNOR", COPY, COPY)["whole_phi"] - 0.5) < 1e-6
          and abs(d("AND", TOGGLE, TOGGLE)["whole_phi"] - 2) < 1e-6 and d("AND", COPY, TOGGLE)["whole_phi"] < 1e-6)
    print(f"C1 anchors (AND copy 2.0 W+S+C, XOR/XNOR copy 0.5, AND toggle/toggle 2.0, AND copy/toggle 0): "
          f"{'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")
    h = {}
    h["H1"] = all(v["whole_phi"] < TOL for (e, m, gw, gc), v in res.items() if not (reads_s(gw) and reads_s(gc)))
    both = [(gw, gc) for gw in range(16) for gc in range(16) if reads_s(gw) and reads_s(gc)]
    for med in MEDS:
        vals = [d(med, gw, gc)["whole_phi"] for gw, gc in both]
        cnt = Counter(round(v, 6) for v in vals)
        print(f"det {med}: both parties read S ({len(both)} pairs): max {max(vals):.6f}, zero {sum(v < TOL for v in vals)}, "
              f"values {dict(sorted(cnt.items()))}")
    par_max = max(d(m, gw, gc)["whole_phi"] for m in ("XOR", "XNOR") for gw in range(16) for gc in range(16))
    above = sorted({(name(gw), name(gc)) for m in ("XOR",) for gw in range(16) for gc in range(16)
                    if d(m, gw, gc)["whole_phi"] > 0.5 + TOL})
    print(f"det parity max whole phi: {par_max:.6f}; XOR pairs above 0.5: {len(above)} {above[:12]}")
    h["H2"] = par_max <= 0.5 + TOL
    h["H3"] = all(abs(res[(e, "XOR", gw, gc)]["whole_phi"] - res[(e, "XNOR", flip_s(gw), flip_s(gc))]["whole_phi"]) <= TOL
                  for e in etas for gw in range(16) for gc in range(16))
    xz = [(name(gw), name(gc)) for gw, gc in both if d("XOR", gw, gc)["whole_phi"] < TOL]
    print(f"det XOR both-read-S pairs with whole phi 0: {len(xz)}/144 {xz[:12]}")
    h["H4"] = not xz
    tt = {m: d(m, TOGGLE, TOGGLE)["whole_phi"] for m in MEDS}
    print("det toggle/toggle: " + ", ".join(f"{m} {v:.6f}" for m, v in tt.items()))
    if not a.quick:
        zero = [k for k, v in res.items() if k[0] == 0.0 and v["whole_phi"] < TOL]
        resc = [k for k in zero if res[(0.1,) + k[1:]]["whole_phi"] > TOL]
        print(f"eta=0.1: deterministic-zero forms {len(zero)}, rescued by noise {len(resc)} "
              f"{[(m, name(gw), name(gc)) for _, m, gw, gc in resc[:12]]}")
        h["H5"] = not resc
        for med in MEDS:
            vals = [res[(0.1, med, gw, gc)]["whole_phi"] for gw, gc in both]
            print(f"eta=0.1 {med}: both-read-S max {max(vals):.6f}, zero {sum(v < TOL for v in vals)}")
    else:
        print("(quick: deterministic only; H5 and the noisy half of H1/H3 are scored on the full run)")
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write and not a.quick:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
            rows=list(res.values())), indent=2) + "\n")


if __name__ == "__main__":
    main()
