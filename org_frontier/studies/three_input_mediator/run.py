"""three_input_mediator: all 256 mediator rules S' = f(W, C, S), parties copy S.

python -m org_frontier.studies.three_input_mediator.run            # deterministic and eta = 0.1
python -m org_frontier.studies.three_input_mediator.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit 745bd7ba) before this file existed.
"""
import argparse
import itertools
import json
from collections import Counter
from pathlib import Path

from org_frontier.studies.three_input_mediator._core import analyze, noisy_tpm

LABELS = ("W", "S", "C")
TOL = 1e-9


def f_of(g):
    return lambda w, c, s: (g >> (w + 2 * s + 4 * c)) & 1


def g_from(fn):
    return sum(fn(w, c, s) << (w + 2 * s + 4 * c) for w in (0, 1) for c in (0, 1) for s in (0, 1))


def threshold_classes():
    th, mono = set(), set()
    for wt in itertools.product(range(-3, 4), repeat=3):
        for t2 in range(-11, 12, 2):
            g = g_from(lambda w, c, s: int(wt[0] * w + wt[1] * c + wt[2] * s > t2 / 2))
            th.add(g)
            if min(wt) >= 0:
                mono.add(g)
    return th, mono


def deps(g):
    f = f_of(g)
    pts = [(w, c, s) for w in (0, 1) for c in (0, 1) for s in (0, 1)]
    dw = any(f(w, c, s) != f(1 - w, c, s) for w, c, s in pts)
    dc = any(f(w, c, s) != f(w, 1 - c, s) for w, c, s in pts)
    ds = any(f(w, c, s) != f(w, c, 1 - s) for w, c, s in pts)
    return dw, dc, ds


def rules(g):
    f = f_of(g)
    return [lambda x: x[1], lambda x: f(x[0], x[2], x[1]), lambda x: x[1]]


def slice_kind(g, s):
    """Kind of the two-input gate f(., ., s): A = AND-type, P = parity, w/c = one party, 0 = constant."""
    f = f_of(g)
    dw = any(f(0, c, s) != f(1, c, s) for c in (0, 1))
    dc = any(f(w, 0, s) != f(w, 1, s) for w in (0, 1))
    if dw and dc:
        return "P" if sum(f(w, c, s) for w in (0, 1) for c in (0, 1)) == 2 else "A"
    return "w" if dw else ("c" if dc else "0")


def name(g):
    return format(g, "08b")[::-1]  # f at (w,s,c) = 000,100,010,110,001,... (bit w + 2s + 4c)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    th, mono = threshold_classes()
    print(f"classes: threshold {len(th)} (monotone {len(mono)}), non-threshold {256 - len(th)}")
    res = {}
    for eta in (0.0, 0.1):
        for g in range(256):
            dw, dc, ds = deps(g)
            cls = "monotone" if g in mono else ("threshold" if g in th else "non-threshold")
            r = analyze(noisy_tpm(rules(g), (eta,) * 3), LABELS)
            r.update(eta=eta, rule=name(g), reads_W=dw, reads_C=dc, reads_S=ds, cls=cls)
            res[(eta, g)] = r
            print(f"eta={eta:.1f} f={name(g)} reads={'W' if dw else '-'}{'C' if dc else '-'}{'S' if ds else '-'} "
                  f"cls={cls:<13} whole={r['whole_phi']:.6f} core={r['core'] or '-'} core_phi={r['core_phi']:.6f}", flush=True)
    d = {g: res[(0.0, g)] for g in range(256)}
    AND = g_from(lambda w, c, s: w & c)
    XOR = g_from(lambda w, c, s: w ^ c)
    XOR3 = g_from(lambda w, c, s: w ^ c ^ s)
    c1 = (abs(d[AND]["whole_phi"] - 2) < 1e-6 and d[AND]["core"] == "W+S+C" and abs(d[XOR]["whole_phi"] - 0.5) < 1e-6)
    print(f"C1 anchors (W AND C 2.0 W+S+C, W XOR C 0.5): {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")
    h = {}
    h["H1"] = all(v["whole_phi"] < TOL for v in res.values() if not (v["reads_W"] and v["reads_C"]))
    rb = [g for g in range(256) if d[g]["reads_W"] and d[g]["reads_C"]]
    for cls in ("monotone", "threshold", "non-threshold"):
        for s_flag in (False, True):
            gs = [g for g in rb if d[g]["cls"] == cls and d[g]["reads_S"] == s_flag]
            if not gs:
                continue
            cnt = Counter(round(d[g]["whole_phi"], 6) for g in gs)
            print(f"det reads W,C{' and S' if s_flag else ' only'} {cls:<13} n={len(gs):<3} "
                  f"values {dict(sorted(cnt.items()))}")
    top = max(d[g]["whole_phi"] for g in range(256))
    tops = [name(g) + "/" + d[g]["cls"] for g in range(256) if d[g]["whole_phi"] > top - 1e-6]
    print(f"det max whole phi: {top:.6f} ({len(tops)} rules: {tops[:10]})")
    h["H2"] = top <= 2.0 + TOL
    nt = [g for g in rb if d[g]["cls"] == "non-threshold"]
    over = [(name(g), round(d[g]["whole_phi"], 6)) for g in nt if d[g]["whole_phi"] > 0.5 + TOL]
    print(f"det non-threshold rules reading W and C: {len(nt)}; above 0.5: {len(over)} {over[:12]}")
    h["H3"] = not over
    print(f"det W XOR C XOR S: whole {d[XOR3]['whole_phi']:.6f} core {d[XOR3]['core'] or '-'}")
    h["H4"] = abs(d[XOR3]["whole_phi"] - 0.5) < 1e-6 and d[XOR3]["core"] == "W+S+C"
    zero = [g for g in range(256) if d[g]["whole_phi"] < TOL]
    resc = [name(g) for g in zero if res[(0.1, g)]["whole_phi"] > TOL]
    print(f"eta=0.1: deterministic-zero rules {len(zero)}, rescued by noise {len(resc)} {resc[:12]}")
    h["H5"] = not resc
    print("exploratory (not pre-registered): whole phi by the two slices f(W, C, S=0) and f(W, C, S=1), rules reading W and C")
    tab = {}
    for g in rb:
        key = "".join(sorted(slice_kind(g, 0) + slice_kind(g, 1)))
        tab.setdefault(key, Counter())[round(d[g]["whole_phi"], 6)] += 1
    for key in sorted(tab):
        print(f"  slices {key}: n={sum(tab[key].values()):<3} values {dict(sorted(tab[key].items()))}")
    noA = [g for g in rb if "A" not in slice_kind(g, 0) + slice_kind(g, 1)]
    withP = [g for g in rb if "P" in slice_kind(g, 0) + slice_kind(g, 1)]
    print(f"  no AND-type slice: n={len(noA)}, max whole {max(d[g]['whole_phi'] for g in noA):.6f}")
    print(f"  some parity slice: n={len(withP)}, min whole {min(d[g]['whole_phi'] for g in withP):.6f}, "
          f"max whole {max(d[g]['whole_phi'] for g in withP):.6f}")
    nt2 = [g for g in nt if abs(d[g]["whole_phi"] - 2.0) < 1e-6]
    print(f"  non-threshold rules at 2.0: {len(nt2)}; at eta=0.1 {dict(Counter(round(res[(0.1, g)]['whole_phi'], 6) for g in nt2))}")
    print(f"  W XOR C XOR S core: {d[XOR3]['core']} core_phi {d[XOR3]['core_phi']:.6f}")
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
            rows=list(res.values())), indent=2) + "\n")


if __name__ == "__main__":
    main()
