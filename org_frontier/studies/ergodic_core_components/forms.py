"""Form families and per-form measurements for ergodic_core_components (B4)."""

from __future__ import annotations

import math
import os
import random
import sys

_REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO not in sys.path:
    sys.path.insert(0, _REPO)
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

from org_frontier.classifier.classifier import cm_from_rules  # noqa: E402
from org_frontier.ergodicity._boolean_ergo import find_attractors, next_map  # noqa: E402
from org_frontier.probes.lib import major_complex  # noqa: E402

LABELS = {3: ("W", "S", "C"), 4: ("W", "S", "C", "D")}
MED = 1
N4_FORMS = 400
N4_SEED = 11


def _rule(n, j, table):
    """Node j reads the other n-1 nodes in index order; table indexed by their bits."""
    others = [i for i in range(n) if i != j]

    def f(x, others=others, table=table):
        idx = 0
        for b, i in enumerate(others):
            idx |= (x[i] & 1) << b
        return table[idx]

    return f


def n3_specs():
    """All 4,096 three-node forms: each node a 2-input table (0..15) over the other two."""
    for a in range(16):
        for b in range(16):
            for c in range(16):
                yield (a, b, c)


def n4_specs():
    """400 four-node forms: each node a 3-input table (0..255), drawn from Random(11)."""
    rng = random.Random(N4_SEED)
    out = []
    for _ in range(N4_FORMS):
        out.append(tuple(rng.randrange(256) for _ in range(4)))
    return out


def rules_of(n, spec):
    k = n - 1
    return [_rule(n, j, tuple((spec[j] >> t) & 1 for t in range(2 ** k))) for j in range(n)]


def measure(n, spec):
    rules = rules_of(n, spec)
    labels = LABELS[n]
    cm = cm_from_rules(rules)
    indeg = int(sum(int(cm[i][MED]) for i in range(n) if i != MED))
    atts = find_attractors(next_map(rules, n))
    sizes = [len(b) for _, b in atts]
    tot = 2 ** n
    ent = -sum((s / tot) * math.log2(s / tot) for s in sizes if s)
    core, phi = major_complex(rules, labels)
    has = core is not None
    s_in = has and labels[MED] in core
    return {
        "n": n,
        "spec": "-".join(str(t) for t in spec),
        "med_indegree": indeg,
        "n_attractors": len(atts),
        "basin_entropy": f"{ent:.6f}",
        "has_complex": int(has),
        "core": "".join(core) if has else "",
        "core_phi": f"{phi:.6f}" if has else "",
        "s_in_core": int(s_in),
    }
