"""Coalition-formation account of Shapley membership at n = 4 and n = 5 (O02).

Pre-committed hypotheses: hypotheses.md (commit [study/dec17-o02-shapley-coalition 04b1fc13c] shapley_coalition_formation: lock pre-committed hypotheses (O02)
 2 files changed, 88 insertions(+)
 create mode 100644 org_frontier/studies/shapley_coalition_formation/README.md
 create mode 100644 org_frontier/studies/shapley_coalition_formation/hypotheses.md
04b1fc13c).

Usage (two workers, each takes every other form; deterministic seed 17):
    /workspace/obgs-venv/bin/python org_frontier/studies/shapley_coalition_formation/run.py 0 2
    /workspace/obgs-venv/bin/python org_frontier/studies/shapley_coalition_formation/run.py 1 2

Also runs the mechanism audit of the 8 negative-Shapley core members from shapley_n5_hub
(worker 0 writes results/n5_hub_exceptions.csv).

Environment note: uses PyPhi pinned at b78d0e342 with stub graphillion (setset is only
used by relations/combinatorics paths, not whole-system sia or maximal_complex).
"""
import csv
import itertools
import json
import math
import os
import random
import sys
import time
import warnings

_REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO not in sys.path:
    sys.path.insert(0, _REPO)
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi
from pyphi import exceptions, new_big_phi

from org_frontier.classifier.classifier import cm_from_rules, tpm_from_rules
from org_frontier.threads.shapley_membership._harness import influence, shapley
from foundations.proxy_audit.exact_phi import reachable_states

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

SEED = 17
N_PER_CELL = 40
TOPOLOGIES = ("sequential_entry", "veto_player", "blocking_antagonistic")
SIZES = (4, 5)
HERE = os.path.dirname(os.path.abspath(__file__))
TOL = 1e-9


def _nonconst_tt(rng, k):
    """Draw a non-constant Boolean truth table on k inputs."""
    size = 1 << k
    while True:
        tt = tuple(rng.randint(0, 1) for _ in range(size))
        if len(set(tt)) > 1:
            return tt


def _make_rule(inputs, tt):
    """Return a rule lambda x -> tt[bit-index of inputs]."""
    def _fn(x, _inp=inputs, _tt=tt):
        idx = 0
        for b, node in enumerate(_inp):
            idx |= (x[node] << b)
        return _tt[idx]
    return _fn


def draw_topology_forms(topology, n, n_forms, rng):
    """Generate deterministic structured coalition-formation forms.

    Returns list of (form_id, labels, rules, spec_json).
    """
    labels = tuple(f"N{i}" for i in range(n))
    forms = []
    for k in range(n_forms):
        rules = []
        spec = {"topology": topology, "n": n, "form": k, "nodes": []}

        if topology == "sequential_entry":
            # Node 0 (founder/hub) receives feedback from (1, n-1);
            # Each entrant i >= 1 depends on (i-1, 0).
            for i in range(n):
                inp = (1, n - 1) if i == 0 else (i - 1, 0)
                tt = _nonconst_tt(rng, len(inp))
                rules.append(_make_rule(inp, tt))
                spec["nodes"].append({"node": i, "inputs": list(inp), "tt": "".join(map(str, tt))})

        elif topology == "veto_player":
            # Node 0 (hub) aggregates all parties 0..n-1? Better: all other parties (1..n-1).
            # Node 1 (veto gatekeeper) takes input from (0, 2).
            # Parties i >= 2 update via gate(x[1], f_i(x[0], x[i])) where gate is AND or XOR.
            hub_inp = tuple(range(1, n))
            hub_tt = _nonconst_tt(rng, len(hub_inp))
            rules.append(_make_rule(hub_inp, hub_tt))
            spec["nodes"].append({"node": 0, "role": "hub", "inputs": list(hub_inp), "tt": "".join(map(str, hub_tt))})

            veto_inp = (0, 2)
            veto_tt = _nonconst_tt(rng, 2)
            rules.append(_make_rule(veto_inp, veto_tt))
            spec["nodes"].append({"node": 1, "role": "veto", "inputs": list(veto_inp), "tt": "".join(map(str, veto_tt))})

            for i in range(2, n):
                base_tt = _nonconst_tt(rng, 2)  # on (0, i)
                gate = rng.choice(("AND", "XOR"))
                inp = (1, 0, i)
                # Build 3-input tt indexed by (x[1], x[0], x[i])
                tt = []
                for idx in range(8):
                    v_bit = idx & 1
                    b0 = (idx >> 1) & 1
                    bi = (idx >> 2) & 1
                    base_val = base_tt[b0 | (bi << 1)]
                    val = (v_bit & base_val) if gate == "AND" else (v_bit ^ base_val)
                    tt.append(val)
                tt = tuple(tt)
                rules.append(_make_rule(inp, tt))
                spec["nodes"].append({"node": i, "role": f"gated_{gate}", "inputs": list(inp), "tt": "".join(map(str, tt))})

        elif topology == "blocking_antagonistic":
            # Two competing blocs: Bloc A = {0, 1} (n=4) or {0, 1, 2} (n=5); Bloc B = rest.
            # Each node depends on its own bloc + one antagonistic/inhibitory cross-link from the rival bloc.
            bloc_a = tuple(range(2)) if n == 4 else tuple(range(3))
            bloc_b = tuple(range(2, n)) if n == 4 else tuple(range(3, n))
            for i in range(n):
                own = bloc_a if i in bloc_a else bloc_b
                rival = bloc_b if i in bloc_a else bloc_a
                rival_node = rival[i % len(rival)]
                own_tt = _nonconst_tt(rng, len(own))
                antag = rng.choice(("INHIBIT", "XOR"))
                inp = tuple(own) + (rival_node,)
                tt = []
                k_own = len(own)
                for idx in range(1 << len(inp)):
                    own_idx = idx & ((1 << k_own) - 1)
                    r_bit = (idx >> k_own) & 1
                    base_val = own_tt[own_idx]
                    val = (base_val & (1 - r_bit)) if antag == "INHIBIT" else (base_val ^ r_bit)
                    tt.append(val)
                tt = tuple(tt)
                rules.append(_make_rule(inp, tt))
                spec["nodes"].append({
                    "node": i,
                    "bloc": "A" if i in bloc_a else "B",
                    "antag": antag,
                    "inputs": list(inp),
                    "tt": "".join(map(str, tt)),
                })
        else:
            raise ValueError(f"Unknown topology: {topology}")

        forms.append((k, labels, rules, json.dumps(spec)))
    return forms


def all_partitions(elements):
    """Yield all set partitions of a tuple of elements."""
    if not elements:
        yield ()
        return
    first = elements[0]
    for rest in all_partitions(elements[1:]):
        for i in range(len(rest)):
            yield rest[:i] + (rest[i] + (first,),) + rest[i + 1:]
        yield ((first,),) + rest


def greedy_condensation_value(v, n, first_block=None):
    """Greedy recursive peeling of the maximal subset under v, returning (total_val, partition)."""
    remaining = set(range(n))
    blocks = []
    total = 0.0
    if first_block is not None and len(first_block) >= 2:
        b = tuple(sorted(first_block))
        if v.get(b, 0.0) > TOL:
            blocks.append(b)
            total += v[b]
            remaining -= set(b)
    while len(remaining) >= 2:
        rem_sorted = tuple(sorted(remaining))
        best_s = None
        best_v = 0.0
        for r in range(2, len(rem_sorted) + 1):
            for S in itertools.combinations(rem_sorted, r):
                val = v.get(S, 0.0)
                if val > best_v + TOL:
                    best_v = val
                    best_s = S
        if best_s is None or best_v <= TOL:
            break
        blocks.append(best_s)
        total += best_v
        remaining -= set(best_s)
    for x in sorted(remaining):
        blocks.append((x,))
    return total, tuple(blocks)


def optimal_partition_value(v, n):
    """Globally optimal coalition-structure value max_pi sum_{B in pi} v(B)."""
    best_val = 0.0
    best_pi = tuple((i,) for i in range(n))
    for pi in all_partitions(tuple(range(n))):
        val = sum(v.get(tuple(sorted(B)), 0.0) for B in pi)
        if val > best_val + TOL:
            best_val = val
            best_pi = pi
    return best_val, best_pi


def evaluate_form(rules, labels, audit_log):
    """Run exact IIT-4.0 evaluation for one form and return form-level and node-level metrics."""
    n = len(labels)
    tpm = tpm_from_rules(rules)
    cm = cm_from_rules(rules)
    net = pyphi.Network(tpm, cm=cm, node_labels=labels)
    rstates = list(reachable_states(tpm, n))

    # 1. Compute maximal_complex at each reachable state to find (C*, x*, phi*)
    best_phi = -1.0
    best_s = None
    best_core = ()
    for s in rstates:
        st = tuple((s >> i) & 1 for i in range(n))
        try:
            with warnings.catch_warnings(record=True) as wrec:
                warnings.simplefilter("always")
                mc = new_big_phi.maximal_complex(net, st)
                for w in wrec:
                    audit_log["warnings"].append(f"maximal_complex:{w.category.__name__}:{w.message}")
        except (exceptions.StateUnreachableError, ValueError) as exc:
            audit_log["mc_exceptions"].append(f"{type(exc).__name__}:{exc}")
            continue
        except Exception as exc:
            audit_log["unexpected_exceptions"].append(f"mc:{type(exc).__name__}:{exc}")
            continue
        if isinstance(mc, new_big_phi.NullPhiStructure):
            continue
        phi_val = float(mc.phi)
        if phi_val < -TOL:
            audit_log["negative_mc_phi"] += 1
        if phi_val > best_phi:
            best_phi = phi_val
            best_s = st
            best_core = tuple(sorted(mc.node_indices))

    # 2. Compute coalition values v_agg[S] = max_{s in reachable} sia(S, s).phi
    #    and v_xstar[S] = sia(S, best_s).phi (if best_s is not None)
    v_agg = {(): 0.0}
    v_xstar = {(): 0.0}
    for i in range(n):
        v_agg[(i,)] = 0.0
        v_xstar[(i,)] = 0.0

    for r in range(2, n + 1):
        for S in itertools.combinations(range(n), r):
            best_sub = 0.0
            val_at_star = 0.0
            for s in rstates:
                st = tuple((s >> i) & 1 for i in range(n))
                try:
                    sub = pyphi.Subsystem(net, st, nodes=S)
                    phi_sub = float(new_big_phi.sia(sub).phi)
                    if phi_sub < -TOL:
                        audit_log["negative_sia_phi"] += 1
                    if phi_sub > best_sub:
                        best_sub = phi_sub
                    if best_s is not None and st == best_s:
                        val_at_star = phi_sub
                except Exception as exc:
                    audit_log["sia_exceptions"].append(f"{type(exc).__name__}:{exc}")
            v_agg[S] = best_sub
            v_xstar[S] = val_at_star

    usable = (best_s is not None) and (best_phi > TOL)
    core_set = set(best_core)

    # Check argmax match & ties at x*
    if usable:
        max_v_xstar = max(v_xstar.values())
        argmax_subsets = [S for S, val in v_xstar.items() if len(S) >= 2 and abs(val - max_v_xstar) <= TOL]
        is_argmax = best_core in argmax_subsets
        is_unique_argmax = is_argmax and (len(argmax_subsets) == 1)
        phi_matches_v = abs(best_phi - v_xstar[best_core]) <= 1e-6
        if not phi_matches_v:
            audit_log["phi_vs_v_mismatch"] += 1
        greedy_val, greedy_pi = greedy_condensation_value(v_xstar, n, first_block=best_core)
        opt_val, opt_pi = optimal_partition_value(v_xstar, n)
        greedy_is_opt = (greedy_val >= opt_val - TOL)
    else:
        max_v_xstar = 0.0
        argmax_subsets = []
        is_argmax = False
        is_unique_argmax = False
        phi_matches_v = True
        greedy_val = 0.0
        opt_val = 0.0
        greedy_is_opt = True

    sh_agg = shapley(v_agg, n)
    sh_xstar = shapley(v_xstar, n) if usable else [0.0] * n

    node_rows = []
    for i in range(n):
        others = [j for j in range(n) if j != i]
        best_marg_agg = max(
            v_agg[tuple(sorted(S + (i,)))] - v_agg[tuple(sorted(S))]
            for r in range(len(others) + 1)
            for S in itertools.combinations(others, r)
        )
        best_marg_xstar = max(
            v_xstar[tuple(sorted(S + (i,)))] - v_xstar[tuple(sorted(S))]
            for r in range(len(others) + 1)
            for S in itertools.combinations(others, r)
        ) if usable else 0.0
        in_core = i in core_set
        if usable and in_core:
            core_without_i = tuple(sorted(j for j in best_core if j != i))
            core_marg_xstar = v_xstar[best_core] - v_xstar[core_without_i]
            core_marg_agg = v_agg[best_core] - v_agg[core_without_i]
        elif usable and not in_core:
            core_with_i = tuple(sorted(best_core + (i,)))
            core_marg_xstar = v_xstar[core_with_i] - v_xstar[best_core]
            core_marg_agg = v_agg[core_with_i] - v_agg[best_core]
        else:
            core_marg_xstar = 0.0
            core_marg_agg = 0.0

        # Count how many coalitions S (not containing i) have negative marginal at x*
        neg_coal_count_xstar = 0
        pos_coal_count_xstar = 0
        if usable:
            for r in range(len(others) + 1):
                for S in itertools.combinations(others, r):
                    d = v_xstar[tuple(sorted(S + (i,)))] - v_xstar[tuple(sorted(S))]
                    if d < -TOL:
                        neg_coal_count_xstar += 1
                    elif d > TOL:
                        pos_coal_count_xstar += 1

        node_rows.append({
            "node": labels[i],
            "node_idx": i,
            "in_core": int(in_core),
            "shapley_agg": sh_agg[i],
            "shapley_xstar": sh_xstar[i],
            "best_marg_agg": best_marg_agg,
            "best_marg_xstar": best_marg_xstar,
            "core_marg_xstar": core_marg_xstar,
            "core_marg_agg": core_marg_agg,
            "influence": influence(rules, i, n),
            "neg_coal_count_xstar": neg_coal_count_xstar,
            "pos_coal_count_xstar": pos_coal_count_xstar,
        })

    form_row = {
        "n_reachable": len(rstates),
        "usable": int(usable),
        "core": ",".join(labels[i] for i in best_core),
        "core_size": len(best_core),
        "phi_star": best_phi if usable else 0.0,
        "best_state": "".join(map(str, best_s)) if best_s is not None else "",
        "is_argmax": int(is_argmax),
        "is_unique_argmax": int(is_unique_argmax),
        "n_argmax_ties": len(argmax_subsets),
        "phi_matches_v": int(phi_matches_v),
        "greedy_val": greedy_val,
        "opt_val": opt_val,
        "greedy_is_opt": int(greedy_is_opt),
    }
    return form_row, node_rows


def audit_n5_hub_exceptions(out_csv, audit_log):
    """Audit the 8 negative-Shapley core members from shapley_n5_hub."""
    from org_frontier.studies.shapley_n5_hub.run import LABELS, draw_forms, rules_of
    forms = draw_forms()
    exc_forms = [34, 43, 46, 51, 55, 80, 83, 145]
    with open(out_csv, "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow([
            "form", "node", "core", "phi_star", "best_state", "is_argmax", "n_argmax_ties",
            "shapley_agg", "shapley_xstar", "core_marg_xstar", "core_marg_agg",
            "neg_coal_count_xstar", "pos_coal_count_xstar", "mechanism"
        ])
        for k in exc_forms:
            pf, g = forms[k]
            rules = rules_of(pf, g)
            frow, nrows = evaluate_form(rules, LABELS, audit_log)
            for nr in nrows:
                if nr["in_core"] and nr["shapley_agg"] < -TOL:
                    mech = "B_fixed_state_antagonism" if nr["shapley_xstar"] < -TOL else "A_state_aggregation"
                    wr.writerow([
                        k, nr["node"], frow["core"], f"{frow['phi_star']:.6f}", frow["best_state"],
                        frow["is_argmax"], frow["n_argmax_ties"],
                        f"{nr['shapley_agg']:.6f}", f"{nr['shapley_xstar']:.6f}",
                        f"{nr['core_marg_xstar']:.6f}", f"{nr['core_marg_agg']:.6f}",
                        nr["neg_coal_count_xstar"], nr["pos_coal_count_xstar"], mech
                    ])


def main():
    w, nw = int(sys.argv[1]), int(sys.argv[2])
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else None
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    forms_out = os.path.join(HERE, "results", f"forms_{w}.csv")
    nodes_out = os.path.join(HERE, "results", f"nodes_{w}.csv")
    audit_out = os.path.join(HERE, "results", f"pyphi_audit_{w}.json")

    audit_log = {
        "worker": w,
        "warnings": [],
        "mc_exceptions": [],
        "sia_exceptions": [],
        "unexpected_exceptions": [],
        "negative_mc_phi": 0,
        "negative_sia_phi": 0,
        "phi_vs_v_mismatch": 0,
    }

    # Build the complete deterministic task list across all 6 cells first
    rng = random.Random(SEED)
    tasks = []
    for topo in TOPOLOGIES:
        for n in SIZES:
            cell_forms = draw_topology_forms(topo, n, N_PER_CELL, rng)
            for k, labels, rules, spec_json in cell_forms:
                tasks.append((topo, n, k, labels, rules, spec_json))

    if limit is not None:
        tasks = tasks[:limit]

    t0 = time.time()
    form_fields = [
        "topology", "n", "form", "n_reachable", "usable", "core", "core_size", "phi_star",
        "best_state", "is_argmax", "is_unique_argmax", "n_argmax_ties", "phi_matches_v",
        "greedy_val", "opt_val", "greedy_is_opt", "elapsed_s"
    ]
    node_fields = [
        "topology", "n", "form", "node", "node_idx", "in_core",
        "shapley_agg", "shapley_xstar", "best_marg_agg", "best_marg_xstar",
        "core_marg_xstar", "core_marg_agg", "influence",
        "neg_coal_count_xstar", "pos_coal_count_xstar"
    ]

    done = 0
    with open(forms_out, "w", newline="") as ffh, open(nodes_out, "w", newline="") as nfh:
        fwr = csv.DictWriter(ffh, fieldnames=form_fields)
        nwr = csv.DictWriter(nfh, fieldnames=node_fields)
        fwr.writeheader()
        nwr.writeheader()

        for idx, (topo, n, k, labels, rules, _spec) in enumerate(tasks):
            if idx % nw != w:
                continue
            tf0 = time.time()
            frow, nrows = evaluate_form(rules, labels, audit_log)
            elapsed = time.time() - tf0
            frow_out = {"topology": topo, "n": n, "form": k, "elapsed_s": f"{elapsed:.4f}", **frow}
            for fld in ("phi_star", "greedy_val", "opt_val"):
                frow_out[fld] = f"{frow_out[fld]:.6f}"
            fwr.writerow(frow_out)
            for nr in nrows:
                nr_out = {"topology": topo, "n": n, "form": k, **nr}
                for fld in ("shapley_agg", "shapley_xstar", "best_marg_agg", "best_marg_xstar",
                            "core_marg_xstar", "core_marg_agg", "influence"):
                    nr_out[fld] = f"{nr_out[fld]:.6f}"
                nwr.writerow(nr_out)
            ffh.flush()
            nfh.flush()
            done += 1

    if w == 0 and limit is None:
        audit_n5_hub_exceptions(os.path.join(HERE, "results", "n5_hub_exceptions.csv"), audit_log)

    audit_log["elapsed_s"] = round(time.time() - t0, 2)
    audit_log["forms_done"] = done
    # Deduplicate warning/exception lists with counts for compact JSON
    for key in ("warnings", "mc_exceptions", "sia_exceptions", "unexpected_exceptions"):
        counts = {}
        for item in audit_log[key]:
            counts[item] = counts.get(item, 0) + 1
        audit_log[key] = counts

    with open(audit_out, "w") as afh:
        json.dump(audit_log, afh, indent=2)

    print(f"worker {w}/{nw}: done {done} forms in {time.time() - t0:.1f}s -> {forms_out}")


if __name__ == "__main__":
    main()
