"""Follow-up: the numbering flag on the ring-relay family (see hypotheses.md addendum).

Run from the repo root: python org_frontier/studies/flag_beyond_family/run_ring.py [--quick] [--write] [--jobs N]
"""
import argparse, itertools, json, random, sys, time
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import run as B  # noqa: E402  (flag_beyond_family/run.py)
from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402

HERE = Path(__file__).parent


def ring_rules(h):
    """Nodes [P1,P2,P3,S1,R]: R copies S1; each P copies R; S1 = h(P1,P2,P3)."""
    def hh(x):
        return (h >> (x[0] | x[1] << 1 | x[2] << 2)) & 1
    return [lambda x: x[4], lambda x: x[4], lambda x: x[4], hh, lambda x: x[3]]


def build():
    return [dict(kind="ring", id=h, rules=ring_rules(h)) for h in B.relay_classes()]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=5)
    a = ap.parse_args()
    B.build = build
    print(f"ring-relay classes {len(build())}")
    if a.quick:
        return
    t0 = time.time()
    with Pool(a.jobs) as pool:
        flags = pool.map(B.flag_job, [(k,) for k in range(len(build()))], chunksize=1)
        t_flag = time.time() - t0
        sens = [f["k"] for f in flags if f.get("flag", {}).get("sensitive")]
        non = [f["k"] for f in flags if f.get("flag") and not f["flag"]["sensitive"] and f["phi_some"] > PHI_EPS]
        rng = random.Random(B.SEED_SEL)
        pick = sens if len(sens) <= 6 else rng.sample(sens, 6)
        pick += non if len(non) <= 4 else rng.sample(non, 4)
        n_perm = len(list(itertools.permutations(range(5))))
        jobs = [(k, pi) for k in pick for pi in range(n_perm)]
        print(f"flag phase {t_flag:.0f} s; direct runs {len(jobs)}", flush=True)
        t1 = time.time()
        directs = pool.map(B.direct_job, jobs, chunksize=4)
        t_direct = time.time() - t1
    out = dict(flags=flags, directs=directs, relay_direct_picked=pick, t_flag=t_flag, t_direct=t_direct,
               seeds=dict(select=B.SEED_SEL))
    if a.write:
        (HERE / "results" / "results_ring.json").write_text(json.dumps(out))
    print(f"total {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
