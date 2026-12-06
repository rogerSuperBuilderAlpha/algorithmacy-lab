"""Why some whole-group scores are negative when the learner is on.

Run from the repo root: python org_frontier/studies/learner_on_negative_phi/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Each case is saved to /workspace/partials (or $PARTIALS) and reused on a rerun.
"""
import argparse
import json
import os
import sys
from importlib.metadata import version
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import config, new_big_phi  # noqa: E402
from pyphi.new_big_phi import evaluate_partition, system_partitions  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import gate_c1  # noqa: E402
from org_frontier.studies.noisy_readers.run import NN  # noqa: E402
from org_frontier.studies.quota_equality_cause.run import LS, sub_for  # noqa: E402

pyphi.config.PROGRESS_BARS = False

STORED = {
    ("and", 0.0): {
        (2, 1): -0.16212407515427057,
        (3, 1): -0.17868701092283154,
        (3, 2): -0.01934236982944921,
        (2, 3): 0.0,
        (1, 2): 0.0,
        (2, 2): 0.0,
    },
    ("or", 0.5): {
        (2, 1): -0.16212407515427074,
        (3, 1): -0.1786870109228317,
        (3, 2): -0.004835592457362302,
        (2, 3): 0.0,
        (1, 2): 0.0,
        (2, 2): 0.0,
    },
}
CELLS = [("and", 0.0, (0, 0, 0, 0, 1)), ("or", 0.5, (0, 0, 0, 0, 1))]
NEG = ((2, 1), (3, 1), (3, 2))
ZERO = ((2, 3), (1, 2), (2, 2))
PAIRS = NEG + ZERO
CONTROL = (("and", 0.0, (0, 0, 0, 0, 1), (2, 1)), -0.16212407515427057)
REL_GID = 1e-10


def _as_vector(x):
    if x is None:
        return None
    return np.asarray(x, dtype=float).reshape(-1)


def _state_tuple(value):
    if value is None:
        return None
    if hasattr(value, "state"):
        value = value.state
    if isinstance(value, (int, np.integer)):
        return (int(value),)
    return tuple(int(v) for v in np.asarray(value).reshape(-1))


def _state_index(state, n_entries):
    bits = _state_tuple(state)
    if bits is None:
        return None
    n_bits = int(np.log2(n_entries)) if n_entries > 1 else 1
    if len(bits) == 1 and n_entries == 1:
        return 0
    if 2 ** len(bits) == n_entries:
        return sum(b << i for i, b in enumerate(bits))
    if len(bits) == 1 and 0 <= bits[0] < n_entries:
        return bits[0]
    return None


def gid_product(ria):
    """Recompute selectivity × log2(forward / partitioned) at the specified state.

    Same method as org_frontier/studies/negative_phi_source/run.py.
    """
    if ria is None:
        return None
    forward = _as_vector(ria.repertoire)
    partitioned = _as_vector(ria.partitioned_repertoire)
    sel = None if ria.selectivity is None else float(ria.selectivity)
    specified = _state_tuple(getattr(ria, "specified_state", None)) or _state_tuple(
        getattr(ria, "purview_state", None)
    )
    empty = dict(
        selectivity=sel, informativeness=None, product=None, specified_state=specified,
        forward_at_state=None, partitioned_at_state=None,
        forward=None if forward is None else forward.tolist(),
        partitioned=None if partitioned is None else partitioned.tolist(),
    )
    if forward is None or partitioned is None or sel is None:
        return empty
    if partitioned.size == 1 and forward.size > 1:
        idx = _state_index(specified, forward.size)
        f = float(forward[idx]) if idx is not None else None
        p = float(partitioned[0])
    elif forward.size == partitioned.size:
        idx = _state_index(specified, forward.size)
        if idx is None and forward.size == 1:
            idx = 0
        f = float(forward[idx]) if idx is not None else None
        p = float(partitioned[idx]) if idx is not None else None
    else:
        f, p = None, None
    if f is None or p is None or f <= 0 or p <= 0:
        info, product = None, None
    else:
        info = float(np.log2(f / p))
        product = float(sel * info)
    empty.update(informativeness=info, product=product, forward_at_state=f, partitioned_at_state=p)
    return empty


def ria_record(ria):
    if ria is None:
        return None
    gid = gid_product(ria)
    direction = getattr(ria, "direction", None)
    return dict(
        phi=float(ria.phi),
        direction=None if direction is None else str(direction),
        purview=list(ria.purview) if ria.purview is not None else None,
        partition=str(ria.partition) if ria.partition is not None else None,
        selectivity=gid["selectivity"],
        informativeness=gid["informativeness"],
        gid_product=gid["product"],
        forward_at_state=gid.get("forward_at_state"),
        partitioned_at_state=gid.get("partitioned_at_state"),
        specified_state=list(gid["specified_state"]) if gid["specified_state"] is not None else None,
    )


def rel_ok(a, b, tol):
    if a is None or b is None:
        return False
    return abs(a - b) <= tol * max(abs(b), 1e-18)


def reachable(pair, variant, e, state):
    tpm, _ = sub_for(pair, variant, e, state)
    return sum(1 << i for i, b in enumerate(state)) in set(reachable_states(tpm, NN))


def analyse(pair, variant, e, state, want_parts=True):
    tpm, sub = sub_for(pair, variant, e, state)
    if sum(1 << i for i, b in enumerate(state)) not in set(reachable_states(tpm, NN)):
        return dict(reachable=False)
    sia = new_big_phi.sia(sub)
    if sia.partition is None:
        cut, cuts_LS = None, None
    else:
        cm = np.array(sia.partition.cut_matrix(NN)) > 0
        cut = "".join(map(str, cm.astype(int).ravel()))
        cuts_LS = bool(cm[LS])
    rec = dict(
        reachable=True,
        variant=variant,
        e=e,
        state=list(state),
        pair=list(pair),
        phi=float(sia.phi),
        mip=str(sia.partition) if sia.partition is not None else None,
        cut=cut,
        cuts_LS=cuts_LS,
        cause=ria_record(sia.cause),
        effect=ria_record(sia.effect),
    )
    if want_parts:
        sysst = new_big_phi.system_intrinsic_information(sub)
        phis = [
            float(evaluate_partition(part, sub, sysst).phi)
            for part in system_partitions(
                sub.node_indices, node_labels=sub.node_labels,
                partition_scheme=config.SYSTEM_PARTITION_TYPE,
            )
        ]
        rec["n_partitions"] = len(phis)
        rec["min_phi"] = min(phis)
        rec["max_phi"] = max(phis)
        rec["n_neg"] = sum(1 for p in phis if p < -1e-12)
        rec["n_pos"] = sum(1 for p in phis if p > 1e-12)
        rec["n_zero"] = len(phis) - rec["n_neg"] - rec["n_pos"]
    return rec


def cached(pair, variant, e, state, want_parts, pdir):
    tag = "parts" if want_parts else "sia"
    f = pdir / f"lonneg_{variant}_{e}_{''.join(map(str, state))}_{pair[0]}{pair[1]}_{tag}.json"
    if f.exists():
        return json.loads(f.read_text())
    rec = analyse(pair, variant, e, state, want_parts=want_parts)
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(rec))
    return rec


def brief(rec):
    if not rec.get("reachable"):
        return "unreachable"
    c = rec.get("cause") or {}
    e = rec.get("effect") or {}
    extra = ""
    if "min_phi" in rec:
        extra = f" min={rec['min_phi']:.6f} max={rec['max_phi']:.6f} n_neg={rec['n_neg']} n_pos={rec['n_pos']}"
    return (
        f"({rec['pair'][0]},{rec['pair'][1]}) {rec['variant']} e={rec['e']} "
        f"state={''.join(map(str, rec['state']))} full-group phi={rec['phi']:.6f} "
        f"cause={c.get('phi')} effect={e.get('phi')} cuts_LS={rec.get('cuts_LS')}{extra}"
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    (v, e, st, pair), stored = CONTROL
    ctl = analyse(pair, v, e, st, want_parts=False)
    if not ctl.get("reachable") or abs(ctl["phi"] - stored) > 1e-9:
        msg = f"CONTROL failed: (2,1) and e=0.0 state 00001 sia {ctl.get('phi')} vs stored {stored}"
        if args.write:
            Path(__file__).with_name("FAILED_CONTROL.md").write_text(msg + "\n")
        raise SystemExit(msg)
    print(
        f"(2,1) and e=0.0 state=00001 full-group phi={ctl['phi']:.6f}",
        flush=True,
    )
    if args.quick:
        return
    pdir = Path(os.environ.get("PARTIALS", "/workspace/partials"))
    cases = []
    for v, e, st in CELLS:
        for p in PAIRS:
            rec = cached(p, v, e, st, True, pdir)
            cases.append(rec)
            print(brief(rec), flush=True)
    counterparts = []
    for v, e, st in CELLS:
        st0 = (0, 0, 0, 0, 0)
        for p in NEG:
            if not reachable(p, v, e, st0):
                rec = dict(reachable=False, variant=v, e=e, state=list(st0), pair=list(p))
            else:
                rec = cached(p, v, e, st0, False, pdir)
            counterparts.append(rec)
            print("L0 " + brief(rec), flush=True)
    print("CONTROL ((2,1) and e=0.0 state 00001 reproduces stored phi -0.16212407515427057): PASS")

    def is_neg_case(rec):
        return rec.get("reachable") and tuple(rec["pair"]) in NEG and tuple(rec["state"]) == (0, 0, 0, 0, 1)

    def is_zero_case(rec):
        return rec.get("reachable") and tuple(rec["pair"]) in ZERO and tuple(rec["state"]) == (0, 0, 0, 0, 1)

    negs = [c for c in cases if is_neg_case(c)]
    zeros = [c for c in cases if is_zero_case(c)]
    l0 = [c for c in counterparts if c.get("reachable")]

    def h1_one(c):
        stored_phi = STORED[(c["variant"], c["e"])][tuple(c["pair"])]
        cause, effect = c.get("cause") or {}, c.get("effect") or {}
        if cause.get("phi") is None or effect.get("phi") is None:
            return False
        mn = min(cause["phi"], effect["phi"])
        return abs(c["phi"] - stored_phi) <= 1e-9 and abs(c["phi"] - mn) <= 1e-12 and mn < -1e-12

    def h2_one(c):
        cause, effect = c.get("cause") or {}, c.get("effect") or {}
        return (
            cause.get("phi") is not None and effect.get("phi") is not None
            and cause["phi"] < -1e-12 and effect["phi"] >= -1e-12
        )

    def h3_one(c):
        cause, effect = c.get("cause") or {}, c.get("effect") or {}
        if cause.get("phi") is None or effect.get("phi") is None:
            return False
        side = cause if cause["phi"] <= effect["phi"] else effect
        return (
            side.get("informativeness") is not None and side["informativeness"] < 0
            and side.get("selectivity") is not None and side["selectivity"] > 0
            and rel_ok(side.get("gid_product"), side["phi"], REL_GID)
            and rel_ok(side.get("gid_product"), c["phi"], REL_GID)
        )

    h1 = bool(negs) and all(h1_one(c) for c in negs)
    h2 = bool(negs) and all(h2_one(c) for c in negs)
    h3 = bool(negs) and all(h3_one(c) for c in negs)
    h4 = bool(zeros) and all(
        c.get("n_neg", 1) == 0 and abs(c["phi"]) <= 1e-12 and c.get("min_phi", -1) >= -1e-12
        for c in zeros
    )
    h5 = bool(l0) and all(c["phi"] >= -1e-12 for c in l0)
    h6 = bool(negs) and all(
        "min_phi" in c and abs(c["phi"] - c["min_phi"]) <= 1e-12 for c in negs
    )
    scores = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5, H6=h6)
    for h, s in scores.items():
        print(f"{h}: {'SUPPORTED' if s else 'REFUTED'}")
    print("negative cases:", len(negs), "zero cases:", len(zeros), "L0 analysed:", len(l0),
          "L0 skipped:", sum(1 for c in counterparts if not c.get("reachable")))
    if args.write:
        o = Path(__file__).with_name("results")
        o.mkdir(exist_ok=True)
        (o / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"),
            hypotheses={h: "SUPPORTED" if s else "REFUTED" for h, s in scores.items()},
            cases=cases,
            counterparts=counterparts,
        ), indent=1) + "\n")


if __name__ == "__main__":
    main()
