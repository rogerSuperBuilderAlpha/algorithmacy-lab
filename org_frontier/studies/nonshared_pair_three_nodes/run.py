"""Three-clause pair-set rule on a fresh three-node sample (see hypotheses.md).

Run from the repo root: python org_frontier/studies/nonshared_pair_three_nodes/run.py [--quick] [--write] [--jobs N]
Seed 6103, 1,000 networks. No analysis of this seed was done before the hypotheses commit.
"""
import argparse, itertools, json, os, random, sys, time, warnings
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "org_frontier" / "studies" / "flag_beyond_family"))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
warnings.filterwarnings("ignore")

import pyphi  # noqa: E402

import run as FB  # noqa: E402  (flag_beyond_family/run.py: random_rules)
from org_frontier.classifier.classifier import cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.tie_aware.numbering import move_state, tie_table  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
EPS = 1e-9
PERMS = list(itertools.permutations(range(3)))
FEATS = [(0, 1), (0, 2), (1, 2)]
N = 1000
SEED = 6103


def nets(seed):
    rng = random.Random(seed)
    return [FB.random_rules(3, rng) for _ in range(N)]


def bits3(c):
    return tuple((c >> m) & 1 for m in range(3))


def support(s):
    return frozenset(i for i in range(3) if s[i])


def feat_vec(p):
    return tuple(p[a] < p[b] for a, b in FEATS)


def min_feature_set(verdict):
    for r in range(4):
        for S in itertools.combinations(range(3), r):
            seen, ok = {}, True
            for p, val in zip(PERMS, verdict):
                key = tuple(feat_vec(p)[i] for i in S)
                if seen.setdefault(key, val) != val:
                    ok = False
                    break
            if ok:
                return frozenset(FEATS[i] for i in S)


def support_minimal(strings):
    out = []
    for s in strings:
        sup = support(s)
        if any(t != s and support(t) < sup for t in strings):
            continue
        out.append(s)
    return out


def sides_union(mins, in_b):
    plus, minus = set(), set()
    for s in mins:
        (plus if s in in_b else minus).update(support(s))
    return frozenset(plus), frozenset(minus)


def sides_intersection(mins, in_b):
    plus_sets = [support(s) for s in mins if s in in_b]
    minus_sets = [support(s) for s in mins if s not in in_b]
    plus = plus_sets[0].intersection(*plus_sets[1:]) if plus_sets else set()
    minus = minus_sets[0].intersection(*minus_sets[1:]) if minus_sets else set()
    return frozenset(plus), frozenset(minus)


def k_bipartite(plus, minus):
    return frozenset(tuple(sorted((a, b))) for a in plus for b in minus if a != b)


def three_clause(plus_u, minus_u, mins, in_b):
    """Return (plus, minus, predicted, clause_name)."""
    disjoint = plus_u.isdisjoint(minus_u)
    if disjoint:
        plus, minus = plus_u, minus_u
        return plus, minus, k_bipartite(plus, minus), "disjoint_union"
    if len(plus_u) == 2 and len(minus_u) == 2 and len(plus_u & minus_u) == 1:
        plus, minus = plus_u - minus_u, minus_u - plus_u
        return plus, minus, k_bipartite(plus, minus), "exclusive_pair"
    plus, minus = sides_intersection(mins, in_b)
    return plus, minus, k_bipartite(plus, minus), "intersection"


def in_scope(st):
    causes = [t[0] for t in st["ties"]]
    binding = frozenset(t[0] for t in st["ties"] if t[2] > EPS)
    return len(set(causes)) >= 2 and bool(binding)


def analyse_state(st):
    ties = st["ties"]
    causes = list(dict.fromkeys(t[0] for t in ties))
    binding = frozenset(t[0] for t in ties if t[2] > EPS)
    winners, verdict = [], []
    for p in PERMS:
        pick = min(causes, key=lambda c: move_state(c, p, 3))
        winners.append(bits3(pick))
        verdict.append(pick in binding)
    possible = frozenset(winners)
    strings = sorted({bits3(c) for c in causes})
    in_b = {bits3(c) for c in causes if c in binding}
    mins = frozenset(support_minimal(strings))
    plus_u, minus_u = sides_union(mins, in_b)
    plus, minus, predicted, clause = three_clause(plus_u, minus_u, mins, in_b)
    actual = frozenset(tuple(sorted(e)) for e in min_feature_set(verdict))
    n_edges = len(actual)
    share_ok = n_edges <= 1 or (
        n_edges == 2 and len({x for e in actual for x in e}) == 3
    )
    return dict(
        state=st["state"],
        ties=ties,
        n_true=sum(verdict),
        winners_eq_minimal=possible == mins,
        disjoint=plus_u.isdisjoint(minus_u),
        clause=clause,
        edges_eq=predicted == actual,
        plus=sorted(plus),
        minus=sorted(minus),
        plus_union=sorted(plus_u),
        minus_union=sorted(minus_u),
        both_sides=bool(plus) and bool(minus),
        always_true=all(verdict),
        never=not any(verdict),
        n_edges=n_edges,
        type_ok=share_ok and n_edges <= 2,
        actual=sorted(tuple(e) for e in actual),
        predicted=sorted(tuple(e) for e in predicted),
    )


def job(k):
    rules = nets(SEED)[k]
    table = tie_table(tpm_from_rules(rules), cm_from_rules(rules))
    rec = dict(k=k, effect_ties=False, states=[])
    try:
        rec["effect_ties"] = any(len({t[1] for t in st["ties"]}) > 1 for st in table)
        if rec["effect_ties"]:
            return rec
        for st in table:
            if in_scope(st):
                rec["states"].append(analyse_state(st))
        rec["binds"] = 0
        for p in PERMS:
            ok = False
            for st in table:
                if not in_scope(st):
                    continue
                causes = [t[0] for t in st["ties"]]
                binding = frozenset(t[0] for t in st["ties"] if t[2] > EPS)
                if min(causes, key=lambda c: move_state(c, p, 3)) in binding:
                    ok = True
                    break
            rec["binds"] += int(ok)
    except ValueError:
        rec["effect_ties"] = True
        rec["states"] = []
    return rec


def score_records(recs):
    n_states = n_w = n_e = n_t = 0
    h4_has = h4_ok = h5_has = h5_ok = h6_has = h6_ok = 0
    n_effect = 0
    n_sens = 0
    clauses = {}
    for rec in recs:
        if rec["effect_ties"]:
            n_effect += 1
            continue
        has_always = has_both = False
        for row in rec["states"]:
            n_states += 1
            n_w += int(row["winners_eq_minimal"])
            n_e += int(row["edges_eq"])
            n_t += int(row["type_ok"])
            clauses[row["clause"]] = clauses.get(row["clause"], 0) + 1
            if row["always_true"]:
                has_always = True
            if row["both_sides"]:
                has_both = True
        binds = rec.get("binds", 0)
        sensitive = 0 < binds < 6
        if sensitive:
            n_sens += 1
            h4_has += 1
            h4_ok += int(has_both)
        if has_always:
            h5_has += 1
            h5_ok += int(binds == 6)
        if (not has_always) and (not has_both):
            h6_has += 1
            h6_ok += int(binds == 0)
    return dict(
        networks=len(recs),
        effect_tie_networks=n_effect,
        states_in_scope=n_states,
        h1_winners_eq_minimal=n_w,
        h2_edges_eq=n_e,
        h3_type_ok=n_t,
        h4_sensitive_networks=h4_has,
        h4_has_both_sides=h4_ok,
        h5_always_true_networks=h5_has,
        h5_all_bind=h5_ok,
        h6_neither_networks=h6_has,
        h6_never_bind=h6_ok,
        n_sensitive=n_sens,
        clauses=clauses,
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    jobs = list(range(N))
    print(f"seed {SEED}; networks {N}; jobs {len(jobs)}")
    if a.quick:
        return
    t0 = time.time()
    with Pool(a.jobs) as pool:
        recs = pool.map(job, jobs, chunksize=10)
    seconds = time.time() - t0
    sc = score_records(recs)
    sc["seconds"] = round(seconds, 2)
    print(json.dumps(sc, indent=2))
    if a.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(
            json.dumps(dict(records=recs, seconds=seconds, seed=SEED))
        )
        (HERE / "results" / "score.json").write_text(json.dumps(sc, indent=2) + "\n")
    print(f"total {seconds:.0f} s")


if __name__ == "__main__":
    main()
