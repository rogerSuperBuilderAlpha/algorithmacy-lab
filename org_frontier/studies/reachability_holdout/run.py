"""reachability_holdout: does "a triad is integrated only at a state some state leads to" hold on new forms?

python -m org_frontier.studies.reachability_holdout.run            # full run (2 workers), print
python -m org_frontier.studies.reachability_holdout.run --write    # also save results/part_a.csv, results/part_b.csv
python -m org_frontier.studies.reachability_holdout.run --quick    # control plus four forms (CI)
python -m org_frontier.studies.reachability_holdout.score          # score the hypotheses from the saved CSVs
Hypotheses fixed in hypotheses.md (commit 460c1574) before this file existed.
Nodes: Part A 0 = W, 1 = S (mediator), 2 = C. Part B 0 = W, 1 = S, 2 = C, 3 = D. States little-endian, printed in node order.
Two-input rule k: r_k(x, y) = (k >> (2*x + y)) & 1 (AND = 8, XOR = 6). Three-input rule g: (g >> (4*x + 2*y + z)) & 1.
"""

import argparse
import csv
import os
import random
import time
from multiprocessing import Pool
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

ETA = 0.1
TOL = 1e-9
SEED = 20261213
WORKERS = 2
NAMES = {0: "FALSE", 1: "NOR", 2: "NOT_X_AND_Y", 3: "NOT_X", 4: "X_AND_NOT_Y", 5: "NOT_Y", 6: "XOR",
         7: "NAND", 8: "AND", 9: "XNOR", 10: "Y", 11: "NOT_X_OR_Y", 12: "X", 13: "X_OR_NOT_Y", 14: "OR", 15: "TRUE"}


def r2(k, x, y):
    return (k >> (2 * x + y)) & 1


def r3(k, x, y, z):
    return (k >> (4 * x + 2 * y + z)) & 1


def states(n):
    return [tuple((k >> i) & 1 for i in range(n)) for k in range(2 ** n)]


def rule_A(f, h1, h2):
    """S' = f(W, C); W' = h1(S, W); C' = h2(S, C)."""
    return lambda s: (r2(h1, s[1], s[0]), r2(f, s[0], s[2]), r2(h2, s[1], s[2]))


def rule_B(g, pol):
    """S' = g(W, C, D); W' = S xor pw; C' = S xor pc; D' = S xor pd. pol = 4*pw + 2*pc + pd."""
    pw, pc, pd = (pol >> 2) & 1, (pol >> 1) & 1, pol & 1
    return lambda s: (s[1] ^ pw, r3(g, s[0], s[2], s[3]), s[1] ^ pc, s[1] ^ pd)


def panel_A():
    forms = [(f, h1, h2) for f in range(16) for h1 in range(16) for h2 in range(16) if h1 != h2]
    return sorted(random.Random(SEED).sample(forms, 1024))


def panel_B():
    forms = [(g, pol) for g in range(256) for pol in range(8)]
    return sorted(random.Random(SEED).sample(forms, 512))


def network(rule, n, eta=ETA):
    sts = states(n)
    tpm = np.array([[(1 - 2 * eta) * b + eta for b in rule(s)] for s in sts], dtype=float)
    cm = np.zeros((n, n), dtype=int)
    for s in sts:
        for i in range(n):
            t = list(s)
            t[i] ^= 1
            a, b = rule(s), rule(tuple(t))
            for j in range(n):
                if a[j] != b[j]:
                    cm[i, j] = 1
    return pyphi.Network(tpm, cm=cm, node_labels=("W", "S", "C", "D")[:n] if n == 3 else ("W", "S", "C", "D"))


def st(x):
    return "".join(map(str, x))


def cell(net, s):
    sub = pyphi.Subsystem(net, s)
    try:
        phi = float(new_big_phi.sia(sub).phi)
    except Exception:  # reducible or input-free system: no positive Phi
        phi = 0.0
    try:
        ss = new_big_phi.system_intrinsic_information(sub)
        cs, es = st(ss.cause.state), st(ss.effect.state)
    except Exception:
        cs, es = "-", "-"
    return phi, cs, es


def run_form(args):
    part, params = args
    n = 3 if part == "A" else 4
    rule = rule_A(*params) if part == "A" else rule_B(*params)
    net = network(rule, n)
    out = [cell(net, s) for s in states(n)]
    return part, params, out


def row_of(part, params, out):
    return [part, *params, ";".join(f"{p:.9f}" for p, _, _ in out), ";".join(c for _, c, _ in out),
            ";".join(e for _, _, e in out)]


def label(part, params):
    if part == "A":
        f, h1, h2 = params
        return f"A f={NAMES[f]} h1={NAMES[h1]} h2={NAMES[h2]}"
    g, pol = params
    return f"B g={g} pol={pol:03b}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--quick", action="store_true")
    a = ap.parse_args()

    c1 = [cell(network(rule_A(8, 12, 12), 3), s)[0] for s in states(3)]
    # h = Y(x, y) = y would be own-past copy; straight readout of S is h(S, own) = S = X (k = 12)
    c1max = max(c1)
    ok = abs(c1max - 1.155438) <= 1e-6
    print(f"C1 AND straight eta=0.1 max phi={c1max:.6f} (#1407 1.155438): {'PASS' if ok else 'FAIL'}", flush=True)
    if not ok:
        raise SystemExit("CONTROL FAILED")
    if a.quick:
        for part, params in (("A", (1, 3, 11)), ("A", (6, 1, 2)), ("B", (1, 0)), ("B", (150, 5))):
            _, _, out = run_form((part, params))
            print(f"{label(part, params)} phi=" + " ".join(f"{p:.6f}" for p, _, _ in out), flush=True)
        return

    jobs = [("A", p) for p in panel_A()] + [("B", p) for p in panel_B()]
    t0 = time.time()
    rows = {"A": [], "B": []}
    with Pool(WORKERS) as pool:
        for i, (part, params, out) in enumerate(pool.imap(run_form, jobs, chunksize=8), 1):
            rows[part].append(row_of(part, params, out))
            if i % 256 == 0:
                print(f"  {i}/{len(jobs)} forms, {time.time() - t0:.0f}s", flush=True)
    print(f"Part A: {len(rows['A'])} forms, {8 * len(rows['A'])} cells; Part B: {len(rows['B'])} forms, "
          f"{16 * len(rows['B'])} cells; {time.time() - t0:.0f}s with {WORKERS} workers", flush=True)
    if a.write:
        out_dir = Path(__file__).with_name("results")
        out_dir.mkdir(exist_ok=True)
        for part in ("A", "B"):
            with open(out_dir / f"part_{part.lower()}.csv", "w", newline="") as fh:
                w = csv.writer(fh)
                w.writerow(["part", "p1", "p2", "p3", "phi", "cause", "effect"] if part == "A"
                           else ["part", "p1", "p2", "phi", "cause", "effect"])
                w.writerows(rows[part])


if __name__ == "__main__":
    main()
