"""Score platform_grain hypotheses from results/results_T.json and results_M.json.

Run:  python -m org_frontier.studies.platform_grain.analyze
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
E = 1e-9


def main():
    T = json.load(open(os.path.join(HERE, "results", "results_T.json")))["T"]
    M = json.load(open(os.path.join(HERE, "results", "results_M.json")))["M"]
    k2pos = [r for r in T if r["phi_k2"] > E]
    print(f"T-H1 k=2 whole phi > 0 in {len(k2pos)}/{len(T)} cases: {'SUPPORTED' if not k2pos else 'REFUTED'}")
    pos1 = [r for r in T if r["phi_k1"] > E]
    lost3 = [r for r in pos1 if r["phi_k3"] <= E]
    print(f"T-H2 k=1 integrated cases {len(pos1)}; of these zero at k=3: {len(lost3)}: {'SUPPORTED' if not lost3 else 'REFUTED'}")
    new = [r for r in T if r["phi_k1"] <= E and (r["phi_k2"] > E or r["phi_k3"] > E)]
    print(f"T-H3 cases zero at k=1 but integrated at k=2 or 3: {len(new)}: {'SUPPORTED' if not new else 'REFUTED'}")
    n1 = [r for r in pos1 if r["eta"] == 0.1]
    notlow = [r for r in n1 if not r["phi_k3"] < r["phi_k1"] - E]
    print(f"T-H4 noisy integrated cases {len(n1)}; k=3 not lower: {len(notlow)}: {'SUPPORTED' if not notlow else 'REFUTED'}")
    for eta in (0.0, 0.1):
        vals = {}
        for r in T:
            if r["eta"] == eta:
                key = (r["phi_k1"], r["phi_k2"], r["phi_k3"])
                vals[key] = vals.get(key, 0) + 1
        for key, c in sorted(vals.items(), reverse=True):
            print(f"  eta={eta} (k1, k2, k3) = ({key[0]:.6f}, {key[1]:.6f}, {key[2]:.6f}): {c} forms")
    for r in new:
        print(f"  slow-only: gate {r['gate']} pw={r['pw']} pc={r['pc']} eta={r['eta']} k2 {r['phi_k2']:.6f} k3 {r['phi_k3']:.6f}")
    m = {(r["form"], r["eta"], r["map"]): r for r in M}
    h1 = all(abs(m[(f, 0.0, "AND")]["macro_phi"] - 2.0) < 1e-6 for f in ("M1_twin_servers", "M2_split_intake"))
    print(f"M-H1 M1/M2 macro 2.0 at eta 0: {'SUPPORTED' if h1 else 'REFUTED'}")
    h2 = all(m[(f, e, "AND")]["macro_phi"] > m[(f, e, "AND")]["micro_phi"] + E
             for f in ("M1_twin_servers", "M2_split_intake") for e in (0.0, 0.1))
    print(f"M-H2 M1/M2 macro > micro: {'SUPPORTED' if h2 else 'REFUTED'}")
    h3 = all(r["macro_phi"] < r["micro_phi"] - E for r in M if r["form"] == "M3_relay")
    print(f"M-H3 M3 macro < micro: {'SUPPORTED' if h3 else 'REFUTED'}")
    for r in M:
        print(f"  {r['form']} eta={r['eta']} map={r['map']}: micro {r['micro_phi']:.6f} macro {r['macro_phi']:.6f}")


if __name__ == "__main__":
    main()
