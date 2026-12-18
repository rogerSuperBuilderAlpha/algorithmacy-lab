"""Analyze shapley_coalition_formation (O02) results and test pre-committed hypotheses H1-H4.

Run:  python org_frontier/studies/shapley_coalition_formation/analyze.py
"""
import csv
import glob
import os
import sys

_REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO not in sys.path:
    sys.path.insert(0, _REPO)

from org_frontier.threads.shapley_membership._harness import auc

HERE = os.path.dirname(os.path.abspath(__file__))
TOPOLOGIES = ("sequential_entry", "veto_player", "blocking_antagonistic")
SIZES = (4, 5)
TOL = 1e-9


def load_csvs(pattern):
    rows = []
    for path in sorted(glob.glob(os.path.join(HERE, "results", pattern))):
        with open(path) as fh:
            rows.extend(csv.DictReader(fh))
    return rows


def main():
    forms = load_csvs("forms_*.csv")
    nodes = load_csvs("nodes_*.csv")
    hub_exc = load_csvs("n5_hub_exceptions.csv")

    for r in forms:
        r["n"] = int(r["n"])
        r["form"] = int(r["form"])
        r["usable"] = int(r["usable"])
        r["core_size"] = int(r["core_size"])
        r["phi_star"] = float(r["phi_star"])
        r["is_argmax"] = int(r["is_argmax"])
        r["is_unique_argmax"] = int(r["is_unique_argmax"])
        r["n_argmax_ties"] = int(r["n_argmax_ties"])
        r["phi_matches_v"] = int(r["phi_matches_v"])
        r["greedy_val"] = float(r["greedy_val"])
        r["opt_val"] = float(r["opt_val"])
        r["greedy_is_opt"] = int(r["greedy_is_opt"])

    form_map = {(r["topology"], r["n"], r["form"]): r for r in forms}

    for r in nodes:
        r["n"] = int(r["n"])
        r["form"] = int(r["form"])
        r["in_core"] = int(r["in_core"])
        for k in ("shapley_agg", "shapley_xstar", "best_marg_agg", "best_marg_xstar",
                  "core_marg_xstar", "core_marg_agg", "influence"):
            r[k] = float(r[k])
        r["neg_coal_count_xstar"] = int(r["neg_coal_count_xstar"])
        r["pos_coal_count_xstar"] = int(r["pos_coal_count_xstar"])

    usable_forms = [f for f in forms if f["usable"]]
    usable_keys = {(f["topology"], f["n"], f["form"]) for f in usable_forms}
    usable_nodes = [r for r in nodes if (r["topology"], r["n"], r["form"]) in usable_keys]

    print("=" * 88)
    print("SHAPLEY COALITION FORMATION (O02) — n=4 and n=5 structured topologies")
    print("=" * 88)
    print(f"Total forms: {len(forms)}  |  Usable (Phi > 0): {len(usable_forms)}  |  Node obs (usable): {len(usable_nodes)}")

    # 1. Per-cell AUC and negative-Shapley rates
    print("\n[1] Per-cell rank-AUC (usable forms) and negative-Shapley core members")
    print(f"{'topology':<22} {'n':>2} {'usable':>6} {'AUC_agg':>8} {'AUC_x*':>8} {'AUC_inf':>8} "
          f"{'core_n':>6} {'neg_agg_in':>10} {'neg_x*_in':>10}")
    h2_pass = True
    cell_stats = {}
    for topo in TOPOLOGIES:
        for n in SIZES:
            cf = [f for f in usable_forms if f["topology"] == topo and f["n"] == n]
            cn = [r for r in usable_nodes if r["topology"] == topo and r["n"] == n]
            a_agg = auc([(r["shapley_agg"], r["in_core"]) for r in cn])
            a_xst = auc([(r["shapley_xstar"], r["in_core"]) for r in cn])
            a_inf = auc([(r["influence"], r["in_core"]) for r in cn])
            core_nodes = [r for r in cn if r["in_core"]]
            neg_agg_in = [r for r in core_nodes if r["shapley_agg"] < -TOL]
            neg_xst_in = [r for r in core_nodes if r["shapley_xstar"] < -TOL]
            if not (a_xst > a_agg and a_agg > a_inf):
                h2_pass = False
            cell_stats[(topo, n)] = {
                "usable": len(cf), "a_agg": a_agg, "a_xst": a_xst, "a_inf": a_inf,
                "core_n": len(core_nodes), "neg_agg_in": len(neg_agg_in), "neg_xst_in": len(neg_xst_in)
            }
            print(f"{topo:<22} {n:>2} {len(cf):>6} {a_agg:>8.3f} {a_xst:>8.3f} {a_inf:>8.3f} "
                  f"{len(core_nodes):>6} {len(neg_agg_in):>10} {len(neg_xst_in):>10}")

    # Pooled AUCs
    p_agg = auc([(r["shapley_agg"], r["in_core"]) for r in usable_nodes])
    p_xst = auc([(r["shapley_xstar"], r["in_core"]) for r in usable_nodes])
    p_bma = auc([(r["best_marg_agg"], r["in_core"]) for r in usable_nodes])
    p_bmx = auc([(r["best_marg_xstar"], r["in_core"]) for r in usable_nodes])
    p_inf = auc([(r["influence"], r["in_core"]) for r in usable_nodes])
    print(f"\nPooled rank-AUC: shapley_x*={p_xst:.3f}, shapley_agg={p_agg:.3f}, "
          f"best_marg_x*={p_bmx:.3f}, best_marg_agg={p_bma:.3f}, influence={p_inf:.3f}")

    # 2. H1: Mechanism audit of negative-Shapley core members (n5_hub + structured)
    print("\n[2] Negative-Shapley core members — Mechanism A (state-agg) vs Mechanism B (fixed-state antagonism)")
    hub_mech_a = sum(1 for r in hub_exc if r["mechanism"] == "A_state_aggregation")
    hub_mech_b = sum(1 for r in hub_exc if r["mechanism"] == "B_fixed_state_antagonism")
    hub_pos_marg = sum(1 for r in hub_exc if float(r["core_marg_xstar"]) > TOL)
    print(f"  shapley_n5_hub exceptions (n={len(hub_exc)}): Mechanism A={hub_mech_a}, Mechanism B={hub_mech_b}, "
          f"core_marg_x* > 0: {hub_pos_marg}/{len(hub_exc)}")

    core_all = [r for r in usable_nodes if r["in_core"]]
    neg_any_in = [r for r in core_all if r["shapley_agg"] < -TOL or r["shapley_xstar"] < -TOL]
    neg_agg_only = [r for r in core_all if r["shapley_agg"] < -TOL and r["shapley_xstar"] >= -TOL]
    neg_xst_all = [r for r in core_all if r["shapley_xstar"] < -TOL]
    neg_both = [r for r in core_all if r["shapley_agg"] < -TOL and r["shapley_xstar"] < -TOL]
    neg_xst_only = [r for r in core_all if r["shapley_agg"] >= -TOL and r["shapley_xstar"] < -TOL]

    non_tied_neg_bad = [
        r for r in neg_any_in
        if r["core_marg_xstar"] <= TOL and form_map[(r["topology"], r["n"], r["form"])]["n_argmax_ties"] == 1
    ]
    all_neg_pos_marg = sum(1 for r in neg_any_in if r["core_marg_xstar"] > TOL)
    all_neg_zero_or_neg = [r for r in neg_any_in if r["core_marg_xstar"] <= TOL]

    print(f"  Structured forms (240): total core members={len(core_all)}, any negative Shapley={len(neg_any_in)}")
    print(f"    Mechanism A (sh_agg < 0, sh_x* >= 0): {len(neg_agg_only)}")
    print(f"    Mechanism B (sh_x* < 0):              {len(neg_xst_all)} "
          f"(both<0: {len(neg_both)}, sh_x*<0 only: {len(neg_xst_only)})")
    print(f"    core_marg_x* > 0 among neg-Shapley core members: {all_neg_pos_marg}/{len(neg_any_in)} "
          f"(non-tied <=0: {len(non_tied_neg_bad)})")
    if all_neg_zero_or_neg:
        print("    Cases with core_marg_x* <= 0:")
        for r in all_neg_zero_or_neg[:10]:
            f = form_map[(r["topology"], r["n"], r["form"])]
            print(f"      {r['topology']} n={r['n']} form={r['form']} {r['node']} "
                  f"sh_agg={r['shapley_agg']:.4f} sh_x*={r['shapley_xstar']:.4f} "
                  f"core_marg_x*={r['core_marg_xstar']:.4f} ties={f['n_argmax_ties']} phi_match={f['phi_matches_v']}")

    # 3. H3: Topology rates of negative-Shapley core members
    print("\n[3] Negative-Shapley core rate by topology (H3)")
    topo_rates = {}
    for topo in TOPOLOGIES:
        tc = [r for r in core_all if r["topology"] == topo]
        na = sum(1 for r in tc if r["shapley_agg"] < -TOL)
        nx = sum(1 for r in tc if r["shapley_xstar"] < -TOL)
        topo_rates[topo] = (na / len(tc), nx / len(tc), na, nx, len(tc))
        print(f"  {topo:<22}: sh_agg<0 {na:>3}/{len(tc):<3} ({100*na/len(tc):5.2f}%)  |  "
              f"sh_x*<0 {nx:>3}/{len(tc):<3} ({100*nx/len(tc):5.2f}%)")
    other_c = [r for r in core_all if r["topology"] != "blocking_antagonistic"]
    other_na = sum(1 for r in other_c if r["shapley_agg"] < -TOL)
    other_nx = sum(1 for r in other_c if r["shapley_xstar"] < -TOL)
    blk_ra, blk_rx, _, _, _ = topo_rates["blocking_antagonistic"]
    oth_ra, oth_rx = other_na / len(other_c), other_nx / len(other_c)
    print(f"  seq+veto pooled       : sh_agg<0 {other_na:>3}/{len(other_c):<3} ({100*oth_ra:5.2f}%)  |  "
          f"sh_x*<0 {other_nx:>3}/{len(other_c):<3} ({100*oth_rx:5.2f}%)")

    # 4. H4: Coalition-formation rules
    print("\n[4] Coalition-formation rules at x* (H4)")
    n_argmax = sum(f["is_argmax"] for f in usable_forms)
    n_unique = sum(f["is_unique_argmax"] for f in usable_forms)
    n_phi_match = sum(f["phi_matches_v"] for f in usable_forms)
    n_greedy_opt = sum(f["greedy_is_opt"] for f in usable_forms)
    non_tied_core_bad = [
        r for r in core_all
        if r["core_marg_xstar"] <= TOL and form_map[(r["topology"], r["n"], r["form"])]["n_argmax_ties"] == 1
    ]
    all_core_pos_marg = sum(1 for r in core_all if r["core_marg_xstar"] > TOL)
    print(f"  Argmax match (C* in argmax v_x*): {n_argmax}/{len(usable_forms)} ({100*n_argmax/len(usable_forms):.2f}%) "
          f"[unique: {n_unique}/{len(usable_forms)}]")
    print(f"  phi_star == v_x*(C*):             {n_phi_match}/{len(usable_forms)}")
    print(f"  Internal stability (marg_x* > 0): {all_core_pos_marg}/{len(core_all)} "
          f"(non-tied <=0: {len(non_tied_core_bad)})")
    print(f"  Greedy condensation optimal:      {n_greedy_opt}/{len(usable_forms)} ({100*n_greedy_opt/len(usable_forms):.2f}%)")

    # Show any non-argmax or phi_mismatch forms
    bad_argmax = [f for f in usable_forms if not f["is_argmax"] or not f["phi_matches_v"]]
    if bad_argmax:
        print(f"  Forms with is_argmax=0 or phi_matches_v=0 ({len(bad_argmax)}):")
        for f in bad_argmax:
            print(f"    {f['topology']} n={f['n']} form={f['form']} core={f['core']} "
                  f"phi*={f['phi_star']:.6f} is_argmax={f['is_argmax']} phi_match={f['phi_matches_v']}")

    # Verdicts
    h1 = (hub_pos_marg == len(hub_exc)) and (len(non_tied_neg_bad) == 0) and (len(neg_xst_all) >= 1)
    h2 = h2_pass
    h3 = (blk_ra > oth_ra) and (blk_rx > oth_rx)
    h4 = (n_argmax == len(usable_forms)) and (len(non_tied_core_bad) == 0) and (n_greedy_opt / len(usable_forms) >= 0.80)

    s = lambda b: "SUPPORTED" if b else "REFUTED"
    print("\n[5] Pre-committed hypotheses")
    print(f"  H1 two-mechanism + positive core marginal: {s(h1)}")
    print(f"  H2 sh_x* > sh_agg > influence (all 6):     {s(h2)}")
    print(f"  H3 blocking_antagonistic highest neg rate: {s(h3)}")
    print(f"  H4 coalition-formation rules (argmax/stab/greedy): {s(h4)}")

    if h1 and h2 and h3 and h4:
        verdict = "COALITION_ACCOUNT_SUPPORTED"
    elif h1 and h4:
        verdict = "COALITION_ACCOUNT_PARTIAL"
    else:
        verdict = "COALITION_ACCOUNT_REFUTED"
    print(f"verdict: {verdict}")
    print("=" * 88)


if __name__ == "__main__":
    main()
