"""Does PyPhi's default verdict depend on how the nodes are numbered?

PyPhi picks, among tied cause states, the one with the lowest state index (verified in studies/default_tie_rule). So
the default verdict of a network under any renumbering of its nodes can be computed from ONE tie-aware run of the
original numbering: record, per reachable state, every tied cause state and the Phi of each tie choice; then for a node
permutation, move the bits of every tied state, take the lowest index, and read its Phi.

Assumptions (checked in studies/numbering_anatomy and studies/default_flag): no effect-side ties (the effect state is
unique), and the renamed network is the original with its nodes relabelled.

    table = tie_table(tpm_sbn, cm)                      # one PyPhi run
    flag = numbering_flag(table, perms, n)              # no PyPhi
    flag = form_numbering_flag(rules)                   # all n! renamings of a rule-defined form (one PyPhi run)
"""
from __future__ import annotations

import itertools
from typing import Iterable, Sequence

import numpy as np
import pyphi
from pyphi import new_big_phi
from pyphi.new_big_phi import SystemStateSpecification

from foundations.proxy_audit.exact_phi import reachable_states
from org_frontier.classifier.classifier import PHI_EPS


def _idx(state) -> int:
    return sum(int(b) << i for i, b in enumerate(state))


def tie_table(tpm_sbn: np.ndarray, cm: np.ndarray) -> list[dict]:
    """One tie-aware run. Per reachable state: [(cause_index, effect_index, phi), ...] over every tie choice."""
    n = cm.shape[0]
    net = pyphi.Network(tpm_sbn, cm=cm)
    out = []
    for s in reachable_states(tpm_sbn, n):
        sub = pyphi.Subsystem(net, tuple((s >> i) & 1 for i in range(n)))
        si = new_big_phi.system_intrinsic_information(sub)
        causes = si.cause.ties or [si.cause]
        effects = si.effect.ties or [si.effect]
        ties = [[_idx(c.state), _idx(e.state), float(new_big_phi.sia(
            sub, system_state=SystemStateSpecification(cause=c, effect=e)).phi)]
            for c, e in itertools.product(causes, effects)]
        out.append(dict(state=s, ties=ties))
    return out


def move_state(index: int, perm: Sequence[int], n: int) -> int:
    """State index after relabelling node m as perm[m] (bit m moves to bit perm[m])."""
    new = 0
    for m in range(n):
        new |= ((index >> m) & 1) << perm[m]
    return new


def default_phi_under(table: list[dict], perm: Sequence[int], n: int) -> float:
    """Default (lowest-index tied cause state) Phi of the relabelled network. Valid when no state has effect-side ties."""
    best = 0.0
    for st in table:
        if len({t[1] for t in st["ties"]}) > 1:
            raise ValueError("effect-side ties present; the one-run model does not apply")
        pick = min(st["ties"], key=lambda t: move_state(t[0], perm, n))
        best = max(best, pick[2])
    return best


def numbering_flag(table: list[dict], perms: Iterable[Sequence[int]], n: int, eps: float = PHI_EPS) -> dict:
    """binds_count of the given relabellings, and whether the default verdict depends on the numbering."""
    perms = list(perms)
    binds = [default_phi_under(table, p, n) > eps for p in perms]
    return dict(binds_count=sum(binds), total=len(perms), sensitive=0 < sum(binds) < len(perms))


def relabel_rules(rules: Sequence, perm: Sequence[int]) -> list:
    """Rules of the network in which node m is renamed perm[m]: new node perm[j] computes old rule j on the old state."""
    n = len(rules)
    new = [None] * n
    for j in range(n):
        def rule(x, j=j):
            return rules[j](tuple(x[perm[m]] for m in range(n)))
        new[perm[j]] = rule
    return new


def form_numbering_flag(rules: Sequence, eps: float = PHI_EPS) -> dict:
    """Does the default verdict of a rule-defined form depend on how its n nodes are numbered?

    One tie-aware PyPhi run, then every one of the n! renamings is scored without PyPhi. Returns
    ``applicable=False`` (and no verdict) when some state has effect-side ties."""
    from org_frontier.classifier.classifier import cm_from_rules, tpm_from_rules

    n = len(rules)
    table = tie_table(tpm_from_rules(rules), cm_from_rules(rules))
    perms = list(itertools.permutations(range(n)))
    try:
        out = numbering_flag(table, perms, n, eps)
    except ValueError:
        return dict(applicable=False, n=n, binds_count=None, total=len(perms), sensitive=None)
    return dict(applicable=True, n=n, **out)
