"""asymmetric_party_memory: two parties with different memory rules on an AND or OR mediator, exact IIT-4.0.

python -m org_frontier.studies.asymmetric_party_memory.run            # print, all 64 cases
python -m org_frontier.studies.asymmetric_party_memory.run --write    # also save results/results.json
python -m org_frontier.studies.asymmetric_party_memory.run --quick    # deterministic only
Hypotheses fixed in hypotheses.md (commit f6663a8c) before this file existed.
"""
import argparse
import json
from pathlib import Path

from org_frontier.studies.asymmetric_party_memory._core import analyze, noisy_tpm

LABELS = ("W", "S", "C")
TOL = 1e-9
PARTY = {
    "copy": lambda s, own: s,
    "and": lambda s, own: s & own,
    "or": lambda s, own: s | own,
    "toggle": lambda s, own: s ^ own,
}
MED = {"AND": lambda w, c: w & c, "OR": lambda w, c: w | c}
NAMES = tuple(PARTY)


def rules(med, rw, rc):
    fw, fc, fm = PARTY[rw], PARTY[rc], MED[med]
    return [lambda x: fw(x[1], x[0]), lambda x: fm(x[0], x[2]), lambda x: fc(x[1], x[2])]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--quick", action="store_true", help="deterministic setting only")
    a = ap.parse_args()
    etas = (0.0,) if a.quick else (0.0, 0.1)
    res = {}
    for eta in etas:
        for med in ("AND", "OR"):
            for rw in NAMES:
                for rc in NAMES:
                    r = analyze(noisy_tpm(rules(med, rw, rc), (eta,) * 3), LABELS)
                    r.update(eta=eta, mediator=med, W_rule=rw, C_rule=rc)
                    res[(eta, med, rw, rc)] = r
                    print(f"eta={eta:.1f} {med} W={rw:<6} C={rc:<6} whole={r['whole_phi']:.6f} "
                          f"core={r['core'] or '-'} core_phi={r['core_phi']:.6f} irr_states={r['n_irreducible']}",
                          flush=True)
    ca = res[(0.0, "AND", "copy", "copy")]
    co = res[(0.0, "OR", "copy", "copy")]
    c1 = abs(ca["whole_phi"] - 2.0) < 1e-6 and ca["core"] == "W+S+C" and abs(co["whole_phi"] - 2.0) < 1e-6
    print(f"C1 copy/copy anchors (AND 2.0 core W+S+C, OR 2.0): {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")
    h = {}
    h["H1"] = all(abs(r["whole_phi"] - res[(e, m, rc, rw)]["whole_phi"]) <= TOL
                  and abs(r["core_phi"] - res[(e, m, rc, rw)]["core_phi"]) <= TOL
                  for (e, m, rw, rc), r in res.items())
    brk = {"AND": "or", "OR": "and"}
    h["H2"] = all(res[(0.0, m, rw, rc)]["whole_phi"] < TOL for m in MED for rw in NAMES for rc in NAMES
                  if brk[m] in (rw, rc))
    safe = {"AND": ("copy", "and"), "OR": ("copy", "or")}
    h["H3"] = all(res[(0.0, m, rw, rc)]["whole_phi"] > TOL for m in MED for rw, rc in
                  [(x, "toggle") for x in safe[m]] + [("toggle", x) for x in safe[m]])
    keep = {"AND": ("copy", "and", "toggle"), "OR": ("copy", "or", "toggle")}
    h["H4"] = all(abs(res[(0.0, m, rw, rc)]["whole_phi"] - res[(0.0, m, "copy", "copy")]["whole_phi"]) <= 1e-9
                  for m in MED for rw in keep[m] for rc in keep[m])
    for m in MED:
        print(f"{m} deterministic whole phi:")
        for rw in NAMES:
            print("   W=" + f"{rw:<6} " + "  ".join(f"C={rc}: {res[(0.0, m, rw, rc)]['whole_phi']:.6f}" for rc in NAMES))
    if not a.quick:
        broken = [(m, rw, rc) for m in MED for rw in NAMES for rc in NAMES if res[(0.0, m, rw, rc)]["whole_phi"] < TOL]
        still = [b for b in broken if res[(0.1,) + b]["whole_phi"] < TOL]
        print(f"forms with whole phi 0 deterministic: {len(broken)}; still 0 at eta=0.1: {len(still)}")
        h["H5"] = len(still) == len(broken)
    else:
        print("(quick: deterministic only; H5 and the noisy half of H1 are scored on the full run)")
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
