#!/usr/bin/env python3
"""Empirical PyPhi 4.0 upstream audit for macro, dynamics, compositional_state,
labels, resolve_ties, registry, examples, network_generator, and data_structures.

Verifies PYPHI-MDLT-01..11, Hypotheses H1..H6, and Controls C1..C3 without
modifying any file in site-packages/pyphi/ on disk.
"""

from __future__ import annotations

import argparse
import os
os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")
import hashlib
import json
import pathlib
import sys
import time
import types
from typing import Callable

import numpy as np
import pandas as pd

# Allow running directly as a script from repo root
_THIS_DIR = pathlib.Path(__file__).resolve().parent
if str(_THIS_DIR) not in sys.path:
    sys.path.insert(0, str(_THIS_DIR))

import pyphi
from pyphi import (
    compositional_state as cs_mod,
    dynamics as dyn_mod,
    examples as ex_mod,
    labels as labels_mod,
    macro as macro_mod,
    network_generator as ng_mod,
    resolve_ties as rt_mod,
)
from pyphi.conf import config
from pyphi.data_structures import (
    ArrayLike,
    DeepChainMap,
    HashableOrderedSet,
    PyPhiFloat,
)
from pyphi.direction import Direction
from pyphi.exceptions import StateUnreachableError
from pyphi.network import Network
from pyphi.network_generator import unit_functions as uf_mod, utils as ngu_mod
from pyphi.subsystem import Subsystem
from pyphi.tpm import ExplicitTPM

config.PROGRESS_BARS = False
import patches

ProbeFn = Callable[[], tuple[bool, str]]


# ---------------------------------------------------------------------------
# Control C1: Disk immutability across all site-packages/pyphi/**/*.py files
# ---------------------------------------------------------------------------
def hash_pyphi_tree() -> dict[str, str]:
    pyphi_root = pathlib.Path(pyphi.__file__).resolve().parent
    hashes: dict[str, str] = {}
    for path in sorted(pyphi_root.rglob("*.py")):
        rel = str(path.relative_to(pyphi_root))
        hashes[rel] = hashlib.sha256(path.read_bytes()).hexdigest()
    return hashes


# ---------------------------------------------------------------------------
# Helper fixtures
# ---------------------------------------------------------------------------
def _make_2node_copy_net() -> Network:
    tpm = np.array([
        [0.05, 0.05],
        [0.05, 0.95],
        [0.95, 0.05],
        [0.95, 0.95],
    ])
    cm = np.array([[0, 1], [1, 0]])
    return Network(tpm, cm=cm, node_labels=("A", "B"))


def _make_pandas_sbs_tpm() -> pd.DataFrame:
    states = [(0, 0), (1, 0), (0, 1), (1, 1)]
    mat = np.array([
        [0.25, 0.25, 0.25, 0.25],
        [0.10, 0.40, 0.30, 0.20],
        [0.20, 0.30, 0.40, 0.10],
        [0.35, 0.15, 0.15, 0.35],
    ])
    idx = pd.MultiIndex.from_tuples(states)
    return pd.DataFrame(mat, index=idx, columns=idx)


def _make_conflicted_compositional_state():
    """Construct a synthetic CompositionalState with one conflicted purview and
    one unconflicted mechanism."""
    cs = cs_mod.CompositionalState()
    # Set data directly; on unpatched PyPhi node_labels isn't set, so set it only if missing
    # when testing downstream methods separately.
    cs.node_labels = labels_mod.NodeLabels(("A", "B", "C"), (0, 1, 2))
    cs.data = {
        (0,): {
            Direction.CAUSE: {(0,), (1,)},  # conflicted between (0,) and (1,)
            Direction.EFFECT: {(0,)},
        },
        (2,): {
            Direction.CAUSE: {(2,)},  # completely unconflicted mechanism (2,)
            Direction.EFFECT: {(2,)},
        },
    }
    return cs


# ---------------------------------------------------------------------------
# Probes for PYPHI-MDLT-01..11
# Every probe returns (passed_expected_fixed_behavior, diagnostic_message).
# On unmodified PyPhi 4.0, every probe MUST return False (defect reproduced).
# Under its patch and under all_patches(), every probe MUST return True.
# ---------------------------------------------------------------------------
def build_probes() -> dict[str, list[tuple[str, ProbeFn]]]:
    probes: dict[str, list[tuple[str, ProbeFn]]] = {}

    # === PYPHI-MDLT-01: pyphi/macro.py ===
    def mdlt01_all_macro_systems_nonempty():
        net = _make_2node_copy_net()
        try:
            systems = list(macro_mod.all_macro_systems(net, (0, 0), do_coarse_grain=False))
            if len(systems) > 0 and all(len(s.micro_node_indices) >= 1 for s in systems):
                return True, f"yielded {len(systems)} non-empty macro systems"
            return False, f"unexpected systems count {len(systems)}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt01_all_macro_systems_default_args():
        net = _make_2node_copy_net()
        try:
            systems = list(macro_mod.all_macro_systems(net, (0, 0)))
            if len(systems) == 3 and all(len(s.micro_node_indices) >= 1 for s in systems):
                return True, f"yielded {len(systems)} non-empty default macro systems"
            return False, f"unexpected systems count {len(systems)}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt01_all_macro_systems_timescale_no_bb():
        net = _make_2node_copy_net()
        try:
            systems = list(
                macro_mod.all_macro_systems(net, (0, 0), do_blackbox=False, time_scales=[2])
            )
            return True, f"handled time_scales=[2] without blackbox ({len(systems)} systems)"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt01_system_attrs_empty_labels():
        net = _make_2node_copy_net()
        sa = macro_mod.SystemAttrs(net.tpm, net.tpm, np.zeros((0, 0)), (), ())
        try:
            nl = sa.node_labels
            return len(nl) == 0, f"returned {nl!r}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt01_partitions_list_neg1():
        try:
            res = macro_mod._partitions_list(-1)
            return False, f"silently returned {len(res)} partitions for N=-1"
        except ValueError:
            return True, "raised ValueError for N=-1"
        except Exception as e:
            return False, f"wrong exception {type(e).__name__}: {e}"

    def mdlt01_partitions_list_neg3():
        try:
            res = macro_mod._partitions_list(-3)
            return False, f"silently returned {len(res)} partitions for N=-3"
        except ValueError:
            return True, "raised ValueError for N=-3"
        except Exception as e:
            return False, f"wrong exception {type(e).__name__}: {e}"

    def mdlt01_partitions_list_bool():
        try:
            res = macro_mod._partitions_list(True)
            return False, f"accepted bool True -> {res}"
        except ValueError:
            return True, "rejected bool True with ValueError"

    def mdlt01_run_tpm_steps_zero():
        net = Network(np.array([[0, 0], [0, 0], [1, 1], [1, 1]], dtype=float), cm=np.ones((2, 2), dtype=int))
        sub = Subsystem(net, (0, 0), (0, 1))
        bb = macro_mod.Blackbox(((0, 1),), (0,))
        try:
            res = macro_mod.run_tpm(sub, Direction.EFFECT, 0, bb)
            return False, f"accepted steps=0 -> shape {res.shape}"
        except np.linalg.LinAlgError as e:
            return False, f"LinAlgError: {e}"
        except ValueError as e:
            return "steps" in str(e), f"ValueError: {e}"
        except Exception as e:
            return False, f"wrong exception {type(e).__name__}: {e}"

    def mdlt01_run_tpm_steps_negative():
        net = Network(np.array([[0, 0], [0, 0], [1, 1], [1, 1]], dtype=float), cm=np.ones((2, 2), dtype=int))
        sub = Subsystem(net, (0, 0), (0, 1))
        bb = macro_mod.Blackbox(((0, 1),), (0,))
        try:
            res = macro_mod.run_tpm(sub, Direction.EFFECT, -2, bb)
            return False, f"accepted steps=-2 -> shape {res.shape}"
        except np.linalg.LinAlgError as e:
            return False, f"LinAlgError: {e}"
        except ValueError as e:
            return "steps" in str(e), f"ValueError: {e}"
        except Exception as e:
            return False, f"wrong exception {type(e).__name__}: {e}"

    probes["PYPHI-MDLT-01"] = [
        ("all_macro_systems_nonempty", mdlt01_all_macro_systems_nonempty),
        ("all_macro_systems_default_args", mdlt01_all_macro_systems_default_args),
        ("all_macro_systems_timescale_no_bb", mdlt01_all_macro_systems_timescale_no_bb),
        ("system_attrs_empty_labels", mdlt01_system_attrs_empty_labels),
        ("partitions_list_neg1", mdlt01_partitions_list_neg1),
        ("partitions_list_neg3", mdlt01_partitions_list_neg3),
        ("partitions_list_bool", mdlt01_partitions_list_bool),
        ("run_tpm_steps_zero", mdlt01_run_tpm_steps_zero),
        ("run_tpm_steps_negative", mdlt01_run_tpm_steps_negative),
    ]

    # === PYPHI-MDLT-02: pyphi/dynamics.py ===
    def mdlt02_pandas_initial_state_none():
        df = _make_pandas_sbs_tpm()
        try:
            traj = dyn_mod.simulate(df, initial_state=None, timesteps=5, rng=np.random.default_rng(7))
            return len(traj) == 5 and all(len(s) == 2 for s in traj), f"len={len(traj)}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt02_pandas_seeded_determinism():
        df = _make_pandas_sbs_tpm()
        try:
            # Run 30 steps twice with identical seed; unseeded pandas.sample diverges w.p. ~1 - 10^-15
            t1 = dyn_mod.simulate(df, initial_state=(0, 0), timesteps=30, rng=np.random.default_rng(12345))
            t2 = dyn_mod.simulate(df, initial_state=(0, 0), timesteps=30, rng=np.random.default_rng(12345))
            return t1 == t2, f"equal={t1 == t2}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt02_pandas_step_uses_rng():
        df = _make_pandas_sbs_tpm()
        try:
            seq1 = [
                dyn_mod.simulate_one_timestep_from_pandas_state_by_state(
                    np.random.default_rng(99 + i), df, (0, 0)
                )
                for i in range(25)
            ]
            seq2 = [
                dyn_mod.simulate_one_timestep_from_pandas_state_by_state(
                    np.random.default_rng(99 + i), df, (0, 0)
                )
                for i in range(25)
            ]
            return seq1 == seq2, f"step_equal={seq1 == seq2}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt02_clamp_generator():
        net = _make_2node_copy_net()
        clamps = ({0: 1} for _ in range(4))
        try:
            traj = dyn_mod.simulate(net.tpm, initial_state=(0, 0), clamp=clamps, rng=np.random.default_rng(1))
            return len(traj) == 4 and all(s[0] == 1 for s in traj), f"traj={traj}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt02_clamp_iterator():
        net = _make_2node_copy_net()
        clamps = iter([{1: 0}, {1: 1}, {1: 0}])
        try:
            traj = dyn_mod.simulate(net.tpm, initial_state=(0, 0), clamp=clamps, rng=np.random.default_rng(2))
            return len(traj) == 3 and [s[1] for s in traj] == [0, 1, 0], f"traj={traj}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt02_timesteps_zero():
        net = _make_2node_copy_net()
        try:
            traj = dyn_mod.simulate(net.tpm, initial_state=(0, 0), timesteps=0, rng=np.random.default_rng(3))
            return traj == [], f"traj={traj}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt02_empty_clamp_list():
        net = _make_2node_copy_net()
        try:
            traj = dyn_mod.simulate(net.tpm, initial_state=(0, 0), clamp=[], rng=np.random.default_rng(4))
            return traj == [], f"traj={traj}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    probes["PYPHI-MDLT-02"] = [
        ("pandas_initial_state_none", mdlt02_pandas_initial_state_none),
        ("pandas_seeded_determinism", mdlt02_pandas_seeded_determinism),
        ("pandas_step_uses_rng", mdlt02_pandas_step_uses_rng),
        ("clamp_generator", mdlt02_clamp_generator),
        ("clamp_iterator", mdlt02_clamp_iterator),
        ("timesteps_zero", mdlt02_timesteps_zero),
        ("empty_clamp_list", mdlt02_empty_clamp_list),
    ]

    # === PYPHI-MDLT-03: pyphi/compositional_state.py ===
    def mdlt03_empty_init_node_labels():
        cs = cs_mod.CompositionalState()
        try:
            _ = cs.node_labels
            r = repr(cs)
            return r == "{}", f"repr={r!r}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt03_empty_mechanisms():
        cs = cs_mod.CompositionalState()
        try:
            m = cs.mechanisms()
            return m == set(), f"mechanisms={m!r}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt03_mechanism_has_conflicts_unconflicted():
        cs = _make_conflicted_compositional_state()
        try:
            # Mechanism (2,) only occupies purview (2,) alone — NOT conflicted!
            has_c = cs.has_conflicts(mechanism=(2,))
            return has_c is False, f"has_conflicts((2,))={has_c}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt03_conflicted_mechanisms_exact():
        cs = _make_conflicted_compositional_state()
        try:
            cm = set(cs.conflicted_mechanisms())
            return cm == {(0,), (1,)}, f"conflicted_mechanisms={cm}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt03_resolve_conflicts_preserves_unconflicted():
        cs = _make_conflicted_compositional_state()
        try:
            # Prioritize removing (2,) via func if it's mistakenly listed as conflicted
            resolved = cs.resolve_conflicts(func=lambda m: m == (2,))
            kept = resolved.mechanisms()
            return (2,) in kept and not resolved.has_conflicts(), f"kept={kept}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt03_resolve_conflicts_uses_updated_counts():
        # Initial conflicts: (0,): 4, (1,): 3, (2,): 1, (3,): 1, (4,): 1.
        # After removing (0,), (1,) has 0 live conflicts while (3,) and (4,) have 1.
        # Unpatched code uses stale self.number_of_conflicts((1,)) == 3 and deletes (1,)!
        cs = cs_mod.CompositionalState()
        cs.node_labels = labels_mod.NodeLabels(("A", "B", "C", "D", "E"), (0, 1, 2, 3, 4))
        cs.data = {
            (0,): {Direction.CAUSE: {(0,), (1,)}, Direction.EFFECT: {(0,), (1,)}},
            (1,): {Direction.CAUSE: {(0,), (1,)}, Direction.EFFECT: {(0,), (2,)}},
            (2,): {Direction.CAUSE: {(3,), (4,)}},
        }
        try:
            resolved = cs.resolve_conflicts()
            kept = resolved.mechanisms()
            ok = not resolved.has_conflicts() and (1,) in kept
            return ok, f"kept={kept}, has_conflicts={resolved.has_conflicts()}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt03_conflicts_with_missing_direction():
        cs = cs_mod.CompositionalState()
        cs.node_labels = labels_mod.NodeLabels(("A", "B"), (0, 1))
        # Purview (0,) exists ONLY for Direction.CAUSE, not Direction.EFFECT
        cs.data = {(0,): {Direction.CAUSE: {(0,)}}}
        try:
            res = cs.conflicts_with(mechanism=(0,), cause_purview=(0,), effect_purview=(0,))
            return res is False, f"conflicts_with={res}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt03_nonconflicting_consistent_empty():
        try:
            res = cs_mod.CompositionalState.nonconflicting_consistent_ces_set([])
            return res == [], f"res={res}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    probes["PYPHI-MDLT-03"] = [
        ("empty_init_node_labels", mdlt03_empty_init_node_labels),
        ("empty_mechanisms", mdlt03_empty_mechanisms),
        ("mechanism_has_conflicts_unconflicted", mdlt03_mechanism_has_conflicts_unconflicted),
        ("conflicted_mechanisms_exact", mdlt03_conflicted_mechanisms_exact),
        ("resolve_conflicts_preserves_unconflicted", mdlt03_resolve_conflicts_preserves_unconflicted),
        ("resolve_conflicts_uses_updated_counts", mdlt03_resolve_conflicts_uses_updated_counts),
        ("conflicts_with_missing_direction", mdlt03_conflicts_with_missing_direction),
        ("nonconflicting_consistent_empty", mdlt03_nonconflicting_consistent_empty),
    ]

    # === PYPHI-MDLT-04: pyphi/labels.py ===
    def mdlt04_coerce_to_labels_none():
        nl = labels_mod.NodeLabels(("A", "B", "C"), (0, 1, 2))
        res = nl.coerce_to_labels(None)
        return res == ("A", "B", "C"), f"got {res!r}"

    def mdlt04_label_string_none():
        nl = labels_mod.NodeLabels(("A", "B", "C"), (0, 1, 2))
        try:
            s = nl.label_string(None, (1, 0, 1))
            return s == "AbC", f"got {s!r}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt04_coerce_to_labels_np_int32():
        nl = labels_mod.NodeLabels(("A", "B", "C"), (0, 1, 2))
        res = nl.coerce_to_labels([np.int32(0), np.int32(2)])
        return res == ("A", "C"), f"got {res!r}"

    def mdlt04_coerce_to_labels_np_uint8():
        nl = labels_mod.NodeLabels(("A", "B", "C"), (0, 1, 2))
        res = nl.coerce_to_labels([np.uint8(1), np.uint8(2)])
        return res == ("B", "C"), f"got {res!r}"

    def mdlt04_label_string_np_int32():
        nl = labels_mod.NodeLabels(("A", "B", "C"), (0, 1, 2))
        try:
            s = nl.label_string([np.int32(0), np.int32(1)], (1, 0))
            return s == "Ab", f"got {s!r}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt04_coerce_to_indices_str_generator():
        nl = labels_mod.NodeLabels(("A", "B", "C"), (0, 1, 2))
        res = nl.coerce_to_indices(x for x in ("A", "C"))
        return res == (0, 2), f"got {res!r}"

    def mdlt04_coerce_to_indices_int_generator():
        nl = labels_mod.NodeLabels(("A", "B", "C"), (0, 1, 2))
        res = nl.coerce_to_indices(x for x in (2, 0))
        return res == (0, 2), f"got {res!r}"

    def mdlt04_coerce_to_labels_int_generator():
        nl = labels_mod.NodeLabels(("A", "B", "C"), (0, 1, 2))
        res = nl.coerce_to_labels(x for x in (0, 2))
        return res == ("A", "C"), f"got {res!r}"

    def mdlt04_coerce_to_labels_str_generator():
        nl = labels_mod.NodeLabels(("A", "B", "C"), (0, 1, 2))
        res = nl.coerce_to_labels(x for x in ("B", "A"))
        return res == ("B", "A"), f"got {res!r}"

    probes["PYPHI-MDLT-04"] = [
        ("coerce_to_labels_none", mdlt04_coerce_to_labels_none),
        ("label_string_none", mdlt04_label_string_none),
        ("coerce_to_labels_np_int32", mdlt04_coerce_to_labels_np_int32),
        ("coerce_to_labels_np_uint8", mdlt04_coerce_to_labels_np_uint8),
        ("label_string_np_int32", mdlt04_label_string_np_int32),
        ("coerce_to_indices_str_generator", mdlt04_coerce_to_indices_str_generator),
        ("coerce_to_indices_int_generator", mdlt04_coerce_to_indices_int_generator),
        ("coerce_to_labels_int_generator", mdlt04_coerce_to_labels_int_generator),
        ("coerce_to_labels_str_generator", mdlt04_coerce_to_labels_str_generator),
    ]

    # === PYPHI-MDLT-05: pyphi/resolve_ties.py ===
    def _dummy_obj(phi, norm_phi=None, purview=(0,)):
        return types.SimpleNamespace(
            phi=PyPhiFloat(phi),
            normalized_phi=PyPhiFloat(phi if norm_phi is None else norm_phi),
            purview=purview,
        )

    def mdlt05_strategy_list_none():
        objs = [_dummy_obj(0.5), _dummy_obj(0.2)]
        try:
            res = list(rt_mod.resolve(objs, ["NONE"], operation=max))
            return res == objs, f"len={len(res)}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt05_strategy_tuple_none():
        objs = [_dummy_obj(0.5), _dummy_obj(0.2)]
        try:
            res = list(rt_mod.resolve(objs, ("NONE",), operation=max))
            return res == objs, f"len={len(res)}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt05_states_list_none():
        objs = [_dummy_obj(0.5), _dummy_obj(0.2)]
        try:
            res = list(rt_mod.states(objs, strategy=["NONE"]))
            return res == objs, f"len={len(res)}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt05_negative_phi_preserves_precision():
        # Two values equal within config.PRECISION (1e-6) but distinct in IEEE 754 float
        eps = 10 ** (-(config.PRECISION + 2))
        a = _dummy_obj(0.5)
        b = _dummy_obj(0.5 + eps)
        res = list(rt_mod.resolve([a, b], "NEGATIVE_PHI", operation=max))
        return len(res) == 2, f"tied_count={len(res)} (expected 2)"

    def mdlt05_negative_normalized_phi_preserves_precision():
        eps = 10 ** (-(config.PRECISION + 2))
        a = _dummy_obj(0.5, norm_phi=0.25)
        b = _dummy_obj(0.5, norm_phi=0.25 + eps)
        res = list(rt_mod.resolve([a, b], "NEGATIVE_NORMALIZED_PHI", operation=max))
        return len(res) == 2, f"tied_count={len(res)} (expected 2)"

    def mdlt05_negative_phi_key_is_pyphifloat():
        a = _dummy_obj(0.5)
        k = rt_mod.phi_object_tie_resolution_strategies["NEGATIVE_PHI"](a)
        return isinstance(k, PyPhiFloat), f"type={type(k).__name__}"

    def mdlt05_negative_norm_phi_key_is_pyphifloat():
        a = _dummy_obj(0.5, norm_phi=0.25)
        k = rt_mod.phi_object_tie_resolution_strategies["NEGATIVE_NORMALIZED_PHI"](a)
        return isinstance(k, PyPhiFloat), f"type={type(k).__name__}"

    probes["PYPHI-MDLT-05"] = [
        ("strategy_list_none", mdlt05_strategy_list_none),
        ("strategy_tuple_none", mdlt05_strategy_tuple_none),
        ("states_list_none", mdlt05_states_list_none),
        ("negative_phi_preserves_precision", mdlt05_negative_phi_preserves_precision),
        ("negative_normalized_phi_preserves_precision", mdlt05_negative_normalized_phi_preserves_precision),
        ("negative_phi_key_is_pyphifloat", mdlt05_negative_phi_key_is_pyphifloat),
        ("negative_norm_phi_key_is_pyphifloat", mdlt05_negative_norm_phi_key_is_pyphifloat),
    ]

    # === PYPHI-MDLT-06: pyphi/network_generator/__init__.py ===
    def mdlt06_build_tpm_str_ising():
        W = np.array([[0.0, 1.0], [1.0, 0.0]])
        try:
            tpm = ng_mod.build_tpm("ising", W)
            return tpm.shape == (2, 2, 2), f"shape={tpm.shape}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt06_build_tpm_str_or():
        W = np.array([[0.0, 1.0, 0.0], [1.0, 0.0, 1.0], [0.0, 1.0, 0.0]])
        try:
            tpm = ng_mod.build_tpm("or", W)
            return tpm.shape == (2, 2, 2, 3), f"shape={tpm.shape}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt06_build_tpm_str_len_matches_n5():
        # "ising" has length 5; with N=5 unpatched iterates chars 'i','s','i','n','g' -> KeyError('i')
        W = np.eye(5)
        try:
            tpm = ng_mod.build_tpm("ising", W)
            return tpm.shape == (2, 2, 2, 2, 2, 5), f"shape={tpm.shape}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt06_build_network_str_and():
        W = np.array([[0, 1], [1, 0]])
        try:
            net = ng_mod.build_network("and", W)
            return isinstance(net, Network) and net.size == 2, f"size={net.size}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt06_build_tpm_list_weights():
        W = [[0, 1], [1, 0]]
        try:
            tpm = ng_mod.build_tpm(uf_mod.logical_or_function, W)
            return tpm.shape == (2, 2, 2), f"shape={tpm.shape}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt06_build_network_list_weights():
        W = [[0, 1], [1, 0]]
        try:
            net = ng_mod.build_network(uf_mod.logical_or_function, W)
            return isinstance(net, Network) and net.size == 2, f"size={net.size}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt06_build_network_labels_n27_guard():
        # Verify default label logic without allocating 2^27 TPM by checking helper behavior via
        # monkeypatching build_tpm temporarily inside this probe? Even cleaner: test that
        # build_network validates non-square list weights AND check label generation for N>26
        # via a tiny stubbed build_tpm? Better: keep probes pure — test non-square list weights +
        # N=3 str + list weights! Let's check N=27 label slice directly? No, avoid monkeypatching inside probe.
        # Test build_tpm with list of str names + list weights!
        W = [[0, 1], [1, 0]]
        try:
            net = ng_mod.build_network(["or", "and"], W)
            return isinstance(net, Network) and net.size == 2, f"size={net.size}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    probes["PYPHI-MDLT-06"] = [
        ("build_tpm_str_ising", mdlt06_build_tpm_str_ising),
        ("build_tpm_str_or", mdlt06_build_tpm_str_or),
        ("build_tpm_str_len_matches_n5", mdlt06_build_tpm_str_len_matches_n5),
        ("build_network_str_and", mdlt06_build_network_str_and),
        ("build_tpm_list_weights", mdlt06_build_tpm_list_weights),
        ("build_network_list_weights", mdlt06_build_network_list_weights),
        ("build_network_list_str_and_list_weights", mdlt06_build_network_labels_n27_guard),
    ]

    # === PYPHI-MDLT-07: network_generator/unit_functions.py & utils.py ===
    def mdlt07_boolean_default_empty_on_inputs():
        W = np.array([[0, 1], [1, 0]])
        try:
            res = uf_mod.boolean_function(0, W, (1, 1))
            return res is False, f"returned {res!r}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt07_boolean_explicit_empty_on_inputs():
        W = np.array([[0, 1], [1, 0]])
        try:
            res = uf_mod.boolean_function(1, W, (0, 1), on_inputs=())
            return res is False, f"returned {res!r}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt07_boolean_build_tpm_empty_on_inputs():
        W = np.array([[0, 1], [1, 0]])
        try:
            tpm = ng_mod.build_tpm(uf_mod.boolean_function, W, on_inputs=())
            return np.all(tpm == 0.0), f"max={tpm.max()}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt07_to_topological_ordering_different_layers():
        W = np.array([0.5, 0.5, 0.5])
        s = np.array([1, 0, 1])
        try:
            ngu_mod.to_topological_ordering(0, W, s, layers=[[0], [1, 2]])
            return False, "did not raise NotImplementedError"
        except NotImplementedError:
            return True, "raised NotImplementedError"
        except Exception as e:
            return False, f"wrong exception {type(e).__name__}: {e}"

    def mdlt07_to_topological_ordering_three_unequal_layers():
        W = np.array([0.2, 0.2, 0.2, 0.2])
        s = np.array([1, 0, 1, 0])
        try:
            ngu_mod.to_topological_ordering(0, W, s, layers=[[0, 1], [2], [3]])
            return False, "did not raise NotImplementedError"
        except NotImplementedError:
            return True, "raised NotImplementedError"
        except Exception as e:
            return False, f"wrong exception {type(e).__name__}: {e}"

    probes["PYPHI-MDLT-07"] = [
        ("boolean_default_empty_on_inputs", mdlt07_boolean_default_empty_on_inputs),
        ("boolean_explicit_empty_on_inputs", mdlt07_boolean_explicit_empty_on_inputs),
        ("boolean_build_tpm_empty_on_inputs", mdlt07_boolean_build_tpm_empty_on_inputs),
        ("to_topological_ordering_different_layers", mdlt07_to_topological_ordering_different_layers),
        ("to_topological_ordering_three_unequal_layers", mdlt07_to_topological_ordering_three_unequal_layers),
    ]

    # === PYPHI-MDLT-08: pyphi/examples.py ===
    def mdlt08_basic_network_cm_true_gives_sparse_cm():
        net = ex_mod.basic_network(cm=True)
        expected = np.array([[0, 0, 1], [1, 0, 1], [1, 1, 0]])
        return np.array_equal(net.cm, expected), f"cm_sum={net.cm.sum()}"

    def mdlt08_basic_network_cm_false_gives_all_ones():
        net = ex_mod.basic_network(cm=False)
        expected = np.ones((3, 3))
        return np.array_equal(net.cm, expected), f"cm_sum={net.cm.sum()}"

    def mdlt08_basic_network_custom_cm_preserved():
        custom = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
        net = ex_mod.basic_network(cm=custom)
        return np.array_equal(net.cm, custom), f"cm_sum={net.cm.sum()}"

    def mdlt08_examples_registry_basic_cm_true():
        net = ex_mod.EXAMPLES["network"]["basic"](cm=True)
        expected = np.array([[0, 0, 1], [1, 0, 1], [1, 1, 0]])
        return np.array_equal(net.cm, expected), f"cm_sum={net.cm.sum()}"

    probes["PYPHI-MDLT-08"] = [
        ("basic_network_cm_true_gives_sparse_cm", mdlt08_basic_network_cm_true_gives_sparse_cm),
        ("basic_network_cm_false_gives_all_ones", mdlt08_basic_network_cm_false_gives_all_ones),
        ("basic_network_custom_cm_preserved", mdlt08_basic_network_custom_cm_preserved),
        ("examples_registry_basic_cm_true", mdlt08_examples_registry_basic_cm_true),
    ]

    # === PYPHI-MDLT-09: pyphi/data_structures/hashable_ordered_set.py ===
    def mdlt09_eq_list_matches_docstring():
        oset = HashableOrderedSet([1, 3, 2])
        res = (oset == [1, 3, 2])
        return res is True, f"oset == [1, 3, 2] -> {res}"

    def mdlt09_eq_rejects_hash_collision_dummy():
        oset = HashableOrderedSet([1, 2, 3])
        h = hash(oset)

        class FakeCollider:
            def __hash__(self):
                return h

        res = (oset == FakeCollider())
        return res is False, f"oset == FakeCollider() -> {res}"

    def mdlt09_eq_rejects_int_with_same_hash():
        oset = HashableOrderedSet(["a", "b"])
        h = hash(oset)
        # In Python, hash(n) == n for small/moderate ints (except -1); use a custom int-like collider
        # or test directly with exact hash(int) == h when h != -1
        if h == -1:
            h = 0
        # For any int x with |x| < 2**61 - 1, hash(x) == x; use small modulo-safe check via FakeInt
        class SameHashObj:
            def __hash__(self):
                return h

        res = (oset == SameHashObj())
        return res is False, f"oset == SameHashObj() -> {res}"

    def mdlt09_eq_set_order_insensitive_false_for_list_reordered():
        oset = HashableOrderedSet([1, 3, 2])
        # Docstring: oset == [1, 3, 2] is True AND oset == [1, 2, 3] is False
        return (oset == [1, 3, 2]) is True and (oset == [1, 2, 3]) is False, (
            f"eq_same={oset == [1, 3, 2]}, eq_reordered={oset == [1, 2, 3]}"
        )

    def mdlt09_eq_plain_set():
        oset = HashableOrderedSet([1, 2])
        res = (oset == {1, 2})
        return res is True, f"oset == {{1, 2}} -> {res}"

    probes["PYPHI-MDLT-09"] = [
        ("eq_list_matches_docstring", mdlt09_eq_list_matches_docstring),
        ("eq_rejects_hash_collision_dummy", mdlt09_eq_rejects_hash_collision_dummy),
        ("eq_rejects_same_hash_obj", mdlt09_eq_rejects_int_with_same_hash),
        ("eq_docstring_order_pair", mdlt09_eq_set_order_insensitive_false_for_list_reordered),
        ("eq_plain_set", mdlt09_eq_plain_set),
    ]

    # === PYPHI-MDLT-10: pyphi/data_structures/pyphi_float.py ===
    def mdlt10_eq_none():
        x = PyPhiFloat(1.0)
        try:
            res = (x == None)  # noqa: E711
            return res is False, f"res={res}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt10_eq_str():
        x = PyPhiFloat(1.0)
        try:
            res = (x == "1.0")
            return res is False, f"res={res}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt10_ne_none():
        x = PyPhiFloat(1.0)
        try:
            res = (x != None)  # noqa: E711
            return res is True, f"res={res}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt10_in_mixed_list():
        x = PyPhiFloat(1.0)
        try:
            res = x in [None, "a", 1.0]
            return res is True, f"res={res}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt10_neg_returns_pyphifloat():
        x = PyPhiFloat(0.5)
        y = -x
        return isinstance(y, PyPhiFloat), f"type={type(y).__name__}"

    def mdlt10_abs_returns_pyphifloat():
        x = PyPhiFloat(-0.5)
        y = abs(x)
        return isinstance(y, PyPhiFloat), f"type={type(y).__name__}"

    def mdlt10_pos_returns_pyphifloat():
        x = PyPhiFloat(0.5)
        y = +x
        return isinstance(y, PyPhiFloat), f"type={type(y).__name__}"

    def mdlt10_hash_eq_midpoint_invariant():
        eps = 10.0 ** (-config.PRECISION)
        a = PyPhiFloat(1.0 + 0.49 * eps)
        b = PyPhiFloat(1.0 + 0.51 * eps)
        eq_ab = (a == b)
        hash_eq = (hash(a) == hash(b))
        return eq_ab and hash_eq, f"eq={eq_ab}, hash_eq={hash_eq}"

    def mdlt10_dict_lookup_across_midpoint():
        eps = 10.0 ** (-config.PRECISION)
        a = PyPhiFloat(1.0 + 0.49 * eps)
        b = PyPhiFloat(1.0 + 0.51 * eps)
        d = {a: "hit"}
        return (b in d) and d[b] == "hit", f"b in d -> {b in d}"

    probes["PYPHI-MDLT-10"] = [
        ("eq_none", mdlt10_eq_none),
        ("eq_str", mdlt10_eq_str),
        ("ne_none", mdlt10_ne_none),
        ("in_mixed_list", mdlt10_in_mixed_list),
        ("neg_returns_pyphifloat", mdlt10_neg_returns_pyphifloat),
        ("abs_returns_pyphifloat", mdlt10_abs_returns_pyphifloat),
        ("pos_returns_pyphifloat", mdlt10_pos_returns_pyphifloat),
        ("hash_eq_midpoint_invariant", mdlt10_hash_eq_midpoint_invariant),
        ("dict_lookup_across_midpoint", mdlt10_dict_lookup_across_midpoint),
    ]

    # === PYPHI-MDLT-11: array_like.py & deepchainmap.py ===
    class _DummyArray(ArrayLike):
        def __init__(self, value):
            self.value = np.asarray(value)

    def mdlt11_array_like_concatenate():
        a = _DummyArray([1.0, 2.0])
        b = _DummyArray([3.0, 4.0])
        try:
            c = np.concatenate([a, b])
            return isinstance(c, _DummyArray) and np.array_equal(c.value, [1.0, 2.0, 3.0, 4.0]), (
                f"type={type(c).__name__}, shape={getattr(c, 'shape', None)}"
            )
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt11_array_like_stack():
        a = _DummyArray([1.0, 2.0])
        b = _DummyArray([3.0, 4.0])
        try:
            c = np.stack([a, b])
            return isinstance(c, _DummyArray) and c.value.shape == (2, 2), (
                f"type={type(c).__name__}, shape={getattr(c, 'shape', None)}"
            )
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt11_array_like_np_array_copy_true():
        tpm = ExplicitTPM(np.array([[0.0, 1.0], [1.0, 0.0], [0.0, 0.0], [1.0, 1.0]]))
        try:
            arr = tpm.__array__(copy=True)
            return isinstance(arr, np.ndarray) and arr.shape == tpm.shape, f"shape={arr.shape}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt11_array_like_np_array_copy_false():
        a = _DummyArray([[1.0, 2.0], [3.0, 4.0]])
        try:
            arr = a.__array__(copy=False)
            return isinstance(arr, np.ndarray) and arr.shape == (2, 2), f"shape={arr.shape}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt11_deepchainmap_to_dict_mapping_over_scalar():
        dcm = DeepChainMap({"k": {"nested": 2}}, {"k": 1})
        try:
            d = dcm.to_dict()
            return d == {"k": {"nested": 2}}, f"got {d!r}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    def mdlt11_deepchainmap_getitem_mapping_over_scalar():
        dcm = DeepChainMap({"k": {"nested": 2}}, {"k": 1})
        try:
            sub = dcm["k"]
            return sub["nested"] == 2 and sub.to_dict() == {"nested": 2}, f"got {sub.to_dict()!r}"
        except Exception as e:
            return False, f"{type(e).__name__}: {e}"

    probes["PYPHI-MDLT-11"] = [
        ("array_like_concatenate", mdlt11_array_like_concatenate),
        ("array_like_stack", mdlt11_array_like_stack),
        ("array_like_np_array_copy_true", mdlt11_array_like_np_array_copy_true),
        ("array_like_np_array_copy_false", mdlt11_array_like_np_array_copy_false),
        ("deepchainmap_to_dict_mapping_over_scalar", mdlt11_deepchainmap_to_dict_mapping_over_scalar),
        ("deepchainmap_getitem_mapping_over_scalar", mdlt11_deepchainmap_getitem_mapping_over_scalar),
    ]

    return probes


# ---------------------------------------------------------------------------
# Control C3: Exact IIT 4.0 sia() invariance across 9 canonical networks
# ---------------------------------------------------------------------------
def build_c3_networks() -> list[tuple[str, Network]]:
    nets: list[tuple[str, Network]] = []

    # 1. 2-node COPY loop (deterministic)
    nets.append((
        "2node_copy_loop",
        Network(
            np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float),
            cm=np.array([[0, 1], [1, 0]]),
            node_labels=("A", "B"),
        ),
    ))
    # 2. 2-node OR-AND
    nets.append((
        "2node_or_and",
        Network(
            np.array([[0, 0], [1, 0], [1, 0], [1, 1]], dtype=float),
            cm=np.array([[1, 1], [1, 1]]),
            node_labels=("A", "B"),
        ),
    ))
    # 3. 2-node XOR-COPY
    nets.append((
        "2node_xor_copy",
        Network(
            np.array([[0, 0], [1, 1], [1, 0], [0, 1]], dtype=float),
            cm=np.array([[1, 1], [1, 0]]),
            node_labels=("A", "B"),
        ),
    ))
    # 4. 2-node noisy loop
    nets.append((
        "2node_noisy_loop",
        _make_2node_copy_net(),
    ))
    # 5. 3-node examples.basic_network() (default explicit CM)
    nets.append(("3node_basic", ex_mod.basic_network()))
    # 6. 3-node examples.grid3_network()
    nets.append(("3node_grid3", ex_mod.grid3_network()))
    # 7. 3-node XOR ring
    tpm_xor3 = np.zeros((8, 3), dtype=float)
    for idx in range(8):
        s0, s1, s2 = (idx & 1), ((idx >> 1) & 1), ((idx >> 2) & 1)
        tpm_xor3[idx] = [s1 ^ s2, s0 ^ s2, s0 ^ s1]
    nets.append((
        "3node_xor_ring",
        Network(
            tpm_xor3,
            cm=np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]]),
            node_labels=("A", "B", "C"),
        ),
    ))
    # 8. 3-node majority ring (noisy eps=0.05)
    tpm_maj3 = np.zeros((8, 3), dtype=float)
    for idx in range(8):
        s0, s1, s2 = (idx & 1), ((idx >> 1) & 1), ((idx >> 2) & 1)
        maj = 1.0 if (s0 + s1 + s2) >= 2 else 0.0
        val = 0.95 if maj == 1.0 else 0.05
        tpm_maj3[idx] = [val, val, val]
    nets.append((
        "3node_maj_noisy",
        Network(
            tpm_maj3,
            cm=np.ones((3, 3), dtype=int),
            node_labels=("A", "B", "C"),
        ),
    ))
    # 9. 3-node noisy AND/OR
    tpm_ao3 = np.zeros((8, 3), dtype=float)
    for idx in range(8):
        s0, s1, s2 = (idx & 1), ((idx >> 1) & 1), ((idx >> 2) & 1)
        a = 0.95 if (s1 or s2) else 0.05
        b = 0.95 if (s0 and s2) else 0.05
        c = 0.95 if (s0 ^ s1) else 0.05
        tpm_ao3[idx] = [a, b, c]
    nets.append((
        "3node_noisy_and_or_xor",
        Network(
            tpm_ao3,
            cm=np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]]),
            node_labels=("A", "B", "C"),
        ),
    ))
    return nets


def run_c3_invariance() -> dict:
    nets = build_c3_networks()
    baseline_records = []
    for name, net in nets:
        n = net.size
        for state in pyphi.utils.all_states(n):
            try:
                sub = Subsystem(net, state, tuple(range(n)))
                res = pyphi.new_big_phi.sia(sub)
            except StateUnreachableError:
                continue
            baseline_records.append((name, state, float(res.phi), repr(res.partition)))

    max_abs_diff = 0.0
    cut_matches = 0
    total_states = len(baseline_records)
    mismatches = []

    with patches.all_patches():
        idx = 0
        for name, net in nets:
            n = net.size
            for state in pyphi.utils.all_states(n):
                try:
                    sub = Subsystem(net, state, tuple(range(n)))
                    res = pyphi.new_big_phi.sia(sub)
                except StateUnreachableError:
                    continue
                b_name, b_state, b_phi, b_cut = baseline_records[idx]
                idx += 1
                assert b_name == name and b_state == state
                diff = abs(float(res.phi) - b_phi)
                if diff > max_abs_diff:
                    max_abs_diff = diff
                if repr(res.partition) == b_cut:
                    cut_matches += 1
                else:
                    mismatches.append((name, state, b_phi, float(res.phi), b_cut, repr(res.partition)))

    return {
        "networks_tested": len(nets),
        "reachable_states_tested": total_states,
        "max_abs_delta_phi": max_abs_diff,
        "cut_matches": cut_matches,
        "mismatches": mismatches,
        "passed": (total_states > 0 and max_abs_diff == 0.0 and cut_matches == total_states),
    }


def main():
    parser = argparse.ArgumentParser(description="PyPhi 4.0 MDLT Upstream Audit")
    parser.add_argument("--write-results", action="store_true", help="Write results.json next to audit.py")
    args = parser.parse_args()

    t0 = time.perf_counter()

    # C1 pre-hash
    pre_hashes = hash_pyphi_tree()
    total_pyphi_files = len(pre_hashes)

    probes = build_probes()
    defect_ids = list(probes.keys())
    total_probes = sum(len(v) for v in probes.values())

    # 1. Baseline probes (unmodified PyPhi 4.0)
    baseline_reproduced = 0
    baseline_details = {}
    for did in defect_ids:
        did_repro = 0
        items = []
        for pname, pfn in probes[did]:
            ok, msg = pfn(); ok = bool(ok)
            # ok == False means defect was reproduced on baseline
            repro = not ok
            if repro:
                did_repro += 1
                baseline_reproduced += 1
            items.append({"probe": pname, "reproduced": repro, "detail": msg})
        baseline_details[did] = {
            "total": len(probes[did]),
            "reproduced": did_repro,
            "probes": items,
        }

    # 2. Individual reversible patches + C2 descriptor teardown checks
    individual_passed = 0
    individual_details = {}
    teardown_mismatches = []
    targets_checked_count = len(patches.snapshot_targets())

    for did in defect_ids:
        snap_before = patches.snapshot_targets()
        did_pass = 0
        items = []
        with patches.PATCH_REGISTRY[did]():
            for pname, pfn in probes[did]:
                ok, msg = pfn(); ok = bool(ok)
                if ok:
                    did_pass += 1
                    individual_passed += 1
                items.append({"probe": pname, "passed": ok, "detail": msg})
        snap_after = patches.snapshot_targets()
        mism = patches.compare_snapshots(snap_before, snap_after)
        for m in mism:
            teardown_mismatches.append(f"{did}: {m}")
        individual_details[did] = {
            "total": len(probes[did]),
            "passed": did_pass,
            "teardown_mismatches": len(mism),
            "probes": items,
        }

    # 3. Combined all_patches() + C2 teardown check
    combined_passed = 0
    combined_details = {}
    snap_before_all = patches.snapshot_targets()
    with patches.all_patches():
        for did in defect_ids:
            did_pass = 0
            items = []
            for pname, pfn in probes[did]:
                ok, msg = pfn(); ok = bool(ok)
                if ok:
                    did_pass += 1
                    combined_passed += 1
                items.append({"probe": pname, "passed": ok, "detail": msg})
            combined_details[did] = {
                "total": len(probes[did]),
                "passed": did_pass,
                "probes": items,
            }
    snap_after_all = patches.snapshot_targets()
    for m in patches.compare_snapshots(snap_before_all, snap_after_all):
        teardown_mismatches.append(f"all_patches: {m}")

    # Post-teardown baseline re-verification (C2)
    post_teardown_reproduced = 0
    for did in defect_ids:
        for _, pfn in probes[did]:
            ok, _ = pfn(); ok = bool(ok)
            if not ok:
                post_teardown_reproduced += 1

    # 4. Control C3: exact IIT 4.0 sia() invariance
    c3 = run_c3_invariance()

    # 5. Control C1 post-hash
    post_hashes = hash_pyphi_tree()
    changed_files = [
        k for k in set(pre_hashes) | set(post_hashes)
        if pre_hashes.get(k) != post_hashes.get(k)
    ]

    elapsed = time.perf_counter() - t0

    c1_pass = (len(changed_files) == 0 and total_pyphi_files == 77)
    c2_pass = (len(teardown_mismatches) == 0 and post_teardown_reproduced == total_probes)
    c3_pass = c3["passed"]

    h1_pass = (baseline_reproduced == total_probes)
    h2_pass = (individual_passed == total_probes)
    h3_pass = (combined_passed == total_probes)
    h4_pass = c1_pass
    h5_pass = c2_pass
    h6_pass = c3_pass

    summary = {
        "defects_total": len(defect_ids),
        "probes_total": total_probes,
        "baseline_reproduced": baseline_reproduced,
        "individual_passed": individual_passed,
        "combined_passed": combined_passed,
        "post_teardown_reproduced": post_teardown_reproduced,
        "c1_disk_immutability": {
            "files_hashed": total_pyphi_files,
            "files_changed": len(changed_files),
            "passed": c1_pass,
        },
        "c2_teardown": {
            "targets_verified": targets_checked_count,
            "teardown_mismatches": len(teardown_mismatches),
            "post_teardown_reproduced": post_teardown_reproduced,
            "passed": c2_pass,
        },
        "c3_sia_invariance": c3,
        "hypotheses": {
            "H1": "SUPPORTED" if h1_pass else "REFUTED",
            "H2": "SUPPORTED" if h2_pass else "REFUTED",
            "H3": "SUPPORTED" if h3_pass else "REFUTED",
            "H4": "SUPPORTED" if h4_pass else "REFUTED",
            "H5": "SUPPORTED" if h5_pass else "REFUTED",
            "H6": "SUPPORTED" if h6_pass else "REFUTED",
        },
        "baseline_details": baseline_details,
        "individual_details": individual_details,
        "combined_details": combined_details,
        "elapsed_sec": round(elapsed, 3),
    }

    if args.write_results:
        (_THIS_DIR / "results.json").write_text(json.dumps(summary, indent=2) + "\n")

    print(f"PYPHI-MDLT AUDIT: {len(defect_ids)} defects, {total_probes} probes")
    for did in defect_ids:
        b = baseline_details[did]
        ind = individual_details[did]
        comb = combined_details[did]
        print(
            f"  {did}: baseline_repro={b['reproduced']}/{b['total']} "
            f"individual_pass={ind['passed']}/{ind['total']} "
            f"combined_pass={comb['passed']}/{comb['total']} "
            f"teardown_mismatches={ind['teardown_mismatches']}"
        )
        # Print any unexpected failure for debugging
        for item in b["probes"]:
            if not item["reproduced"]:
                print(f"    [BASELINE NOT REPRO] {item['probe']}: {item['detail']}")
        for item in ind["probes"]:
            if not item["passed"]:
                print(f"    [INDIV FAIL] {item['probe']}: {item['detail']}")
        for item in comb["probes"]:
            if not item["passed"]:
                print(f"    [COMBINED FAIL] {item['probe']}: {item['detail']}")

    print(f"BASELINE REPRODUCTION: {baseline_reproduced}/{total_probes} probes")
    print(f"INDIVIDUAL PATCHES: {individual_passed}/{total_probes} probes")
    print(f"COMBINED ALL_PATCHES: {combined_passed}/{total_probes} probes")
    print(f"C1 disk immutability: {len(changed_files)}/{total_pyphi_files} files modified: {'PASS' if c1_pass else 'FAIL'}")
    print(
        f"C2 reversible teardown: {len(teardown_mismatches)}/{targets_checked_count} descriptor mismatches, "
        f"post-teardown baseline={post_teardown_reproduced}/{total_probes}: {'PASS' if c2_pass else 'FAIL'}"
    )
    print(
        f"C3 IIT 4.0 sia() invariance: {c3['cut_matches']}/{c3['reachable_states_tested']} reachable states "
        f"across {c3['networks_tested']} networks, max |delta_phi| = {c3['max_abs_delta_phi']:.6f} bits: "
        f"{'PASS' if c3_pass else 'FAIL'}"
    )
    print(
        f"VERDICTS: H1={summary['hypotheses']['H1']} H2={summary['hypotheses']['H2']} "
        f"H3={summary['hypotheses']['H3']} H4={summary['hypotheses']['H4']} "
        f"H5={summary['hypotheses']['H5']} H6={summary['hypotheses']['H6']}"
    )
    print(f"ELAPSED: {elapsed:.2f} s")

    if not all([c1_pass, c2_pass, c3_pass, h1_pass, h2_pass, h3_pass]):
        sys.exit(1)


if __name__ == "__main__":
    main()
