"""Three-group scoring on one-sided rules (see hypotheses.md).

Run from the repo root:
  python org_frontier/studies/three_group_fresh_overlaps/run.py --write --jobs N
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

# --- study parameters (filled per study) ---
N_PARTIES = 5
S_BIT = 5
SEED = 1
N_RULES = 128
CACHE = Path(os.environ.get("TGF_CACHE", "/workspace/gaps-notes/tgf_cache"))
COMPARE_SEED = 0  # int or None

PERMS = list(itertools.permutations(range(N_PARTIES)))
FEATS = [(a, b) for a in range(N_PARTIES) for b in range(a + 1, N_PARTIES)]
FULL = frozenset(range(N_PARTIES))
N_NODES = N_PARTIES + 1


def bit(m, x):
    return (m >> x) & 1


def pivotal(m):
    out = []
    for a in (0, (1 << N_PARTIES) - 1):
        base = bit(m, a)
        out.append(all(bit(m, a ^ (1 << i)) != base for i in range(N_PARTIES)))
    return out


def one_sided_rules(seed):
    rng, seen = random.Random(seed), set()
    consensus = (0, (1 << N_PARTIES) - 1)
    while len(seen) < N_RULES:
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
    return [lambda x, s=S_BIT: x[s]] * N_PARTIES + [
        lambda x, m=m: bit(m, sum(x[i] << i for i in range(N_PARTIES)))
    ]


def moved(c, p):
    new = [0] * N_NODES
    for i in range(N_PARTIES):
        new[p[i]] = (c >> i) & 1
    new[S_BIT] = (c >> S_BIT) & 1
    return sum(b << i for i, b in enumerate(new))


def bits_p(c):
    return tuple((c >> i) & 1 for i in range(N_PARTIES))


def bitS(c):
    return (c >> S_BIT) & 1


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


def relevant_strings(ties, binding):
    causes = list(dict.fromkeys(t[0] for t in ties))
    use0 = any(bitS(c) == 0 for c in causes)
    trel = [c for c in causes if bitS(c) == (0 if use0 else 1)]
    strings = sorted({bits_p(c) for c in trel})
    in_b = {bits_p(c) for c in trel if c in binding}
    return strings, in_b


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
        pick = min(causes, key=lambda c: moved(c, p))
        winners.append(bits_p(pick))
        verdict.append(pick in binding)
    possible = frozenset(winners)
    strings, in_b = relevant_strings(ties, binding)
    mins = frozenset(support_minimal(strings))
    plus_u, minus_u = sides_union(mins, in_b)
    raw = min_feature_set(verdict)
    actual = frozenset(tuple(sorted(e)) for e in raw) if raw is not None else None
    return dict(
        state=st["state"],
        n_true=sum(verdict),
        winners_eq_minimal=possible == mins,
        disjoint=plus_u.isdisjoint(minus_u),
        plus_union=sorted(plus_u),
        minus_union=sorted(minus_u),
        always_true=all(verdict),
        never=not any(verdict),
        n_edges=len(actual) if actual is not None else None,
        actual=sorted(tuple(e) for e in actual) if actual is not None else None,
    )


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


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=3)
    a = ap.parse_args()
    masks = one_sided_rules(SEED)
    meta = dict(n_parties=N_PARTIES, seed=SEED, n_rules=len(masks), first=masks[0], last=masks[-1])
    if COMPARE_SEED is not None:
        other = set(one_sided_rules(COMPARE_SEED))
        meta["compare_seed"] = COMPARE_SEED
        meta["intersection_with_compare_seed"] = len(set(masks) & other)
    print(json.dumps(meta))
    if a.quick:
        return
    t0 = time.time()
    with Pool(a.jobs) as pool:
        recs = pool.map(job, masks, chunksize=1)
    seconds = time.time() - t0
    recs = sorted(recs, key=lambda r: r["m"])
    print(f"done rules={len(recs)} seconds={seconds:.2f} cache={CACHE}")
    if a.write:
        (HERE / "results").mkdir(exist_ok=True)
        payload = dict(records=recs, seconds=seconds, rules=masks, meta=meta)
        (HERE / "results" / "results.json").write_text(json.dumps(payload))
        print("wrote results/results.json")


if __name__ == "__main__":
    main()
