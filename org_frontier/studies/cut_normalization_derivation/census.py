"""Shared near-tie census for weighted threshold hubs (copied unchanged from #1422/#1423; census_at added below).

Plain-Python rule helpers (no PyPhi) plus `census(w, q, eta)`, which finds the max-phi_s reachable
state, scores every system partition with `evaluate_partition`, and reports the near-tie set.
"""

import os
import re
from itertools import permutations, product

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402
from pyphi.conf import config  # noqa: E402
from pyphi.partition import system_partitions  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NEAR = 1e-12


def truth(w, q):
    return tuple(int(sum(a * b for a, b in zip(w, x)) >= q) for x in product((0, 1), repeat=len(w)))


def canon(w, q):
    n = len(w)
    xs = list(product((0, 1), repeat=n))
    t = dict(zip(xs, truth(w, q)))
    return min(tuple(t[tuple(x[p[j]] for j in range(n))] for x in xs) for p in permutations(range(n)))


def swings(w, q):
    n = len(w)
    out = [0] * n
    for x in product((0, 1), repeat=n):
        for i in range(n):
            if x[i] == 0:
                y = list(x)
                y[i] = 1
                v0 = sum(a * b for a, b in zip(w, x)) >= q
                v1 = sum(a * b for a, b in zip(w, y)) >= q
                out[i] += v0 != v1
    return out


def form(p):
    return " / ".join(line.strip() for line in str(p).splitlines())


def single_party(cut):
    """Party index (1-based) if the cut is a 2-part cut with one part a lone party, else None."""
    m = re.match(r"2 parts: \{([^}]*)\}", cut)
    if not m:
        return None
    lone = [x for x in m.group(1).split(",") if re.fullmatch(r"P\d+", x)]
    return int(lone[0][1:]) if len(lone) == 1 else None


def network(w, q, eta):
    n = len(w)
    tpm = input_tpm(table_of(w, q), n, eta)
    return tpm, pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))


def all_off_phi(w, q, eta):
    _, net = network(w, q, eta)
    return float(new_big_phi.sia(pyphi.Subsystem(net, (0,) * (len(w) + 1))).phi)


def census(w, q, eta):
    n = len(w)
    tpm, net = network(w, q, eta)
    best = None
    for idx in reachable_states(tpm, n + 1):
        st = tuple((idx >> i) & 1 for i in range(n + 1))
        sub = pyphi.Subsystem(net, st)
        s = new_big_phi.sia(sub)
        if best is None or float(s.phi) > float(best[1].phi):
            best = (st, s, sub)
    st, s, sub = best
    ss = new_big_phi.system_intrinsic_information(sub)
    sc = []
    for part in system_partitions(sub.node_indices, node_labels=sub.node_labels,
                                  partition_scheme=config.SYSTEM_PARTITION_TYPE):
        e = new_big_phi.evaluate_partition(part, sub, ss)
        sc.append((float(e.normalized_phi), float(e.phi), form(part)))
    mn = min(x[0] for x in sc)
    near = sorted(x for x in sc if x[0] - mn <= NEAR)
    raws = [x[1] for x in near]
    ratio = max(raws) / min(raws) if min(raws) > 0 else float("nan")
    rep = form(s.partition)
    own = [x[1] for x in sc if x[2] == rep]
    c1 = len(own) == 1 and abs(own[0] - float(s.phi)) <= 1e-9
    if rep == "None":
        # PyPhi returns a null partition when it finds the system reducible without scoring cuts
        # (fix after the first attempt, see FINDINGS): then Phi must be 0 and some cut must cost 0.
        c1 = abs(float(s.phi)) <= 1e-12 and abs(min(x[1] for x in sc)) <= 1e-12
    singles = [single_party(x[2]) for x in near]
    return dict(w=list(w), q=q, eta=eta, state="".join(map(str, st)), phi_s=float(s.phi),
                n_partitions=len(sc), near_size=len(near), ratio=ratio, raw_min=min(raws),
                reported=rep, c1=c1, near_single_parties=singles,
                near=[dict(norm=x[0], raw=x[1], cut=x[2]) for x in near])


def line(r):
    return (f"w=({','.join(map(str, r['w']))}) q{r['q']} eta={r['eta']:.2f} state={r['state']} "
            f"phi_s={r['phi_s']:.9f} near_ties={r['near_size']} ratio={r['ratio']:.6f} "
            f"raw_min={r['raw_min']:.9f} singles={r['near_single_parties'] if r['near_size'] <= 8 else '...'}")


# --- added for five_party_weight_tie (after hypotheses commit 5189d382) ---


def cut_type(r):
    """'single' if every near-tie is a one-party 2-part cut, else 'joint'."""
    return "single" if None not in r["near_single_parties"] else "joint"


def light_orbit_reps(w, idxs):
    """One state per class of states equal up to relabelling the parties that share P_last's weight
    (smallest index kept; idxs are in index order so the first-found tie rule is unchanged)."""
    n = len(w)
    light = [i + 1 for i in range(n) if w[i] == w[-1]]
    seen, out = set(), []
    for idx in idxs:
        st = [(idx >> i) & 1 for i in range(n + 1)]
        key = tuple(st[j] for j in range(n + 1) if j not in light) + (sum(st[j] for j in light),)
        if key not in seen:
            seen.add(key)
            out.append(idx)
    return out


def score_state(net, st):
    sub = pyphi.Subsystem(net, st)
    s = new_big_phi.sia(sub)
    return s, sub


def census_at(w, q, eta, fixed_state=None, symmetric=False):
    """census() with either a fixed state (string, S first) or a symmetry-reduced max-phi search."""
    n = len(w)
    tpm, net = network(w, q, eta)
    if fixed_state is not None:
        st = tuple(int(c) for c in fixed_state)
        s, sub = score_state(net, st)
        best = (st, s, sub)
    else:
        idxs = reachable_states(tpm, n + 1)
        if symmetric:
            idxs = light_orbit_reps(w, idxs)
        best = None
        for idx in idxs:
            st = tuple((idx >> i) & 1 for i in range(n + 1))
            s, sub = score_state(net, st)
            if best is None or float(s.phi) > float(best[1].phi):
                best = (st, s, sub)
    st, s, sub = best
    ss = new_big_phi.system_intrinsic_information(sub)
    sc = []
    for part in system_partitions(sub.node_indices, node_labels=sub.node_labels,
                                  partition_scheme=config.SYSTEM_PARTITION_TYPE):
        e = new_big_phi.evaluate_partition(part, sub, ss)
        sc.append((float(e.normalized_phi), float(e.phi), form(part)))
    mn = min(x[0] for x in sc)
    near = sorted(x for x in sc if x[0] - mn <= NEAR)
    raws = [x[1] for x in near]
    ratio = max(raws) / min(raws) if min(raws) > 0 else float("nan")
    rep = form(s.partition)
    own = [x[1] for x in sc if x[2] == rep]
    c1 = len(own) == 1 and abs(own[0] - float(s.phi)) <= 1e-9
    if rep == "None":
        c1 = abs(float(s.phi)) <= 1e-12 and abs(min(x[1] for x in sc)) <= 1e-12
    singles = [single_party(x[2]) for x in near]
    r = dict(w=list(w), q=q, eta=eta, state="".join(map(str, st)), phi_s=float(s.phi),
             n_partitions=len(sc), near_size=len(near), ratio=ratio, raw_min=min(raws),
             reported=rep, c1=c1, near_single_parties=singles,
             near=[dict(norm=x[0], raw=x[1], cut=x[2]) for x in near])
    r["cut_type"] = cut_type(r)
    return r

