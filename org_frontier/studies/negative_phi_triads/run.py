"""negative_phi_triads (FS-31): where negative system Phi comes from on 3-node triads.

python org_frontier/studies/negative_phi_triads/run.py --quick           # CI: controls + mechanism at e=0.10 (seconds)
python org_frontier/studies/negative_phi_triads/run.py --jobs 1 --write  # full: controls, mechanism, census, results/
Hypotheses fixed in hypotheses.md (commit 6f3d6e00) before this file existed. Single process only.
"""
import argparse
import json
import math
import os
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
TOL = 1e-9
STATES = [tuple((k >> i) & 1 for i in range(3)) for k in range(8)]  # little-endian
NOISE = (0.01, 0.05, 0.10, 0.20)


def net_of(fs, cm, e):
    tpm = np.array([[1 - e if f(s) else e for f in fs] for s in STATES])
    return pyphi.Network(tpm, cm=np.array(cm))


# --- #1444 pair_profile_followups: A'=fA(M), M'=fM(A,B), B'=fB(M); nodes A=0, M=1, B=2
def f1(code, x):
    return (0, 1, x, 1 - x)[code]


def ppf_form(fa, fb, fm):
    fs = [lambda s: f1(fa, s[1]), lambda s: (fm >> (s[0] | (s[2] << 1))) & 1, lambda s: f1(fb, s[1])]
    return fs, None


C1_NETS = [(a, b, m) for m in (6, 9) for a in (2, 3) for b in (2, 3)]


# --- #1448 platform triad: A'=gate(P,C), P'=rule(A,P), C'=A
def pc_form(rule, gate):
    g = (lambda x, y: x & y) if gate == "AND" else (lambda x, y: x ^ y)
    r = {"S+I": lambda s: s[0], "K_AND": lambda s: s[0] & s[1], "K_OR": lambda s: s[0] | s[1],
         "K_XOR": lambda s: s[0] ^ s[1]}[rule]
    cm = [[0, 1, 1], [1, 1 if rule != "S+I" else 0, 0], [1, 0, 0]]
    return [lambda s: g(s[1], s[2]), r, lambda s: s[0]], cm


# --- symmetric triads: each party reads the other two (MAJ reads all three)
def sym_form(gate):
    if gate == "MAJ":
        f = lambda i: (lambda s: int(sum(s) >= 2))  # noqa: E731
        return [f(i) for i in range(3)], [[1, 1, 1]] * 3
    op = {"AND": lambda x, y: x & y, "OR": lambda x, y: x | y, "XOR": lambda x, y: x ^ y,
          "XNOR": lambda x, y: 1 - (x ^ y)}[gate]
    fs = [(lambda i: (lambda s: op(*[s[j] for j in range(3) if j != i])))(i) for i in range(3)]
    return fs, [[0, 1, 1], [1, 0, 1], [1, 1, 0]]


FORMS = ([("sym", g, g in ("AND", "OR", "MAJ")) for g in ("AND", "OR", "MAJ", "XOR", "XNOR")]
         + [("plat", f"{r} {g}", g == "AND" and r != "K_XOR") for r in ("S+I", "K_AND", "K_OR", "K_XOR")
            for g in ("AND", "XOR")])


def build(kind, name):
    if kind == "sym":
        return sym_form(name)
    r, g = name.split()
    return pc_form(r, g)


def spec_prob(ria):
    """Uncut and cut probability of the specified state in the side's repertoire."""
    st = ria.specified_state
    st = tuple(getattr(st, "state", st))
    if len(st) and isinstance(st[0], (tuple, list, np.ndarray)):
        st = tuple(st[0])
    rep, prep = np.asarray(ria.repertoire), np.asarray(ria.partitioned_repertoire)
    if rep.size == 1 and prep.size == 1:  # PyPhi b78d0e342 stores p(specified state) only
        return float(rep.ravel()[0]), float(prep.ravel()[0]), st
    if rep.size != 2 ** len(st) or prep.size != 2 ** len(st):
        return float("nan"), float("nan"), st
    return float(rep.reshape([2] * len(st))[st]), float(prep.reshape([2] * len(st))[st]), st


def diag(net, st, nodes=(0, 1, 2)):
    try:
        r = new_big_phi.sia(pyphi.Subsystem(net, st, nodes=nodes))
    except pyphi.exceptions.StateUnreachableError:
        return None
    out = dict(phi=float(r.phi))
    if nodes == (0, 1, 2) and r.cause is not None and r.effect is not None:
        out.update(cause_phi=float(r.cause.phi), effect_phi=float(r.effect.phi), partition=str(r.partition).replace("\n", " "))
        for side in ("cause", "effect"):
            ria = getattr(r, side)
            pu, pc, ss = spec_prob(ria)
            sel = float(ria.selectivity) if ria.selectivity is not None else float("nan")
            out[side + "_state"] = list(map(int, ss))
            out[side + "_p_uncut"], out[side + "_p_cut"], out[side + "_sel"] = pu, pc, sel
            out[side + "_formula"] = sel * math.log2(pu / pc) if pu > 0 and pc > 0 else float("nan")
    return out


def reachable(fs, st):
    return any(tuple(f(s) for f in fs) == st for s in STATES)


def controls(noise_c1):
    ok = True
    rows = []
    want = {0.05: -0.569033, 0.10: -0.331635, 0.20: -0.128771}
    for e in noise_c1:
        neg, vals = 0, set()
        for fa, fb, fm in C1_NETS:
            fs, _ = ppf_form(fa, fb, fm)
            net = pyphi.Network(np.array([[e + (1 - 2 * e) * f(s) for f in fs] for s in STATES]))
            for st in STATES:
                d = diag(net, st)
                if d["phi"] < -TOL:
                    neg += 1
                    vals.add(round(d["phi"], 6))
                    rows.append(dict(case="C1", e=e, net=[fa, fb, fm], state=list(st), reach=reachable(fs, st), **d))
        p = neg == 32 and vals == {want[e]}
        ok &= p
        print(f"C1 e={e:.2f} negative={neg}/64 values={sorted(vals)} {'PASS' if p else 'FAIL'}")
    T = {}
    for rule in ("S+I", "K_OR", "K_XOR"):
        fs, cm = pc_form(rule, "AND")
        net = net_of(fs, cm, 0.1)
        ph = []
        for st in STATES:
            d = diag(net, st)
            ph.append(d["phi"])
            if d["phi"] < -TOL:
                rows.append(dict(case="C2", e=0.1, net=rule + " AND", state=list(st), reach=reachable(fs, st), **d))
        T[rule] = ph
    mn = min(min(T["K_OR"]), min(T["K_XOR"]))
    p = (abs(mn + 0.486295) < 1e-6 and abs(max(T["K_OR"])) < TOL and abs(max(T["K_XOR"])) < TOL
         and abs(max(T["S+I"]) - 1.155438) < 1e-6)
    ok &= p
    print(f"C2 K_OR/K_XOR AND min={mn:.6f} max={max(T['K_OR']):.6f}/{max(T['K_XOR']):.6f} S+I max={max(T['S+I']):.6f} {'PASS' if p else 'FAIL'}")
    return ok, rows


def mech_ok(d):
    return (abs(d["phi"] - d["effect_phi"]) < TOL and d["effect_phi"] < 0 and d["cause_phi"] >= -TOL
            and abs(d["effect_formula"] - d["effect_phi"]) < TOL and d["effect_p_cut"] > d["effect_p_uncut"])


def side_of(d):
    """Which side sets the negative system phi, and does sel*log2(p_uncut/p_cut) reproduce it with p_cut > p_uncut."""
    out = []
    for side in ("cause", "effect"):
        if abs(d["phi"] - d[side + "_phi"]) < TOL and d[side + "_phi"] < 0:
            ok = abs(d[side + "_formula"] - d[side + "_phi"]) < TOL and d[side + "_p_cut"] > d[side + "_p_uncut"]
            out.append(side + ("+formula" if ok else "-noformula"))
    return "/".join(out) or "none"


def census():
    rows, forms = [], []
    pairs = ((0, 1), (0, 2), (1, 2))
    for kind, name, mono in FORMS:
        fs, cm = build(kind, name)
        for e in NOISE:
            net = net_of(fs, cm, e)
            ph = []
            for st in STATES:
                d = diag(net, st)
                ph.append(d["phi"])
                rows.append(dict(kind=kind, form=name, monotone=mono, e=e, state=list(st), reach=reachable(fs, st), **d))
            sub = {"whole": ph}
            for pr in pairs:
                sub["".join("APC"[i] if kind == "plat" else "XYZ"[i] for i in pr)] = [
                    (lambda r: r["phi"] if r else 0.0)(diag(net, st, pr)) for st in STATES]
            forms.append(dict(kind=kind, form=name, monotone=mono, e=e, sub=sub))
    return rows, forms


def summarize(rows, forms):
    neg = [r for r in rows if r["phi"] < -TOL]
    print(f"census: {len(rows)} form-states, {len(neg)} negative")
    for e in NOISE:
        ne = [r for r in neg if r["e"] == e]
        print(f"  e={e:.2f}: negative={len(ne)} min={min([r['phi'] for r in ne], default=0):.6f} "
              f"forms={sorted(set(r['form'] for r in ne))}")
    for kind, name, mono in FORMS:
        n = sum(1 for r in neg if r["form"] == name)
        print(f"  form {name:>10} monotone={mono}: negative states {n}/32")
    nr = sum(1 for r in neg if r["reach"])
    ce = sum(1 for r in neg if r["cause_phi"] < -TOL)
    ef = sum(1 for r in neg if abs(r["phi"] - r["effect_phi"]) < TOL and r["effect_phi"] < 0)
    mo = sum(1 for r in neg if mech_ok(r))
    from collections import Counter
    print(f"  sides: {dict(Counter(side_of(r) for r in neg))}")
    print(f"  negatives reachable (noiseless predecessor)={nr}/{len(neg)} cause_phi<0={ce} effect-side={ef} formula-match={mo}")
    # clamping
    chg_max, chg_core, chg_mean = [], [], []
    rank_max, rank_mean = True, True
    for e in NOISE:
        fe = [f for f in forms if f["e"] == e]
        mx = lambda f, c: max((max(v, 0.0) if c else v) for v in f["sub"]["whole"])  # noqa: E731
        mean = lambda f, c: float(np.mean([(max(v, 0.0) if c else v) for v in f["sub"]["whole"]]))  # noqa: E731
        for f in fe:
            if abs(mx(f, 0) - mx(f, 1)) > TOL:
                chg_max.append((f["form"], e))
            if abs(mean(f, 0) - mean(f, 1)) > TOL:
                chg_mean.append((f["form"], e, round(mean(f, 0), 6), round(mean(f, 1), 6)))
            cores = []
            for c in (0, 1):
                best = {k: max((max(v, 0.0) if c else v) for v in vs) for k, vs in f["sub"].items()}
                top = max(best.values())
                cores.append(tuple(sorted(k for k, v in best.items() if v >= top - 1e-6)) if top > TOL else ("none",))
            if cores[0] != cores[1]:
                chg_core.append((f["form"], e, cores))
        order = lambda key: [f["form"] for f in sorted(fe, key=lambda f: (-round(key(f), 6), f["form"]))]  # noqa: E731
        rank_max &= order(lambda f: mx(f, 0)) == order(lambda f: mx(f, 1))
        rank_mean &= order(lambda f: mean(f, 0)) == order(lambda f: mean(f, 1))
    print(f"  clamp: max changed={chg_max} core changed={chg_core} max-rank same={rank_max} mean-rank same={rank_mean}")
    print(f"  clamp: mean changed in {len(chg_mean)} form-noise cells, e.g. {chg_mean[:3]}")
    return neg, dict(nr=nr, ce=ce, ef=ef, mo=mo, chg_max=chg_max, chg_core=chg_core, chg_mean=chg_mean,
                     rank_max=rank_max, rank_mean=rank_mean)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    if a.jobs != 1:
        raise SystemExit("single process only: use --jobs 1")
    ok, ctrl = controls((0.10,) if a.quick else (0.05, 0.10, 0.20))
    if not ok:
        raise SystemExit("CONTROL FAILED")
    h1 = all(mech_ok(r) for r in ctrl)
    from collections import Counter
    print(f"Part 1 sides: {dict(Counter(side_of(r) for r in ctrl))}; other-side phi min="
          f"{min(r['effect_phi'] if side_of(r).startswith('cause') else r['cause_phi'] for r in ctrl):.6f}")
    print(f"Part 1: {len(ctrl)} negative control states; effect-side with p_cut > p_uncut and formula match in "
          f"{sum(mech_ok(r) for r in ctrl)}/{len(ctrl)}; cause_phi min={min(r['cause_phi'] for r in ctrl):.6f}")
    for case in ("C1", "C2"):
        r = min((r for r in ctrl if r["case"] == case), key=lambda r: r["phi"])
        print(f"  {case} e={r['e']:.2f} {r['net']} state={r['state']} phi={r['phi']:.6f} cause={r['cause_phi']:.6f} "
              f"effect={r['effect_phi']:.6f} cause_state={r['cause_state']} p_uncut={r['cause_p_uncut']:.6f} "
              f"p_cut={r['cause_p_cut']:.6f} sel={r['cause_sel']:.6f} cut={r['partition'].split(' [')[0]}")
    print(f"H1: {'SUPPORTED' if h1 else 'REFUTED'}")
    if a.quick:
        return
    rows, forms = census()
    neg, s = summarize(rows, forms)
    nm = {f for _, f, m in FORMS if not m}
    symmono = {f for k, f, m in FORMS if k == "sym" and m}
    cnt = [sum(1 for r in neg if r["e"] == e) for e in NOISE]
    h = dict(
        H1=h1,
        H2=any(r["form"] in nm for r in neg) and not any(r["form"] in symmono for r in neg),
        H3=s["nr"] > 0,
        H4=s["ce"] == 0 and s["ef"] == len(neg),
        H5=all(cnt[i + 1] >= cnt[i] for i in range(3)),
        H6=not s["chg_max"] and s["rank_max"] and not s["chg_core"] and len(s["chg_mean"]) > 0,
    )
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()}, control_negatives=ctrl,
            census_negatives=neg, clamp={k: v for k, v in s.items()}, counts_by_noise=dict(zip(map(str, NOISE), cnt))),
            indent=1, default=str) + "\n")


if __name__ == "__main__":
    main()
