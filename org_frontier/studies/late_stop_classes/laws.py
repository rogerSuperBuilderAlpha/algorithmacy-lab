"""Which cells make PyPhi's walk over cuts stop late or never (prediction side, no PyPhi call).

Never stops (derived): the walk never stops exactly when x is "tight uniform": every person and the hub are off and k = 1, or every person and the hub are on and k = m.
  Sufficiency: with such x the specified states have every person agreeing with the hub bit, so every severed hub-to-person link adds a positive term; and every
  non-empty set S of people-to-hub links is pivotal for the threshold (k = 1 with everyone off, k = m with everyone on), so the hub term of any cut with S non-empty is positive.
  Every cut has Eh or S non-empty, so both sides of every cut are positive.
  Necessity (argued, to be tested): if some person disagrees with the majority bit of x, the cut that severs only that person's hub link has a negative cause side; if x is uniform
  but not tight, some non-empty S is not pivotal, the cut that severs only S has hub term exactly 0, so the walk stops.
Late stops (position > 8; empirical, fitted on `early_stop_rule.laws` output over m = 2..5 and five noise settings before any PyPhi run of this study): they occur only when
  x0 = 1 and (people on = 1 with k = 2, or people on = k = m - 1), apart from the never-stop cells. Which of those cells stop late depends on WHICH people are on, not only on how many,
  because the cuts are listed in a fixed order of person numbers.
The exact stop position comes from `early_stop_rule.laws.cell_rule`.
"""
from itertools import product

from org_frontier.studies.early_stop_rule.laws import cell_rule  # noqa: F401
from org_frontier.studies.system_phi_any_state.laws import pyphi_order  # noqa: F401


def tight_uniform(m, k, x):
    ppl = x[1:]
    return (x[0] == 0 and sum(ppl) == 0 and k == 1) or (x[0] == 1 and sum(ppl) == m and k == m)


def in_late_class(m, k, x):
    a1 = sum(x[1:])
    return x[0] == 1 and ((k == 2 and a1 == 1) or (k == m - 1 and a1 == m - 1))


HOLD_OUT = [(2, (1, 2), ((0.08, 0.12), (0.35, 0.22), (0.18, 0.40))),
            (3, (1, 2, 3), ((0.08, 0.12), (0.35, 0.22), (0.18, 0.40))),
            (4, (1, 2, 3, 4), ((0.08, 0.12), (0.35, 0.22))),
            (5, (1, 2, 3, 4, 5), ((0.18, 0.40),))]
# Control: p = 1/2 removes the hub's dependence on its people (the derivation's hub term is then 0), so the tight-uniform cells must stop at position 0 or 1
CONTROL = [(2, (1, 2), ((0.5, 0.12),)), (3, (1, 3), ((0.5, 0.12),)), (4, (1, 4), ((0.5, 0.12),))]


def _cells(spec, only_tight=False):
    out = []
    for m, ks, pqs in spec:
        for k in ks:
            for p, q in pqs:
                for x in product((0, 1), repeat=m + 1):
                    if not only_tight or tight_uniform(m, k, x):
                        out.append((m, k, p, q, x))
    return out


def cells():
    return _cells(HOLD_OUT)


def control_cells():
    return _cells(CONTROL, only_tight=True)


def cell_key(m, k, p, q, x):
    return f"{m},{k},{p},{q},{''.join(map(str, x))}"
