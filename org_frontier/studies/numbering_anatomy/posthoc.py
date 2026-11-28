"""Score hypotheses H1-H6 of numbering_anatomy. Reads results/results.json and default_tie_rule's stored results."""
import json, sys, itertools
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[2]
PERMS = list(itertools.permutations(range(4)))
EPS = 1e-6  # classifier PHI_EPS is read from the results file below


def moved(c, p):
    """Cause-state index after renaming with permutation p: bit m goes to bit p[m] (party bits only; S stays bit 4)."""
    bits = [(c >> i) & 1 for i in range(5)]
    new = [0] * 5
    for m in range(4):
        new[p[m]] = bits[m]
    new[4] = bits[4]
    return sum(b << i for i, b in enumerate(new))


def predict(cls, k, eps):
    p = PERMS[k]
    best = 0.0
    for st in cls["states"]:
        assert st["n_effect_ties"] == 1
        pick = min(st["ties"], key=lambda t: moved(t[0], p))
        best = max(best, pick[2])
    return best


def main():
    res = json.loads((HERE / "results" / "results.json").read_text())
    eps = res["phi_eps"]
    classes = {c["rep"]: c for c in res["classes"]}
    stored = json.loads((ROOT / "org_frontier/studies/default_tie_rule/results/results.json").read_text())
    rows = {}
    for r in stored["part_b"]:
        rows[(r["rep"], r["perm"])] = r["phi_default"]
    sample = stored["sample"]

    # H1 / H2 on the 48 stored classes
    verdict_ok = phi_ok = 0
    count_ok = 0
    sample_counts = {}
    for rep in sample:
        c = classes[rep]
        n_model = 0
        for k in range(24):
            m = predict(c, k, eps)
            s = rows[(rep, k)]
            verdict_ok += (m > eps) == (s > eps)
            phi_ok += abs(m - s) < 1e-6
            n_model += m > eps
        n_stored = sum(rows[(rep, k)] > eps for k in range(24))
        sample_counts[rep] = (n_model, n_stored)
        count_ok += n_model == n_stored

    def anatomy(c):
        allbind = partial = False
        for st in c["states"]:
            ph = [t[2] > eps for t in st["ties"]]
            if all(ph):
                allbind = True
            elif any(ph):
                partial = True
        return allbind, partial

    sens = [r for r in sample if 0 < sample_counts[r][1] < 24]
    never = [r for r in sample if sample_counts[r][1] == 0]
    allb_in_sample = [r for r in sample if anatomy(classes[r])[0]]
    h3a = sum(anatomy(classes[r])[1] for r in sens)
    h3b = sum(sample_counts[r][1] == 24 for r in allb_in_sample)
    h4a = sum(not anatomy(classes[r])[0] for r in never)
    h4b = sum(anatomy(classes[r])[1] for r in never)

    # H5 / H6 on all 128 (model)
    counts = {}
    for rep, c in classes.items():
        counts[rep] = sum(predict(c, k, eps) > eps for k in range(24))
    dist = Counter(counts.values())
    n_sens = sum(1 for v in counts.values() if 0 < v < 24)
    n_never = sum(1 for v in counts.values() if v == 0)
    n_even = sum(1 for v in counts.values() if v % 2 == 0)

    # post hoc: anatomy classes over all 128
    cat = Counter()
    for rep, c in classes.items():
        a, p = anatomy(c)
        cat[("allbind" if a else "no_allbind", "partial" if p else "no_partial", "count=24" if counts[rep] == 24 else "count=0" if counts[rep] == 0 else "mixed")] += 1
    out = dict(
        scored=dict(
            tables=len(sample) * 24, verdict_match=verdict_ok, phi_match_1e6=phi_ok,
            classes_count_match=count_ok, sensitive_classes_sample=len(sens), never_classes_sample=len(never),
            sensitive_with_partial_state=h3a, allbind_classes_sample=len(allb_in_sample), allbind_binding_24=h3b,
            never_without_allbind=h4a, never_with_partial=h4b,
            classes_all=len(classes), sensitive_all=n_sens, never_all=n_never, even_counts_all=n_even,
            sia_calls_model=sum(c["sia_calls"] for c in classes.values()),
        ),
        post_hoc=dict(
            count_distribution_all={str(k): v for k, v in sorted(dist.items())},
            anatomy_all={"|".join(k): v for k, v in sorted(cat.items())},
        ),
    )
    (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
