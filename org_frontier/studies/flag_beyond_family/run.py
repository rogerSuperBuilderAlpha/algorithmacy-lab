"""Test the numbering flag outside the four-party family (see hypotheses.md).

Run from the repo root: python org_frontier/studies/flag_beyond_family/run.py [--quick] [--write] [--jobs N]
"""
import argparse, itertools, json, os, random, sys, time, warnings
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
warnings.filterwarnings("ignore")

import pyphi  # noqa: E402

from org_frontier.classifier import forms  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS, cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.tie_aware import classify_rules_ties  # noqa: E402
from org_frontier.tie_aware.numbering import numbering_flag, relabel_rules, tie_table  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
N3, N4 = 200, 40
SEED3, SEED4, SEED_SEL = 3101, 3102, 3103


def table_rule(bits, k):
    """Rule reading the k-node state as an index into a truth table of 2**k bits."""
    def rule(x):
        i = sum(int(x[m]) << m for m in range(k))
        return (bits >> i) & 1
    return rule


def random_rules(n, rng):
    return [table_rule(rng.getrandbits(2 ** n), n) for _ in range(n)]


def relay_rules(h):
    """Nodes [P1,P2,P3,S1,R]: P_i copy S1; S1 = h(P1,P2,P3); R copies S1."""
    def hh(x):
        return (h >> (x[0] | x[1] << 1 | x[2] << 2)) & 1
    return [lambda x: x[3], lambda x: x[3], lambda x: x[3], hh, lambda x: x[3]]


def relay_classes():
    seen = {}
    for h in range(256):
        key = min(sum(((h >> (sum(((i >> m) & 1) << p[m] for m in range(3)))) & 1) << i for i in range(8))
                  for p in itertools.permutations(range(3)))
        seen.setdefault(key, h)
    return sorted(seen.values())


def build():
    nets = []
    for name in forms.FORMS:
        nets.append(dict(kind="form", id=name, rules=forms.FORMS[name]()))
    rng = random.Random(SEED3)
    for i in range(N3):
        nets.append(dict(kind="rand3", id=i, rules=random_rules(3, rng)))
    rng = random.Random(SEED4)
    for i in range(N4):
        nets.append(dict(kind="rand4", id=i, rules=random_rules(4, rng)))
    for h in relay_classes():
        nets.append(dict(kind="relay", id=h, rules=relay_rules(h)))
    return nets


def flag_job(args):
    k, = args
    net = build()[k]
    rules = net["rules"]
    n = len(rules)
    table = tie_table(tpm_from_rules(rules), cm_from_rules(rules))
    perms = list(itertools.permutations(range(n)))
    rec = dict(k=k, kind=net["kind"], id=net["id"], n=n, effect_ties=False,
               phi_some=max(t[2] for st in table for t in st["ties"]),
               tied_states=sum(1 for st in table if len({t[0] for t in st["ties"]}) > 1))
    try:
        rec["flag"] = numbering_flag(table, perms, n)
        from org_frontier.tie_aware.numbering import default_phi_under
        rec["flag_phi"] = [default_phi_under(table, p, n) for p in perms]
    except ValueError:
        rec["effect_ties"] = True
    return rec


def direct_job(args):
    k, pi = args
    net = build()[k]
    rules = net["rules"]
    perms = list(itertools.permutations(range(len(rules))))
    return dict(k=k, perm=pi, phi_default=classify_rules_ties(relabel_rules(rules, perms[pi])).phi_default)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=5)
    a = ap.parse_args()
    nets = build()
    kinds = [n["kind"] for n in nets]
    print(f"forms {kinds.count('form')}; random 3-node {kinds.count('rand3')}; random 4-node {kinds.count('rand4')}; "
          f"relay classes {kinds.count('relay')}")
    if a.quick:
        return
    t0 = time.time()
    with Pool(a.jobs) as pool:
        flags = pool.map(flag_job, [(k,) for k in range(len(nets))], chunksize=1)
        t_flag = time.time() - t0
        print(f"flag runs done in {t_flag:.0f} s", flush=True)
        # direct-check selection (fixed rule, see hypotheses.md)
        direct_ks = [k for k, n in enumerate(nets) if n["kind"] != "relay"]
        relay = [f for f in flags if f["kind"] == "relay"]
        sens = [f["k"] for f in relay if f.get("flag", {}).get("sensitive")]
        non = [f["k"] for f in relay if f.get("flag") and not f["flag"]["sensitive"] and f["phi_some"] > PHI_EPS]
        rng = random.Random(SEED_SEL)
        pick = sens if len(sens) <= 6 else rng.sample(sens, 6)
        pick += non if len(non) <= 4 else rng.sample(non, 4)
        direct_ks += pick
        jobs = [(k, pi) for k in direct_ks for pi in range(len(list(itertools.permutations(range(len(nets[k]["rules"]))))))]
        print(f"direct runs: {len(jobs)}", flush=True)
        t1 = time.time()
        directs = pool.map(direct_job, jobs, chunksize=4)
        t_direct = time.time() - t1
    out = dict(flags=flags, directs=directs, relay_direct_picked=pick, t_flag=t_flag, t_direct=t_direct,
               seeds=dict(rand3=SEED3, rand4=SEED4, select=SEED_SEL))
    if a.write:
        (HERE / "results" / "results.json").write_text(json.dumps(out))
    print(f"total {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
