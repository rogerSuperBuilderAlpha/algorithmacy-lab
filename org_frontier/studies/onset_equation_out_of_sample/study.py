"""onset_equation_out_of_sample (FS-45): out-of-sample test of the '+1' input-noise onset equation.

Equation (state 0...0, n voters, table t, input noise eta):
  p1(eta) = sum_x t(x) eta^|x| (1-eta)^(n-|x|),  f = sum_x t(x) / 2^n
  eta* = first eta in (0, 0.5) with  p1 [log2(p1/f) + 1] > (1-p1) [log2((1-p1)/(1-f)) + 1]
  just above eta*, Phi = p1 log2(p1/f).
Probe pair: exact PyPhi Phi at eta*-5e-6 (must be >= -1e-9) and eta*+5e-6 (must be < -1e-9) = a width-1e-5 bracket around the prediction.
--quick: enumeration, predictions, one PyPhi term check. --compute: the pre-registered run order, 2 workers, every PyPhi value cached.
"""
import argparse
import itertools
import json
import math
import random
import sys
import time
from fractions import Fraction
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402

TOL = 1e-9
HALF = 5e-6
LOWER_GAP = 0.02
HERE = Path(__file__).parent
CACHE = HERE / "results" / "cache"  # not committed; lets an interrupted run resume
SEED = 45


def table_of(w, q):
    n = len(w)
    return tuple(int(sum(wi * ((x >> i) & 1) for i, wi in enumerate(w)) >= q) for x in range(2 ** n))


def canon(t, n):
    best = None
    for p in itertools.permutations(range(n)):
        u = [0] * (2 ** n)
        for x in range(2 ** n):
            y = 0
            for i in range(n):
                if (x >> i) & 1:
                    y |= 1 << p[i]
            u[y] = t[x]
        u = tuple(u)
        if best is None or u < best:
            best = u
    return best


# tables already bisected in #1460, #1472, #1476 (name, weights, quota), plus the 1-of-n family
DONE = [("1of%d" % n, (1,) * n, 1) for n in (2, 3, 4, 5)] + [
    ("2of4", (1,) * 4, 2), ("2of5", (1,) * 5, 2), ("w211q2", (2, 1, 1), 2), ("w2111q2", (2, 1, 1, 1), 2),
    ("w3211q2", (3, 2, 1, 1), 2), ("w3211q3", (3, 2, 1, 1), 3), ("w21111q2", (2, 1, 1, 1, 1), 2),
    ("w21111q3", (2, 1, 1, 1, 1), 3), ("w22111q2", (2, 2, 1, 1, 1), 2)]


def candidates():
    """Distinct tables (up to voter relabelling) of weighted threshold rules, weights 1..5, 4 and 5 voters, 1/2 < f < 1."""
    excl = {(len(w), canon(table_of(w, q), len(w))) for _, w, q in DONE}
    found = {}
    for n in (4, 5):
        for w in itertools.combinations_with_replacement(range(1, 6), n):
            for q in range(1, sum(w) + 1):
                t = table_of(w, q)
                f = Fraction(sum(t), 2 ** n)
                if not (Fraction(1, 2) < f < 1):
                    continue
                k = (n, canon(t, n))
                if k in excl:
                    continue
                dummy = sum(all(t[x] == t[x ^ (1 << i)] for x in range(2 ** n)) for i in range(n))
                cur = found.get(k)
                if cur is None or (sum(w), w) < (sum(cur["w"]), tuple(cur["w"])):
                    found[k] = dict(n=n, w=list(w), q=q, f=str(f), table=list(t), dummy=dummy)
    L = sorted(found.values(), key=lambda d: (d["n"], Fraction(d["f"]), d["w"], d["q"]))
    for d in L:
        d["name"] = "n%d_w%sq%d" % (d["n"], "".join(map(str, d["w"])), d["q"])
    main = [d for d in L if d["dummy"] == 0]
    dum = [d for d in L if d["dummy"] > 0]
    random.Random(SEED).shuffle(main)
    return main + dum


def p1(t, n, e):
    return sum(t[x] * e ** bin(x).count("1") * (1 - e) ** (n - bin(x).count("1")) for x in range(2 ** n))


def ii(p, u):
    return p * (math.log2(p / u) + 1) if p > 0 else 0.0


def gap(t, n, e):
    a, f = p1(t, n, e), sum(t) / 2 ** n
    return ii(a, f) - ii(1 - a, 1 - f)


def root(t, n):
    prev, k = 1e-6, 1
    while prev < 0.5 - 1e-4:
        cur = min(1e-6 + k * 1e-4, 0.5 - 1e-9)
        if gap(t, n, cur) > 0:
            lo, hi = prev, cur
            while hi - lo > 1e-13:
                m = (lo + hi) / 2
                lo, hi = (lo, m) if gap(t, n, m) > 0 else (m, hi)
            return hi
        prev, k = cur, k + 1
    return None


def phi_formula(t, n, e):
    a = p1(t, n, e)
    return a * math.log2(a / (sum(t) / 2 ** n))


def cm_numeric(tpm):
    nn = tpm.shape[1]
    cm = np.zeros((nn, nn), dtype=int)
    for j in range(nn):
        for i in range(nn):
            if any(abs(tpm[s, j] - tpm[s ^ (1 << i), j]) > 1e-12 for s in range(2 ** nn)):
                cm[i, j] = 1
    return cm


def spec_prob(ria):
    st = ria.specified_state
    st = tuple(getattr(st, "state", st))
    if len(st) and isinstance(st[0], (tuple, list, np.ndarray)):
        st = tuple(st[0])
    rep, prep = np.asarray(ria.repertoire), np.asarray(ria.partitioned_repertoire)
    if rep.size == 1 and prep.size == 1:
        return float(rep.ravel()[0]), float(prep.ravel()[0]), [int(v) for v in st]
    return float(rep.reshape([2] * len(st))[st]), float(prep.reshape([2] * len(st))[st]), [int(v) for v in st]


def phi_at(name, n, t, e):
    """Whole-system sia at state 0...0, cached on disk by (table, eta)."""
    f = CACHE / f"{name}_{e!r}.json"
    if f.exists():
        return json.loads(f.read_text())
    tpm = input_tpm(t, n, e)
    r = new_big_phi.sia(pyphi.Subsystem(pyphi.Network(tpm, cm=cm_numeric(tpm)), (0,) * (n + 1), nodes=tuple(range(n + 1))))
    if r.effect is None or r.cause is None:  # reducible system (e.g. a dummy voter): Phi = 0, nothing specified
        d = dict(phi=float(r.phi), effect_phi=0.0, cause_phi=0.0, eff_state=[], p_uncut=float("nan"), p_cut=float("nan"),
                 selectivity=float("nan"), partition=str(r.partition).replace("\n", " "), reducible=True)
        CACHE.mkdir(parents=True, exist_ok=True)
        f.write_text(json.dumps(d))
        return d
    pu, pc, st = spec_prob(r.effect)
    d = dict(phi=float(r.phi), effect_phi=float(r.effect.phi), cause_phi=float(r.cause.phi), eff_state=st,
             p_uncut=pu, p_cut=pc, selectivity=float(r.effect.selectivity), partition=str(r.partition).replace("\n", " "))
    CACHE.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(d))
    return d


def s_alone(part):
    return part.startswith("2 parts: {n0,") and "n0," in part.split("}")[0] and part.split("}")[0].count("n") == 1


def run_table(task):
    d, deadline = task
    if time.time() > deadline:
        return dict(name=d["name"], skipped=True)
    t0 = time.time()
    n, t, nm = d["n"], tuple(d["table"]), d["name"]
    es = root(t, n)
    out = dict(name=nm, n=n, w=d["w"], q=d["q"], f=d["f"], dummy=d["dummy"], eta_star=es)
    if es is None:
        e = 0.4999
        x = phi_at(nm, n, t, e)
        out.update(kind="no_root", phi_at_0_4999=x["phi"], pass_main=bool(x["phi"] >= -TOL))
        out["seconds"] = round(time.time() - t0, 1)
        return out
    lo, hi, low = es - HALF, es + HALF, es - LOWER_GAP
    xhi = phi_at(nm, n, t, hi)  # cheap side first (negative)
    out["reducible_hi"] = bool(xhi.get("reducible", False))
    xlo = phi_at(nm, n, t, lo)
    xlow = phi_at(nm, n, t, low)
    straddle = xlo["phi"] >= -TOL and xhi["phi"] < -TOL
    out.update(kind="root", lo=lo, hi=hi, lo_phi=xlo["phi"], hi_phi=xhi["phi"], straddle=bool(straddle),
               hi_formula=phi_formula(t, n, hi), hi_formula_diff=abs(xhi["phi"] - phi_formula(t, n, hi)),
               hi_p_uncut=xhi["p_uncut"], hi_p1=p1(t, n, hi), hi_p_cut=xhi["p_cut"], hi_f=sum(t) / 2 ** n,
               hi_eff_state="".join(map(str, xhi["eff_state"])), lo_eff_state="".join(map(str, xlo["eff_state"])),
               hi_partition=xhi["partition"], hi_effect_phi=xhi["effect_phi"], hi_cause_phi=xhi["cause_phi"],
               low_eta=low, low_phi=xlow["phi"], no_earlier_negative=bool(xlow["phi"] >= -TOL))
    out["pass_main"] = bool(straddle)
    out["pass_formula"] = bool(xhi["phi"] < -TOL and abs(xhi["phi"] - phi_formula(t, n, hi)) < 1e-9)
    out["pass_state"] = bool(xlo["eff_state"] == [0] * (n + 1) and xhi["eff_state"] == [1] + [0] * n)
    if not straddle:  # fallback: coarse walk by 0.01 to the true sign change, then bisect to 1e-5; reported as a miss
        a, b = lo, hi
        if xhi["phi"] >= -TOL:
            a = hi
            b = min(0.5, round(hi + 0.01, 4))
            while b < 0.5 and phi_at(nm, n, t, b)["phi"] >= -TOL:
                a, b = b, min(0.5, round(b + 0.01, 4))
        else:
            b = lo
            a = max(0.05, round(lo - 0.01, 4))
            while a > 0.05 and phi_at(nm, n, t, a)["phi"] < -TOL:
                a, b = max(0.05, round(a - 0.01, 4)), a
        if phi_at(nm, n, t, a)["phi"] >= -TOL and phi_at(nm, n, t, b)["phi"] < -TOL:
            while b - a > 1e-5:
                m = (a + b) / 2
                a, b = (a, m) if phi_at(nm, n, t, m)["phi"] < -TOL and False else ((m, b) if phi_at(nm, n, t, m)["phi"] >= -TOL else (a, m))
        out["fallback_bracket"] = [a, b]
    out["seconds"] = round(time.time() - t0, 1)
    return out


def quick():
    L = candidates()
    print(f"candidate tables: {len(L)} ({sum(1 for d in L if d['dummy'] == 0)} without dummy voters)", flush=True)
    for i, d in enumerate(L):
        r = root(tuple(d["table"]), d["n"])
        print(f"  {i + 1:2d} {d['name']:22s} f={d['f']:>6s} dummy={d['dummy']} eta*={'none' if r is None else '%.9f' % r}", flush=True)
    # control: the formula on the published 1of2 bracket, plus one exact PyPhi term check at eta = 0.45
    t = table_of((1, 1), 1)
    r = root(t, 2)
    ok1 = 0.4090527343749999 < r <= 0.40906249999999994
    x = phi_at("ctl_1of2", 2, t, 0.45)
    ok2 = abs(x["phi"] - phi_formula(t, 2, 0.45)) < 1e-9 and x["eff_state"] == [1, 0, 0]
    print(f"control 1of2: eta*={r:.9f} inside published (0.409053, 0.409062]: {ok1}; PyPhi Phi(0.45)={x['phi']:.9f} formula {phi_formula(t, 2, 0.45):.9f}: {ok2}", flush=True)
    if not (ok1 and ok2):
        raise SystemExit("CONTROL FAILED")
    print("QUICK OK")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--minutes", type=float, default=30.0)
    a = ap.parse_args()
    print(f"pyphi {version('pyphi')}", flush=True)
    if a.quick:
        quick()
        return
    if not a.compute:
        return
    t0 = time.time()
    deadline = t0 + 60 * a.minutes
    L = candidates()
    res = []
    with Pool(min(a.jobs, 2)) as pool:
        for i, r in enumerate(pool.imap(run_table, [(d, deadline) for d in L], chunksize=1)):
            res.append(r)
            if r.get("skipped"):
                print(f"  [{i + 1}/{len(L)}] {r['name']}: NOT RUN (time limit)", flush=True)
            else:
                print(f"  [{i + 1}/{len(L)}] {r['name']} f={r['f']} eta*={r['eta_star']} main={'PASS' if r['pass_main'] else 'MISS'}"
                      f" formula={r.get('pass_formula')} state={r.get('pass_state')} earlier_neg_free={r.get('no_earlier_negative')} ({r['seconds']} s)", flush=True)
    done = [r for r in res if not r.get("skipped")]
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), seed=SEED, minutes=a.minutes,
                                                                    seconds=round(time.time() - t0, 1), tables=res), indent=1))
    nm = sum(1 for r in done if r["pass_main"])
    print(f"SCORES main {nm}/{len(done)} inside; formula {sum(1 for r in done if r.get('pass_formula'))}/{len(done)}; "
          f"state-switch {sum(1 for r in done if r.get('pass_state'))}/{len(done)}; "
          f"no earlier negative {sum(1 for r in done if r.get('no_earlier_negative'))}/{len(done)}; not run {len(res) - len(done)}", flush=True)


if __name__ == "__main__":
    main()
