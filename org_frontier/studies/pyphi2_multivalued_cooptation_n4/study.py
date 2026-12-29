"""PyPhi 2.0 study: Mixed-arity ternary platform cooptation (n = 4, alphabet (3, 2, 2, 2))."""

from __future__ import annotations

import json
import sys
import time
import tracemalloc
from pathlib import Path

import numpy as np
import pyphi

ARITIES = (3, 2, 2, 2)
COUPLINGS = [0.0, 0.25, 0.5, 0.75, 1.0]
REGIMES = ["reciprocal_reason", "coercive_threat"]
FORMALISMS = ["IIT_4_0_2023", "IIT_4_0_2026"]
EPS = 0.08


def all_mixed_states(arities: tuple[int, ...]) -> list[tuple[int, ...]]:
    """Enumerate states in little-endian order matching PyPhi's F-order."""
    n_states = int(np.prod(arities))
    states = []
    for idx in range(n_states):
        rem = idx
        st = []
        for k in arities:
            st.append(rem % k)
            rem //= k
        states.append(tuple(st))
    return states


def build_unit_marginals(
    regime: str, coupling: float, eps: float = EPS
) -> list[np.ndarray]:
    """Build per-unit marginal arrays of shape (*ARITIES, k_u) in F-order."""
    states = all_mixed_states(ARITIES)
    n_states = len(states)
    p_plat = np.zeros((n_states, 3), dtype=float)
    p_agents = [np.zeros((n_states, 2), dtype=float) for _ in range(3)]

    for idx, (p, a0, a1, a2) in enumerate(states):
        agents = (a0, a1, a2)
        agent_sum = a0 + a1 + a2

        # Platform P transition: self-persistence vs agent-driven feedback
        p_self = np.full(3, eps / 2.0, dtype=float)
        p_self[(p + 1) % 3] = 1.0 - eps

        if regime == "reciprocal_reason":
            # Platform responds to agent parity/count (differentiated 3-way feedback)
            tgt_p = (agent_sum + p) % 3
        elif regime == "coercive_threat":
            # Coercive platform collapses toward threat (0) unless all agents align
            tgt_p = 2 if agent_sum == 3 else 0
        else:
            raise ValueError(regime)

        p_coupled = np.full(3, eps / 2.0, dtype=float)
        p_coupled[tgt_p] = 1.0 - eps
        p_plat[idx] = (1.0 - coupling) * p_self + coupling * p_coupled

        # Binary agents A0, A1, A2
        for j in range(3):
            nbr_l = agents[(j - 1) % 3]
            nbr_r = agents[(j + 1) % 3]
            local_tgt = nbr_l ^ nbr_r
            p_loc = (1.0 - eps) if local_tgt == 1 else eps

            if regime == "reciprocal_reason":
                # P=0 (threat) suppresses, P=1 (neutral) preserves XOR, P=2 (reason) flips/integrates
                if p == 0:
                    c_tgt = nbr_l & nbr_r
                elif p == 1:
                    c_tgt = nbr_l ^ nbr_r
                else:
                    c_tgt = 1 - (nbr_l ^ nbr_r)
            else:
                # Coercive threat: P=0 forces agent OFF, P=1 forces AND, P=2 allows OR
                if p == 0:
                    c_tgt = 0
                elif p == 1:
                    c_tgt = nbr_l & nbr_r
                else:
                    c_tgt = nbr_l | nbr_r

            p_c = (1.0 - eps) if c_tgt == 1 else eps
            p1 = (1.0 - coupling) * p_loc + coupling * p_c
            p_agents[j][idx, 0] = 1.0 - p1
            p_agents[j][idx, 1] = p1

    raw = [p_plat, *p_agents]
    return [arr.reshape(*ARITIES, k, order="F") for arr, k in zip(raw, ARITIES, strict=True)]


def permute_marginals(
    margs: list[np.ndarray], arities: tuple[int, ...], perm: tuple[int, ...]
) -> tuple[list[np.ndarray], tuple[int, ...]]:
    """Permute unit order: new unit i is old unit perm[i]."""
    new_arities = tuple(arities[p] for p in perm)
    n = len(perm)
    new_margs = []
    for i, old_u in enumerate(perm):
        # Transpose input axes by perm, keep output axis last
        arr = np.transpose(margs[old_u], (*perm, n))
        new_margs.append(np.ascontiguousarray(arr))
    return new_margs, new_arities


def relabel_marginals(
    margs: list[np.ndarray], arities: tuple[int, ...], state_perms: tuple[tuple[int, ...], ...]
) -> list[np.ndarray]:
    """Relabel each unit's state alphabet: new state v corresponds to old state state_perms[u][v]."""
    n = len(arities)
    idx_mesh = np.ix_(*[list(sp) for sp in state_perms])
    out = []
    for u, arr in enumerate(margs):
        # Reindex input axes
        reindexed = arr[(*idx_mesh, slice(None))]
        # Reindex output axis for unit u
        reindexed = reindexed[..., list(state_perms[u])]
        out.append(np.ascontiguousarray(reindexed))
    return out


def run_study(out_path: Path) -> dict:
    tracemalloc.start()
    t0 = time.perf_counter()

    states = all_mixed_states(ARITIES)
    grid = []
    summary = {}
    for regime in REGIMES:
        summary[regime] = {}
        for c in COUPLINGS:
            margs = build_unit_marginals(regime, c)
            sub = pyphi.Substrate(marginals=margs, alphabet=ARITIES)
            summary[regime][str(c)] = {}
            for form in FORMALISMS:
                preset = pyphi.iit4_2023 if form == "IIT_4_0_2023" else pyphi.iit4_2026
                phis = []
                with pyphi.config.override(**preset, progress_bars=False):
                    for st in states:
                        phi_s = float(pyphi.System(sub, st).sia().phi)
                        phis.append(phi_s)
                        grid.append(
                            {
                                "regime": regime,
                                "coupling": c,
                                "formalism": form,
                                "state": list(st),
                                "phi_s": phi_s,
                            }
                        )
                summary[regime][str(c)][form] = {
                    "mean_phi_s": float(np.mean(phis)),
                    "max_phi_s": float(np.max(phis)),
                    "n_positive": int(sum(1 for x in phis if x > 1e-12)),
                }

    # 16 invariance checks (8 unit permutations + 8 mixed-arity state relabelings)
    inv_errors = []
    inv_cases = [
        ("reciprocal_reason", 0.5, (2, 1, 0, 1)),
        ("reciprocal_reason", 1.0, (1, 0, 1, 0)),
        ("coercive_threat", 0.5, (0, 1, 1, 0)),
        ("coercive_threat", 1.0, (2, 1, 1, 1)),
    ]
    perm = (2, 0, 3, 1)  # Moves ternary platform from index 0 to index 1
    state_perms = ((2, 0, 1), (1, 0), (0, 1), (1, 0))  # Cyclic shift on ternary P + flips on binary agents
    inv_state_perms = tuple(
        tuple(sp.index(v) for v in range(len(sp))) for sp in state_perms
    )

    for regime, c, st in inv_cases:
        margs = build_unit_marginals(regime, c)
        sub = pyphi.Substrate(marginals=margs, alphabet=ARITIES)

        margs_p, ar_p = permute_marginals(margs, ARITIES, perm)
        sub_p = pyphi.Substrate(marginals=margs_p, alphabet=ar_p)
        st_p = tuple(st[p] for p in perm)

        margs_r = relabel_marginals(margs, ARITIES, state_perms)
        sub_r = pyphi.Substrate(marginals=margs_r, alphabet=ARITIES)
        st_r = tuple(inv_state_perms[u][st[u]] for u in range(4))

        for form in FORMALISMS:
            preset = pyphi.iit4_2023 if form == "IIT_4_0_2023" else pyphi.iit4_2026
            with pyphi.config.override(**preset, progress_bars=False):
                p0 = float(pyphi.System(sub, st).sia().phi)
                pp = float(pyphi.System(sub_p, st_p).sia().phi)
                pr = float(pyphi.System(sub_r, st_r).sia().phi)
            inv_errors.append(abs(p0 - pp))
            inv_errors.append(abs(p0 - pr))

    elapsed = round(time.perf_counter() - t0, 3)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    result = {
        "study": "pyphi2_multivalued_cooptation_n4",
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "elapsed_s": elapsed,
        "peak_memory_mb": round(peak / (1024 * 1024), 3),
        "n_evaluations": len(grid),
        "n_invariance": len(inv_errors),
        "max_invariance_err": float(max(inv_errors)) if inv_errors else 0.0,
        "n_invariance_failures": int(sum(1 for e in inv_errors if e > 1e-12)),
        "summary": summary,
        "grid": grid,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, indent=2) + "\n")
    return result


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("results/summary.json")
    res = run_study(out)
    print(
        f"Study 17 ({res['pyphi_version']}): {res['n_evaluations']} evals + "
        f"{res['n_invariance']} inv in {res['elapsed_s']}s, "
        f"peak {res['peak_memory_mb']} MB, inv_fail={res['n_invariance_failures']} "
        f"(max_err={res['max_invariance_err']:.3e})"
    )
