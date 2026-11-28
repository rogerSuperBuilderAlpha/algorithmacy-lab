"""Score hypotheses H1-H6 of default_flag from results/results.json."""
import itertools, json
from collections import Counter
from pathlib import Path
import sys

HERE = Path(__file__).parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from org_frontier.tie_aware.numbering import default_phi_under, numbering_flag  # noqa: E402

PERMS = list(itertools.permutations(range(4)))
PERMS5 = [tuple(p) + (4,) for p in PERMS]


def main():
    res = json.loads((HERE / "results" / "results.json").read_text())
    eps = res["phi_eps"]
    src = json.loads((ROOT / "org_frontier/studies/lockstep_four_parties/results/results.json").read_text())["rows"]
    row = {r["rep"]: r for r in src}
    flags = {c["rep"]: numbering_flag(c["table"], PERMS5, 5, eps) for c in res["part_a"]}
    tables = {c["rep"]: c["table"] for c in res["part_a"]}
    direct = {}
    for r in res["part_b"]:
        direct[(r["rep"], r["perm"])] = r["phi_default"]
    held = res["held"]
    verdict_ok = phi_ok = 0
    label_ok = 0
    for rep in held:
        n_direct = 0
        for k in range(24):
            m = default_phi_under(tables[rep], PERMS5[k], 5)
            d = direct[(rep, k)]
            verdict_ok += (m > eps) == (d > eps)
            phi_ok += abs(m - d) < 1e-6
            n_direct += d > eps
        label_ok += (0 < n_direct < 24) == flags[rep]["sensitive"]
    sens = sum(f["sensitive"] for f in flags.values())
    every = [r for r in flags if row[r]["phi_every"] > eps]
    every_sens = sum(flags[r]["sensitive"] for r in every)
    dist = Counter(f["binds_count"] for f in flags.values())
    out = dict(scored=dict(
        held_classes=len(held), held_tables=len(held) * 24, verdict_match=verdict_ok, phi_match_1e6=phi_ok,
        label_match=label_ok, classes=len(flags), sensitive=sens, share_sensitive=round(sens / len(flags), 6),
        every_tie_classes=len(every), every_tie_sensitive=every_sens, part_a_seconds=res["part_a_seconds"]),
        post_hoc=dict(binds_count_distribution={str(k): v for k, v in sorted(dist.items())}))
    (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
