"""Post-hoc (after seeing results.json, not pre-registered): is whole Φ = (1 − η)^n · W(0, ε) for ε > η?

W(0, ε) is the whole Φ with no reading noise and party flip rate ε. Run: python .../posthoc.py --write
"""
import argparse
import json
import sys
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from org_frontier.studies.swap_state_switch.run import HERE, REL, close, states_phi  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    res = json.loads((HERE / "results" / "results.json").read_text())
    rows = res["law_rows"]
    cases = sorted({(r["form"], 0.0, r["eps"]) for r in rows})
    with Pool(min(len(cases), 8)) as pool:
        W0 = {(c[0], c[2]): x["whole_phi"] for c, x in zip(cases, pool.map(states_phi, cases, chunksize=1))}
    out = []
    for r in rows:
        pred = (1 - r["eta"]) ** r["n"] * W0[(r["form"], r["eps"])]
        out.append(dict(form=r["form"], eta=r["eta"], eps=r["eps"], whole=r["whole"], law_hit=r["hit"], new_value=pred,
                        new_hit=close(r["whole"], pred)))
        print(f"{r['form']} eta={r['eta']} eps={r['eps']} whole={r['whole']:.9f} (1-eta)^n*W(0,eps)={pred:.9f} "
              f"{'hit' if out[-1]['new_hit'] else 'MISS'} swap-law {'hit' if r['hit'] else 'miss'}")
    print(f"new form hits {sum(o['new_hit'] for o in out)} of {len(out)}; swap law hits {sum(o['law_hit'] for o in out)} of {len(out)}")
    # the same form against the ten misses of the earlier study noise_swap (eta < eps, law missed)
    prior = json.loads((HERE.parent / "noise_swap" / "results" / "results.json").read_text())["law_rows"]
    miss = [r for r in prior if r["eta"] < r["eps"] and not r["ok"]]
    pc = sorted({(r["form"], 0.0, r["eps"]) for r in miss})
    with Pool(min(len(pc), 8)) as pool:
        P0 = {(c[0], c[2]): x["whole_phi"] for c, x in zip(pc, pool.map(states_phi, pc, chunksize=1))}
    prior_out = []
    for r in miss:
        pred = (1 - r["eta"]) ** r["n"] * P0[(r["form"], r["eps"])]
        prior_out.append(dict(form=r["form"], eta=r["eta"], eps=r["eps"], whole=r["whole"], new_value=pred, new_hit=close(r["whole"], pred)))
        print(f"noise_swap miss {r['form']} eta={r['eta']} eps={r['eps']} whole={r['whole']:.9f} new form={pred:.9f} "
              f"{'hit' if prior_out[-1]['new_hit'] else 'MISS'}")
    print(f"noise_swap misses explained {sum(o['new_hit'] for o in prior_out)} of {len(prior_out)}")
    if args.write:
        (HERE / "results" / "posthoc.json").write_text(json.dumps(dict(
            w0={f"{k[0]}@{k[1]}": v for k, v in sorted(W0.items())}, rows=out, noise_swap_misses=prior_out), indent=1) + "\n")


if __name__ == "__main__":
    main()
