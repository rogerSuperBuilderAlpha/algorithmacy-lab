"""Exclusive-set clause and three-clause rule on one-sided five-party rules (see hypotheses.md).

Run from the repo root: python org_frontier/studies/exclusive_set_one_sided/run.py [--quick] [--write] [--jobs N]
The 128 one-sided rules drawn with seed 0 by the same procedure as five_party_ties.sample.
Hypotheses were fixed before any run of this script.
"""
import argparse, itertools, json, os, random, sys, time, warnings
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
warnings.filterwarnings("ignore")

import pyphi  # noqa: E402
from org_frontier.classifier.classifier import cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.tie_aware.numbering import tie_table  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
EPS = 1e-9
N_PARTIES = 5
PERMS = list(itertools.permutations(range(N_PARTIES)))
FEATS = [(a, b) for a in range(N_PARTIES) for b in range(a + 1, N_PARTIES)]
FULL = frozenset(range(N_PARTIES))
CACHE = Path(os.environ.get("ESOS_CACHE", "/workspace/gaps-notes/esos_cache"))


def bit(m, x):
    return (m >> x) & 1


def pivotal(m):
    out = []
    for a in (0, (1 << N_PARTIES) - 1):
        base = bit(m, a)
        out.append(all(bit(m, a ^ (1 << i)) != base for i in range(N_PARTIES)))
    return out


def one_sided_rules():
    """The 128 one-sided rules of five_party_ties, seed 0, same procedure."""
    rng, seen = random.Random(0), set()
    consensus = (0, (1 << N_PARTIES) - 1)
    while len(seen) < 128:
        a = rng.choice(consensus)
        v = rng.randint(0, 1)
        m = rng.getrandbits(32)
        m = (m & ~(1 << a)) | (v << a)
        for i in range(N_PARTIES):
            j = a ^ (1 << i)
            m = (m & ~(1 << j)) | ((1 - v) << j)
        if sum(pivotal(m)) == 1:
            seen.add(m)
    return sorted(seen)


def rules_of(m):
    return [lambda x: x[5]] * N_PARTIES + [
        lambda x, m=m: bit(m, sum(x[i] << i for i in range(N_PARTIES)))
    ]


def moved(c, p):
    new = [0] * 6
    for i in range(N_PARTIES):
        new[p[i]] = (c >> i) & 1
    new[5] = (c >> 5) & 1
    return sum(b << i for i, b in enumerate(new))


def bits5(c):
    return tuple((c >> i) & 1 for i in range(N_PARTIES))


def bitS(c):
    return (c >> 5) & 1


def support(s):
    return frozenset(i for i in range(N_PARTIES) if s[i])


def feat_vec(p):
    return tuple(p[a] < p[b] for a, b in FEATS)


def min_feature_set(verdict):
    for r in range(len(FEATS) + 1):
        for S in itertools.combinations(range(len(FEATS)), r):
            seen, ok = {}, True
            for p, val in zip(PERMS, verdict):
                key = tuple(feat_vec(p)[i] for i in S)
                if seen.setdefault(key, val) != val:
                    ok = False
                    break
            if ok:
                return frozenset(FEATS[i] for i in S)
    return None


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
    if plus_u.isdisjoint(minus_u):
        plus, minus = plus_u, minus_u
        return plus, minus, k_bipartite(plus, minus), "disjoint_union"
    left_plus, left_minus = plus_u - minus_u, minus_u - plus_u
    if left_plus and left_minus:
        return left_plus, left_minus, k_bipartite(left_plus, left_minus), "exclusive_set"
    plus, minus = sides_intersection(mins, in_b)
    return plus, minus, k_bipartite(plus, minus), "intersection"


def relevant_strings(ties, binding):
    causes = list(dict.fromkeys(t[0] for t in ties))
    use0 = any(bitS(c) == 0 for c in causes)
    trel = [c for c in causes if bitS(c) == (0 if use0 else 1)]
    strings = sorted({bits5(c) for c in trel})
    in_b = {bits5(c) for c in trel if c in binding}
    return strings, in_b


def in_scope(st):
    causes = [t[0] for t in st["ties"]]
    binding = frozenset(t[0] for t in st["ties"] if t[2] > EPS)
    return len(set(causes)) >= 2 and bool(binding)


def is_complete_bipartite(edges):
    if not edges:
        return True
    V = {x for e in edges for x in e}
    ev = {tuple(sorted(e)) for e in edges}
    adj = {v: set() for v in V}
    for a in V:
        for b in V:
            if a < b and tuple(sorted((a, b))) not in ev:
                adj[a].add(b)
                adj[b].add(a)
    parts, seen = [], set()
    for v in V:
        if v in seen:
            continue
        stack = [v]
        comp = set()
        while stack:
            x = stack.pop()
            if x in comp:
                continue
            comp.add(x)
            seen.add(x)
            stack.extend(adj[x] - comp)
        parts.append(comp)
    if len(parts) != 2:
        return False
    A, B = parts
    return ev == {tuple(sorted((a, b))) for a in A for b in B}


def analyse_state(st):
    ties = st["ties"]
    causes = list(dict.fromkeys(t[0] for t in ties))
    binding = frozenset(t[0] for t in ties if t[2] > EPS)
    winners, verdict = [], []
    for p in PERMS:
        pick = min(causes, key=lambda c: moved(c, p))
        winners.append(bits5(pick))
        verdict.append(pick in binding)
    possible = frozenset(winners)
    strings, in_b = relevant_strings(ties, binding)
    mins = frozenset(support_minimal(strings))
    plus_u, minus_u = sides_union(mins, in_b)
    plus, minus, predicted, clause = three_clause(plus_u, minus_u, mins, in_b)
    raw = min_feature_set(verdict)
    actual = frozenset(tuple(sorted(e)) for e in raw) if raw is not None else None
    return dict(
        state=st["state"],
        ties=ties,
        n_true=sum(verdict),
        winners_eq_minimal=possible == mins,
        disjoint=plus_u.isdisjoint(minus_u),
        clause=clause,
        edges_eq=actual is not None and predicted == actual,
        plus=sorted(plus),
        minus=sorted(minus),
        plus_union=sorted(plus_u),
        minus_union=sorted(minus_u),
        both_sides=bool(plus) and bool(minus),
        always_true=all(verdict),
        never=not any(verdict),
        n_edges=len(actual) if actual is not None else None,
        type_ok=actual is not None and is_complete_bipartite(actual),
        actual=sorted(tuple(e) for e in actual) if actual is not None else None,
        predicted=sorted(tuple(e) for e in predicted),
    )


def is_all_five(row):
    pu, mu = set(row["plus_union"]), set(row["minus_union"])
    # Explicit bool(): a raw "and"/"or" can return a set (see exclusive_set_five_party).
    return bool((pu == FULL and 0 < len(mu) < 5) or (mu == FULL and 0 < len(pu) < 5))


def is_exclusive_set_shape(row):
    pu, mu = set(row["plus_union"]), set(row["minus_union"])
    return (not pu.isdisjoint(mu)) and bool(pu - mu) and bool(mu - pu)


def job(m):
    CACHE.mkdir(parents=True, exist_ok=True)
    dest = CACHE / f"{m}.json"
    if dest.exists():
        return json.loads(dest.read_text())
    rules = rules_of(m)
    table = tie_table(tpm_from_rules(rules), cm_from_rules(rules))
    rec = dict(m=m, effect_ties=False, states=[])
    try:
        rec["effect_ties"] = any(len({t[1] for t in st["ties"]}) > 1 for st in table)
        if rec["effect_ties"]:
            dest.write_text(json.dumps(rec))
            return rec
        for st in table:
            if in_scope(st):
                rec["states"].append(analyse_state(st))
    except ValueError:
        rec["effect_ties"] = True
        rec["states"] = []
    dest.write_text(json.dumps(rec))
    return rec


def score_records(recs):
    n_states = n_w = n_e = n_t = n_h4 = n_overlap = n_h5 = 0
    n_effect = n_excl = n_mixed = n_always = n_never = 0
    clauses = {}
    graphs = {}
    for rec in recs:
        if rec["effect_ties"]:
            n_effect += 1
            continue
        for row in rec["states"]:
            n_states += 1
            n_w += int(row["winners_eq_minimal"])
            n_e += int(row["edges_eq"])
            n_t += int(row["type_ok"])
            clauses[row["clause"]] = clauses.get(row["clause"], 0) + 1
            used_int = row["clause"] == "intersection"
            all5 = is_all_five(row)
            n_h4 += int(used_int == all5)
            if is_exclusive_set_shape(row):
                n_excl += 1
            if not row["always_true"] and not row["never"]:
                n_mixed += 1
            n_always += int(row["always_true"])
            n_never += int(row["never"])
            if not row["disjoint"]:
                n_overlap += 1
                n_h5 += int(is_exclusive_set_shape(row) or all5)
            if row["actual"] is not None:
                key = f"e{row['n_edges']}"
                graphs[key] = graphs.get(key, 0) + 1
    return dict(
        rules=len(recs),
        effect_tie_rules=n_effect,
        states_in_scope=n_states,
        h1_winners_eq_minimal=n_w,
        h2_edges_eq=n_e,
        h3_type_ok=n_t,
        h4_intersection_iff_all_five=n_h4,
        overlapping_states=n_overlap,
        h5_overlap_is_known_shape=n_h5,
        exclusive_set_overlaps=n_excl,
        mixed_verdicts=n_mixed,
        always_binding=n_always,
        never_binding=n_never,
        clauses=clauses,
        graphs=graphs,
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=3)
    a = ap.parse_args()
    masks = one_sided_rules()
    print(f"rules {len(masks)}; jobs {a.jobs}; first {masks[0]}; last {masks[-1]}")
    if a.quick:
        return
    t0 = time.time()
    with Pool(a.jobs) as pool:
        recs = pool.map(job, masks, chunksize=1)
    seconds = time.time() - t0
    recs = sorted(recs, key=lambda r: r["m"])
    sc = score_records(recs)
    sc["seconds"] = round(seconds, 2)
    sc["h6_exclusive_set_appears"] = sc["exclusive_set_overlaps"] >= 1
    sc["h7_mixed_verdict_appears"] = sc["mixed_verdicts"] >= 1
    print(json.dumps(sc, indent=2))
    if a.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(
            json.dumps(dict(records=recs, seconds=seconds, rules=masks))
        )
        (HERE / "results" / "score.json").write_text(json.dumps(sc, indent=2) + "\n")
    print(f"total {seconds:.0f} s")


if __name__ == "__main__":
    main()
