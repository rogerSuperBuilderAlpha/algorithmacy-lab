"""A prospective test of the late-stop class (prediction side, no PyPhi call).

The class and the exact stop rule come from `late_stop_classes` (PR #1126) and `early_stop_rule` (PR #1113), both fitted or tested only up to m = 5 people.
Here: new noise settings at m = 5 and the first run at m = 6 (7 nodes, 61,888 cuts in PyPhi's list). The stop position is predicted by `early_stop_rule.laws.cell_rule`.
Late class: hub on and (k = 2 with exactly one person on, or k = m - 1 with m - 1 people on). Never stops: tight uniform (everyone off with k = 1, or everyone on with k = m).
"""
from itertools import product

from org_frontier.studies.late_stop_classes.laws import in_late_class, tight_uniform  # noqa: F401
from org_frontier.studies.early_stop_rule.laws import cell_rule  # noqa: F401
from org_frontier.studies.system_phi_any_state.laws import pyphi_order  # noqa: F401

HOLD_OUT = [(5, (1, 2, 3, 4, 5), ((0.07, 0.33), (0.22, 0.18))),
            (6, (1, 2, 3, 4, 5, 6), ((0.12, 0.30),))]
# Control: p = 0.5 tight cells must stop at position 1 (as in late_stop_classes C1)
CONTROL = [(5, (1, 5), ((0.5, 0.12),)), (6, (1, 6), ((0.5, 0.12),))]
# Tight cells at m = 6 with p != 0.5 would read all 61,888 cuts; they are predicted (never stop) but not run (time)
NOT_RUN_TIGHT_M = 6


def _cells(spec, only_tight=False):
    out = []
    for m, ks, pqs in spec:
        for k in ks:
            for p, q in pqs:
                for x in product((0, 1), repeat=m + 1):
                    if only_tight and not tight_uniform(m, k, x):
                        continue
                    out.append((m, k, p, q, x))
    return out


def cells():
    return _cells(HOLD_OUT)


def control_cells():
    return _cells(CONTROL, only_tight=True)


def run_cells():
    return [c for c in cells() if not (c[0] == NOT_RUN_TIGHT_M and tight_uniform(c[0], c[1], c[4]))]


def cell_key(m, k, p, q, x):
    return f"{m},{k},{p},{q},{''.join(map(str, x))}"
