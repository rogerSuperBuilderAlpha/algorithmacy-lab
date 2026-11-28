"""Score the hypotheses of flip_helper from results/results.json. Run: python org_frontier/studies/flip_helper/score.py [--write]"""
import json, sys
from pathlib import Path

HERE = Path(__file__).parent
EPS = 1e-9
TOL = 1e-6


def score():
    r = json.loads((HERE / "results" / "results.json").read_text())
    direct = {(d["k"], d["perm"]): d["phi_default"] for d in r["directs"]}
    out = dict(n_networks=len(r["tables"]))
    for kind, name in (("form", "h1"), ("rand3", "h2"), ("rand4", "h3")):
        tot = ok_v = ok_p = 0
        for t in r["tables"]:
            if t["kind"] != kind or t["effect_ties"]:
                continue
            for pi, ph in enumerate(t["flip"]):
                d = direct[(t["k"], pi)]
                tot += 1
                ok_v += (ph > EPS) == (d > EPS)
                ok_p += abs(ph - d) <= TOL
        out[name] = dict(checks=tot, verdict_equal=ok_v, phi_equal=ok_p)
    ok = [t for t in r["tables"] if not t["effect_ties"]]
    base = [t["k"] for t in ok if t["flag_noflip"]["sensitive"]]
    withf = [t["k"] for t in ok if t["flag_with_flips"]["sensitive"]]
    out["h4_noflip_sensitive"] = len(base)
    out["h4_still_sensitive"] = len([k for k in base if k in withf])
    out["h5_only_with_flips"] = len([k for k in withf if k not in base])
    out["h5_only_with_flips_ids"] = [k for k in withf if k not in base]
    out["h6_applicable"] = len(ok)
    out["h7_direct_seconds"] = round(r["t_direct"])
    out["h7_tables_seconds"] = round(r["t_tables"])
    return out


if __name__ == "__main__":
    s = score()
    print(json.dumps(s, indent=1))
    if "--write" in sys.argv:
        (HERE / "results" / "score.json").write_text(json.dumps(s, indent=1))
