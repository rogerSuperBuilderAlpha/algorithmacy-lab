"""Exploratory tables (not pre-registered) from results/results.json written by run.py --write.

python -m org_frontier.studies.parity_party_memory.summarize
"""
import json
from collections import Counter
from pathlib import Path

ROWS = json.loads((Path(__file__).with_name("results") / "results.json").read_text())["rows"]
NAMES = {"1010": "copy", "0101": "invert", "0110": "toggle", "1001": "untoggle"}
TOL = 1e-9


def reads_s(n):
    return n[0] != n[1] or n[2] != n[3]


def kind(n):
    if n in NAMES:
        return NAMES[n]
    return "memory-gate" if reads_s(n) else "ignores-S"


def main():
    for eta in (0.0, 0.1):
        for med in ("XOR", "XNOR", "AND"):
            rs = [r for r in ROWS if r["eta"] == eta and r["mediator"] == med and reads_s(r["h_W"]) and reads_s(r["h_C"])]
            c = Counter(round(r["whole_phi"], 6) for r in rs)
            print(f"eta={eta:.1f} {med:<4} both parties read S: n={len(rs)} values {dict(sorted(c.items()))}")
    det = [r for r in ROWS if r["eta"] == 0.0 and r["mediator"] == "XOR"]
    up = [r for r in det if r["whole_phi"] > 0.5 + TOL]
    cores = Counter((r["core_size"], round(r["core_phi"], 6)) for r in up)
    print(f"det XOR forms above 0.5: {len(up)}; (core size, core phi) {dict(cores)}")
    print(f"det XOR forms above 0.5 by party kinds: "
          f"{dict(Counter('/'.join(sorted((kind(r['h_W']), kind(r['h_C'])))) for r in up))}")
    low = [(kind(r["h_W"]) + ":" + r["h_W"], kind(r["h_C"]) + ":" + r["h_C"], r["core"], round(r["core_phi"], 6))
           for r in det if abs(r["whole_phi"] - 1 / 3) < 1e-6]
    print(f"det XOR forms at 0.333333: {low}")
    simple = [r for r in det if r["h_W"] in NAMES and r["h_C"] in NAMES]
    print("det XOR, simple party rules (whole / core / core phi):")
    for r in simple:
        print(f"  {NAMES[r['h_W']]:<8} {NAMES[r['h_C']]:<8} {r['whole_phi']:.6f} {r['core'] or '-'} {r['core_phi']:.6f}")
    tri = [r for r in det if r["whole_phi"] > TOL and r["core"] == "W+S+C"]
    print(f"det XOR forms whose core is the whole triad: {len(tri)}, whole phi values "
          f"{dict(Counter(round(r['whole_phi'], 6) for r in tri))}")
    n1 = {(r["h_W"], r["h_C"]): r for r in ROWS if r["eta"] == 0.1 and r["mediator"] == "XOR"}
    print(f"eta=0.1 XOR of the det-1.0 forms: {dict(Counter(round(n1[(r['h_W'], r['h_C'])]['whole_phi'], 6) for r in up))}")


if __name__ == "__main__":
    main()
