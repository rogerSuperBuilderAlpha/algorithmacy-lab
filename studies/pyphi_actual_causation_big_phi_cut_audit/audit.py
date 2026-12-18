"""Empirical PyPhi 4.0 (b78d0e342) audit of actual causation, cut models,
validators, utilities, and concept-style Big-Phi.

Runs 48 empirical probes across 12 pre-registered defects (PYPHI-ACV-01..12),
verifies individual and combined reversible in-memory patches (patches.py),
and checks Controls C1 (77-file SHA-256 read-only integrity), C2 (clean
teardown), and C3 (>= 30 canonical IIT 4.0 sia() invariance pairs).
"""

from __future__ import annotations

import hashlib
import json
import os
import sys
import time
from pathlib import Path
from types import SimpleNamespace

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import actual, compute, examples, jsonify, models, new_big_phi, tpm as tpm_mod, utils, validate
from pyphi.conf import config
from pyphi.direction import Direction
from pyphi.labels import NodeLabels
from pyphi.models import cuts as cuts_mod

# Allow running either as script or module
THIS_DIR = Path(__file__).resolve().parent
if str(THIS_DIR) not in sys.path:
    sys.path.insert(0, str(THIS_DIR))

from patches import PATCH_REGISTRY, all_patches

config.PROGRESS_BARS = False


# ---------------------------------------------------------------------------
# Helper networks
# ---------------------------------------------------------------------------
def _make_unreachable_net():
    """3-node deterministic network where state (1, 1, 1) is unreachable (node 2 is always 0)."""
    sbn = np.zeros((8, 3), dtype=float)
    for i in range(8):
        s0 = (i >> 0) & 1
        s1 = (i >> 1) & 1
        s2 = (i >> 2) & 1
        sbn[i, 0] = float(s1 ^ s2)
        sbn[i, 1] = float(s0)
        sbn[i, 2] = 0.0  # makes any state with s2 == 1 unreachable
    cm = np.array([[0, 1, 0], [1, 0, 0], [1, 0, 0]], dtype=int)
    return pyphi.Network(sbn, cm=cm, node_labels=("A", "B", "C"))


def _make_triad_net(rule: str, eps: float = 0.02):
    """3-node noisy XOR / AND / MAJ triad (all 8 states reachable when eps > 0)."""
    sbn = np.zeros((8, 3), dtype=float)
    for i in range(8):
        s = [(i >> k) & 1 for k in range(3)]
        for k in range(3):
            a, b = s[(k + 1) % 3], s[(k + 2) % 3]
            if rule == "XOR":
                v = a ^ b
            elif rule == "AND":
                v = a & b
            elif rule == "MAJ":
                v = 1 if (s[0] + s[1] + s[2]) >= 2 else 0
            else:
                raise ValueError(rule)
            sbn[i, k] = (1.0 - eps) if v else eps
    cm = np.ones((3, 3), dtype=int) - np.eye(3, dtype=int) if rule != "MAJ" else np.ones((3, 3), dtype=int)
    return pyphi.Network(sbn, cm=cm, node_labels=("A", "B", "C"))


def _make_actual_net():
    """3-node network with nontrivial background dependence for actual causation probes."""
    # Node 0 = s1 XOR s2, Node 1 = s0 OR s2, Node 2 = s0 AND s1
    sbn = np.zeros((8, 3), dtype=float)
    for i in range(8):
        s0, s1, s2 = (i >> 0) & 1, (i >> 1) & 1, (i >> 2) & 1
        eps = 0.05
        sbn[i, 0] = (1.0 - eps) if (s1 ^ s2) else eps
        sbn[i, 1] = (1.0 - eps) if (s0 | s2) else eps
        sbn[i, 2] = (1.0 - eps) if (s0 & s1) else eps
    cm = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], dtype=int)
    return pyphi.Network(sbn, cm=cm, node_labels=("A", "B", "C"))


def _hash_pyphi_tree():
    pyphi_root = Path(pyphi.__file__).resolve().parent
    hashes = {}
    for p in sorted(pyphi_root.rglob("*.py")):
        rel = str(p.relative_to(pyphi_root))
        hashes[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return hashes


# ---------------------------------------------------------------------------
# Probes (4 probes per defect x 12 defects = 48 probes)
# Each probe returns (ok: bool, detail: str) where ok == True means FIXED /
# compliant behavior and ok == False means the defect reproduced.
# ---------------------------------------------------------------------------
def build_probes():
    net_unreach = _make_unreachable_net()
    net_ac = _make_actual_net()
    net_basic = examples.basic_network()
    labels_ab = NodeLabels(("A", "B"), (0, 1))
    labels_abc = NodeLabels(("A", "B", "C"), (0, 1, 2))

    # --- PYPHI-ACV-01: backward_tpm ignores VALIDATE_SUBSYSTEM_STATES = False ---
    def p01_backward_tpm_flag():
        with config.override(VALIDATE_SUBSYSTEM_STATES=False):
            try:
                bt = tpm_mod.backward_tpm(net_unreach.tpm, (0, 0, 1), (0, 1))
                return (not np.isnan(bt.tpm).any(), f"shape={bt.shape}")
            except pyphi.exceptions.StateUnreachableError as e:
                return (False, f"raised {type(e).__name__}: {e}")

    def p01_subsystem_unreachable():
        with config.override(VALIDATE_SUBSYSTEM_STATES=False):
            try:
                sub = pyphi.Subsystem(net_unreach, (0, 0, 1), (0, 1))
                return (not np.isnan(sub.cause_tpm.tpm).any(), f"sub={sub}")
            except pyphi.exceptions.StateUnreachableError as e:
                return (False, f"raised {type(e).__name__}: {e}")

    def p01_transition_unreachable_before():
        # before_state=(0, 0, 1) is unreachable, after_state=(1, 0, 0) IS reachable from (0, 0, 1)
        try:
            tr = actual.Transition(net_unreach, (0, 0, 1), (1, 0, 0), (0, 1), (0, 1))
            return (tr.before_state == (0, 0, 1) and tr.after_state == (1, 0, 0), "Transition built")
        except pyphi.exceptions.StateUnreachableError as e:
            return (False, f"raised {type(e).__name__}: {e}")

    def p01_still_raises_when_enabled():
        # Ensure VALIDATE_SUBSYSTEM_STATES=True STILL raises StateUnreachableError
        # (and test remove_background=True under False)
        with config.override(VALIDATE_SUBSYSTEM_STATES=False):
            try:
                bt = tpm_mod.backward_tpm(
                    net_unreach.tpm, (1, 1, 1), (0, 1), remove_background=True
                )
                ok_false = bt.shape[-1] == 2 and not np.isnan(bt.tpm).any()
            except pyphi.exceptions.StateUnreachableError as e:
                return (False, f"raised under False: {e}")
        with config.override(VALIDATE_SUBSYSTEM_STATES=True):
            try:
                tpm_mod.backward_tpm(net_unreach.tpm, (1, 1, 1), (0, 1))
                return (False, "failed to raise under True")
            except pyphi.exceptions.StateUnreachableError:
                return (ok_false, "False->ok(remove_bg), True->raises")

    # --- PYPHI-ACV-02: Transition.__init__ string labels freeze entire network ---
    def p02_external_indices_str_vs_int():
        t_int = actual.Transition(net_ac, (1, 0, 1), (1, 1, 0), (0, 1), (0, 1))
        t_str = actual.Transition(net_ac, (1, 0, 1), (1, 1, 0), ("A", "B"), ("A", "B"))
        ok = t_int.effect_system.external_indices == t_str.effect_system.external_indices
        return (
            ok,
            f"int_ext={t_int.effect_system.external_indices}, str_ext={t_str.effect_system.external_indices}",
        )

    def p02_effect_tpm_matches():
        t_int = actual.Transition(net_ac, (1, 0, 1), (1, 1, 0), (0, 1), (0, 1))
        t_str = actual.Transition(net_ac, (1, 0, 1), (1, 1, 0), ("A", "B"), ("A", "B"))
        ok = np.allclose(t_int.effect_system.effect_tpm.tpm, t_str.effect_system.effect_tpm.tpm)
        return (ok, f"tpm_equal={ok}")

    def p02_cause_ratio_matches():
        t_int = actual.Transition(net_ac, (1, 0, 0), (0, 1, 0), (0, 1), (0, 1))
        t_str = actual.Transition(net_ac, (1, 0, 0), (0, 1, 0), ("A", "B"), ("A", "B"))
        r_int = t_int.effect_ratio((0,), (1,))
        r_str = t_str.effect_ratio((0,), (1,))
        ok = np.isclose(r_int, r_str, atol=1e-9) and r_int > 0.0
        return (ok, f"r_int={r_int:.6f}, r_str={r_str:.6f}")

    def p02_single_label_subset():
        t_int = actual.Transition(net_ac, (1, 1, 0), (1, 1, 1), (0,), (1, 2))
        t_str = actual.Transition(net_ac, (1, 1, 0), (1, 1, 1), ("A",), ("B", "C"))
        ok = (
            t_int.effect_system.external_indices == t_str.effect_system.external_indices
            and t_int.cause_indices == t_str.cause_indices
        )
        return (
            ok,
            f"int_ext={t_int.effect_system.external_indices}, str_ext={t_str.effect_system.external_indices}",
        )

    # --- PYPHI-ACV-03: Transition drops noise_background ---
    def p03_apply_cut_preserves_noise_bg():
        tr = actual.Transition(
            net_ac, (1, 0, 1), (1, 1, 0), (0, 1), (0, 1), noise_background=True
        )
        cut = models.NullCut((0, 1), net_ac.node_labels)
        tr_cut = tr.apply_cut(cut)
        ok = tr_cut.effect_system.external_indices == ()
        return (
            ok,
            f"orig_ext={tr.effect_system.external_indices}, cut_ext={tr_cut.effect_system.external_indices}",
        )

    def p03_to_json_roundtrip_noise_bg():
        tr = actual.Transition(
            net_ac, (1, 0, 1), (1, 1, 0), (0, 1), (0, 1), noise_background=True
        )
        j = tr.to_json()
        if "noise_background" not in j:
            return (False, f"to_json keys missing noise_background: {sorted(j.keys())}")
        tr2 = jsonify.loads(jsonify.dumps(tr))
        ok = tr2.effect_system.external_indices == () and getattr(tr2, "noise_background", False) is True
        return (ok, f"roundtrip_ext={tr2.effect_system.external_indices}")

    def p03_eq_distinguishes_noise_bg():
        t_frozen = actual.Transition(
            net_ac, (1, 0, 1), (1, 1, 0), (0, 1), (0, 1), noise_background=False
        )
        t_noised = actual.Transition(
            net_ac, (1, 0, 1), (1, 1, 0), (0, 1), (0, 1), noise_background=True
        )
        ok = (t_frozen != t_noised)
        return (ok, f"eq={t_frozen == t_noised}")

    def p03_eq_none_no_crash():
        tr = actual.Transition(net_ac, (1, 0, 1), (1, 1, 0), (0, 1, 2), (0, 1, 2))
        try:
            res = (tr == None)  # noqa: E711
            return (res is False, f"tr==None -> {res}")
        except AttributeError as e:
            return (False, f"raised AttributeError: {e}")

    # --- PYPHI-ACV-04: Transition.find_mip UnboundLocalError on empty mechanism ---
    def p04_empty_mech_cause():
        tr = actual.Transition(net_ac, (1, 0, 1), (1, 1, 0), (0, 1, 2), (0, 1, 2))
        try:
            ria = tr.find_mip(Direction.CAUSE, (), (0,))
            return (ria.alpha == 0.0 and ria.mechanism == (), f"alpha={ria.alpha}")
        except UnboundLocalError as e:
            return (False, f"raised UnboundLocalError: {e}")

    def p04_empty_mech_effect():
        tr = actual.Transition(net_ac, (1, 0, 1), (1, 1, 0), (0, 1, 2), (0, 1, 2))
        try:
            ria = tr.find_mip(Direction.EFFECT, (), (1,))
            return (ria.alpha == 0.0 and ria.mechanism == (), f"alpha={ria.alpha}")
        except UnboundLocalError as e:
            return (False, f"raised UnboundLocalError: {e}")

    def p04_empty_mech_two_node_purview():
        tr = actual.Transition(net_ac, (1, 0, 1), (1, 1, 0), (0, 1, 2), (0, 1, 2))
        try:
            ria = tr.find_mip(Direction.CAUSE, (), (0, 1))
            return (ria.alpha == 0.0 and ria.purview == (0, 1), f"alpha={ria.alpha}")
        except UnboundLocalError as e:
            return (False, f"raised UnboundLocalError: {e}")

    def p04_empty_mech_allow_neg():
        tr = actual.Transition(net_ac, (1, 0, 1), (1, 1, 0), (0, 1, 2), (0, 1, 2))
        try:
            ria = tr.find_mip(Direction.EFFECT, (), (0, 1), allow_neg=True)
            return (ria.alpha == 0.0, f"alpha={ria.alpha}")
        except UnboundLocalError as e:
            return (False, f"raised UnboundLocalError: {e}")

    # --- PYPHI-ACV-05: nice_true_ces crashes/truncates on asymmetric lists ---
    def _mk_ev(direction, alpha, mech, purv):
        return SimpleNamespace(direction=direction, alpha=alpha, mechanism=mech, purview=purv)

    def p05_cause_only_account():
        tc = [_mk_ev(Direction.CAUSE, 0.5, (0,), (1,))]
        try:
            out = actual.nice_true_ces(tc)
            return (len(out) == 1 and out[0][0] is not None and out[0][1] is None, f"out={out}")
        except IndexError as e:
            return (False, f"raised IndexError: {e}")

    def p05_more_causes_than_effects():
        tc = [
            _mk_ev(Direction.CAUSE, 0.5, (0,), (1,)),
            _mk_ev(Direction.CAUSE, 0.25, (1,), (0,)),
            _mk_ev(Direction.EFFECT, 0.75, (0,), (1,)),
        ]
        try:
            out = actual.nice_true_ces(tc)
            return (len(out) == 2 and out[1][1] is None, f"len={len(out)}")
        except IndexError as e:
            return (False, f"raised IndexError: {e}")

    def p05_more_effects_than_causes():
        tc = [
            _mk_ev(Direction.CAUSE, 0.5, (0,), (1,)),
            _mk_ev(Direction.EFFECT, 0.75, (0,), (1,)),
            _mk_ev(Direction.EFFECT, 0.30, (1,), (0,)),
        ]
        out = actual.nice_true_ces(tc)
        return (len(out) == 2 and out[1][0] is None and out[1][1] is not None, f"len={len(out)}")

    def p05_effect_only_account():
        tc = [_mk_ev(Direction.EFFECT, 0.8, (0,), (1,))]
        out = actual.nice_true_ces(tc)
        return (len(out) == 1 and out[0][0] is None and out[0][1] is not None, f"len={len(out)}")

    # --- PYPHI-ACV-06: SystemPartition.__eq__ and __hash__ ignore direction ---
    def p06_cause_vs_effect_neq():
        sp_c = cuts_mod.SystemPartition(Direction.CAUSE, (0,), (1,))
        sp_e = cuts_mod.SystemPartition(Direction.EFFECT, (0,), (1,))
        return (sp_c != sp_e, f"eq={sp_c == sp_e}")

    def p06_set_dedup_preserves_both():
        sp_c = cuts_mod.SystemPartition(Direction.CAUSE, (0,), (1,))
        sp_e = cuts_mod.SystemPartition(Direction.EFFECT, (0,), (1,))
        s = {sp_c, sp_e}
        return (len(s) == 2, f"set_len={len(s)}")

    def p06_dict_key_distinct():
        sp_c = cuts_mod.SystemPartition(Direction.CAUSE, (0, 1), (2,))
        sp_e = cuts_mod.SystemPartition(Direction.EFFECT, (0, 1), (2,))
        d = {sp_c: "cause", sp_e: "effect"}
        return (len(d) == 2 and d[sp_c] == "cause" and d[sp_e] == "effect", f"dict_len={len(d)}")

    def p06_bidir_vs_cause_neq():
        sp_c = cuts_mod.SystemPartition(Direction.CAUSE, (0,), (1, 2))
        sp_b = cuts_mod.SystemPartition(Direction.BIDIRECTIONAL, (0,), (1, 2))
        return (sp_c != sp_b and hash(sp_c) != hash(sp_b), f"eq={sp_c == sp_b}")

    # --- PYPHI-ACV-07: Cut.format() calls fmt.fmt_part(self) -> AttributeError ---
    def p07_cut_format_no_labels():
        c = cuts_mod.Cut((0,), (1,))
        try:
            s = c.format()
            return (isinstance(s, str) and len(s) > 0, f"formatted={s!r}")
        except AttributeError as e:
            return (False, f"raised AttributeError: {e}")

    def p07_cut_format_with_labels():
        c = cuts_mod.Cut((0,), (1,))
        try:
            s = c.format(node_labels=labels_ab)
            return ("A" in s and "B" in s, f"formatted={s!r}")
        except AttributeError as e:
            return (False, f"raised AttributeError: {e}")

    def p07_cut_format_multi_node():
        c = cuts_mod.Cut((0, 1), (2,), node_labels=labels_abc)
        try:
            s = c.format()
            return ("A" in s and "C" in s, f"formatted={s!r}")
        except AttributeError as e:
            return (False, f"raised AttributeError: {e}")

    def p07_syspart_format():
        sp = cuts_mod.SystemPartition(Direction.CAUSE, (0,), (1,), node_labels=labels_ab)
        try:
            s = sp.format()
            return (isinstance(s, str) and "A" in s and "B" in s, f"formatted={s!r}")
        except AttributeError as e:
            return (False, f"raised AttributeError: {e}")

    # --- PYPHI-ACV-08: CompleteGeneralKCut / CompleteGeneralSetPartition JSON ---
    def p08_complete_general_kcut_from_json():
        c = cuts_mod.CompleteGeneralKCut((0, 1))
        try:
            c2 = cuts_mod.CompleteGeneralKCut.from_json(c.to_json())
            return (c == c2, f"from_json_eq={c == c2}")
        except (TypeError, KeyError) as e:
            return (False, f"raised {type(e).__name__}: {e}")

    def p08_complete_general_kcut_jsonify_roundtrip():
        c = cuts_mod.CompleteGeneralKCut((0, 1), node_labels=labels_ab)
        try:
            c2 = jsonify.loads(jsonify.dumps(c))
            return (c == c2 and c2.node_labels == labels_ab, f"roundtrip_eq={c == c2}")
        except (TypeError, KeyError) as e:
            return (False, f"raised {type(e).__name__}: {e}")

    def p08_complete_general_set_part_from_json():
        c = cuts_mod.CompleteGeneralSetPartition((0, 1, 2))
        try:
            c2 = cuts_mod.CompleteGeneralSetPartition.from_json(c.to_json())
            return (type(c2) is cuts_mod.CompleteGeneralSetPartition and c == c2, f"from_json_eq={c == c2}")
        except (TypeError, KeyError) as e:
            return (False, f"raised {type(e).__name__}: {e}")

    def p08_complete_general_set_part_jsonify_roundtrip():
        c = cuts_mod.CompleteGeneralSetPartition((0, 1, 2), node_labels=labels_abc)
        try:
            c2 = jsonify.loads(jsonify.dumps(c))
            return (type(c2) is cuts_mod.CompleteGeneralSetPartition and c == c2 and c2.indices == (0, 1, 2), f"roundtrip_eq={c == c2}")
        except (TypeError, KeyError) as e:
            return (False, f"raised {type(e).__name__}: {e}")

    # --- PYPHI-ACV-09: Part.__eq__ AttributeError & ordering node_labels TypeError ---
    def p09_part_eq_none():
        p = cuts_mod.Part((0,), (1,))
        try:
            res = (p == None)  # noqa: E711
            return (res is False, f"p==None -> {res}")
        except AttributeError as e:
            return (False, f"raised AttributeError: {e}")

    def p09_part_eq_tuple():
        p = cuts_mod.Part((0,), (1,))
        try:
            res = (p == ((0,), (1,)))
            return (res is False, f"p==tuple -> {res}")
        except AttributeError as e:
            return (False, f"raised AttributeError: {e}")

    def p09_part_lt_mixed_labels():
        p1 = cuts_mod.Part((0,), (1,), node_labels=labels_ab)
        p2 = cuts_mod.Part((0,), (1,), node_labels=None)
        try:
            res = (p1 < p2)
            return (res is False and (p1 <= p2) is True, f"p1<p2 -> {res}")
        except TypeError as e:
            return (False, f"raised TypeError: {e}")

    def p09_kpartition_normalize_mixed_labels():
        p1 = cuts_mod.Part((0,), (1,), node_labels=labels_ab)
        p2 = cuts_mod.Part((0,), (1,), node_labels=None)
        kp = cuts_mod.KPartition(p1, p2)
        try:
            norm = kp.normalize()
            return (len(norm) == 2, f"normalized_len={len(norm)}")
        except TypeError as e:
            return (False, f"raised TypeError: {e}")

    # --- PYPHI-ACV-10: validate.coarse_grain & validate.time_scale ---
    def p10_coarse_grain_overlap():
        cg = SimpleNamespace(partition=((0,),), grouping=(((0, 1), (1,)),))
        try:
            validate.coarse_grain(cg)
            return (False, "silently accepted overlapping grouping ((0, 1), (1,))")
        except ValueError as e:
            return (True, f"rejected: {e}")

    def p10_coarse_grain_empty_side():
        cg = SimpleNamespace(partition=((0,),), grouping=(((0, 1), ()),))
        try:
            validate.coarse_grain(cg)
            return (False, "silently accepted empty ON group ((0, 1), ())")
        except ValueError as e:
            return (True, f"rejected: {e}")

    def p10_coarse_grain_multi_overlap():
        cg = SimpleNamespace(partition=((0, 1),), grouping=(((0, 1), (1, 2)),))
        try:
            validate.coarse_grain(cg)
            return (False, "silently accepted overlapping grouping ((0, 1), (1, 2))")
        except ValueError as e:
            return (True, f"rejected: {e}")

    def p10_time_scale_bool_true():
        try:
            validate.time_scale(True)
            return (False, "silently accepted bool True as time_scale")
        except ValueError as e:
            return (True, f"rejected: {e}")

    # --- PYPHI-ACV-11: utils.all_same & utils.all_extrema on non-iterators ---
    def p11_all_are_equal_list():
        try:
            res = utils.all_are_equal([1.0, 1.0, 1.0])
            return (res is True, f"res={res}")
        except TypeError as e:
            return (False, f"raised TypeError: {e}")

    def p11_all_are_identical_tuple():
        obj = object()
        try:
            res = utils.all_are_identical((obj, obj))
            return (res is True, f"res={res}")
        except TypeError as e:
            return (False, f"raised TypeError: {e}")

    def p11_all_minima_list():
        try:
            res = utils.all_minima([3, 1, 2, 1])
            return (res == [1, 1], f"res={res}")
        except TypeError as e:
            return (False, f"raised TypeError: {e}")

    def p11_all_maxima_ndarray():
        try:
            res = utils.all_maxima(np.array([1, 4, 2, 4]))
            return (res == [4, 4], f"res={res}")
        except TypeError as e:
            return (False, f"raised TypeError: {e}")

    # --- PYPHI-ACV-12: sia_concept_style & ConceptStyleSystem.concept ---
    def p12_concept_style_system_concept_kwargs():
        sub = pyphi.Subsystem(net_basic, (1, 0, 0), (0, 1))
        css = compute.subsystem.ConceptStyleSystem(sub, Direction.CAUSE)
        try:
            c = css.concept((0,), directions=None, progress=False)
            return (isinstance(c, models.Concept), f"phi={c.phi}")
        except TypeError as e:
            return (False, f"raised TypeError: {e}")

    def p12_sia_concept_style_direct():
        sub = pyphi.Subsystem(net_basic, (1, 0, 0), (0, 1, 2))
        with config.override(
            SYSTEM_CUTS="CONCEPT_STYLE",
            SYSTEM_PARTITION_TYPE="DIRECTED_BI",
            PARALLEL=False,
            PARALLEL_CUT_EVALUATION={},
            PARALLEL_CONCEPT_EVALUATION={},
            PARALLEL_COMPLEX_EVALUATION={},
        ):
            try:
                res = compute.subsystem.sia_concept_style(sub)
                return (hasattr(res, "phi") and res.phi >= 0.0, f"phi={res.phi}")
            except TypeError as e:
                return (False, f"raised TypeError: {e}")

    def p12_sia_with_progress_kwarg():
        sub = pyphi.Subsystem(net_basic, (1, 0, 0), (0, 1))
        with config.override(
            SYSTEM_CUTS="CONCEPT_STYLE",
            SYSTEM_PARTITION_TYPE="DIRECTED_BI",
            PARALLEL=False,
            PARALLEL_CUT_EVALUATION={},
            PARALLEL_CONCEPT_EVALUATION={},
            PARALLEL_COMPLEX_EVALUATION={},
        ):
            try:
                res = compute.subsystem.sia(sub, progress=False)
                return (hasattr(res, "phi") and res.phi >= 0.0, f"phi={res.phi}")
            except TypeError as e:
                return (False, f"raised TypeError: {e}")

    def p12_major_complex_concept_style():
        with config.override(
            SYSTEM_CUTS="CONCEPT_STYLE",
            SYSTEM_PARTITION_TYPE="DIRECTED_BI",
            PARALLEL=False,
            PARALLEL_CUT_EVALUATION={},
            PARALLEL_CONCEPT_EVALUATION={},
            PARALLEL_COMPLEX_EVALUATION={},
        ):
            try:
                # Use a 2-node subnetwork via basic_network's 2-node equivalent for speed
                net2 = pyphi.Network(
                    np.array([[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, 1.0]]),
                    cm=np.array([[0, 1], [1, 0]]),
                )
                res = compute.network.major_complex(net2, (1, 0))
                return (hasattr(res, "phi"), f"phi={res.phi}")
            except TypeError as e:
                return (False, f"raised TypeError: {e}")

    return {
        "PYPHI-ACV-01": [
            ("p01_backward_tpm_flag", p01_backward_tpm_flag),
            ("p01_subsystem_unreachable", p01_subsystem_unreachable),
            ("p01_transition_unreachable_before", p01_transition_unreachable_before),
            ("p01_still_raises_when_enabled", p01_still_raises_when_enabled),
        ],
        "PYPHI-ACV-02": [
            ("p02_external_indices_str_vs_int", p02_external_indices_str_vs_int),
            ("p02_effect_tpm_matches", p02_effect_tpm_matches),
            ("p02_cause_ratio_matches", p02_cause_ratio_matches),
            ("p02_single_label_subset", p02_single_label_subset),
        ],
        "PYPHI-ACV-03": [
            ("p03_apply_cut_preserves_noise_bg", p03_apply_cut_preserves_noise_bg),
            ("p03_to_json_roundtrip_noise_bg", p03_to_json_roundtrip_noise_bg),
            ("p03_eq_distinguishes_noise_bg", p03_eq_distinguishes_noise_bg),
            ("p03_eq_none_no_crash", p03_eq_none_no_crash),
        ],
        "PYPHI-ACV-04": [
            ("p04_empty_mech_cause", p04_empty_mech_cause),
            ("p04_empty_mech_effect", p04_empty_mech_effect),
            ("p04_empty_mech_two_node_purview", p04_empty_mech_two_node_purview),
            ("p04_empty_mech_allow_neg", p04_empty_mech_allow_neg),
        ],
        "PYPHI-ACV-05": [
            ("p05_cause_only_account", p05_cause_only_account),
            ("p05_more_causes_than_effects", p05_more_causes_than_effects),
            ("p05_more_effects_than_causes", p05_more_effects_than_causes),
            ("p05_effect_only_account", p05_effect_only_account),
        ],
        "PYPHI-ACV-06": [
            ("p06_cause_vs_effect_neq", p06_cause_vs_effect_neq),
            ("p06_set_dedup_preserves_both", p06_set_dedup_preserves_both),
            ("p06_dict_key_distinct", p06_dict_key_distinct),
            ("p06_bidir_vs_cause_neq", p06_bidir_vs_cause_neq),
        ],
        "PYPHI-ACV-07": [
            ("p07_cut_format_no_labels", p07_cut_format_no_labels),
            ("p07_cut_format_with_labels", p07_cut_format_with_labels),
            ("p07_cut_format_multi_node", p07_cut_format_multi_node),
            ("p07_syspart_format", p07_syspart_format),
        ],
        "PYPHI-ACV-08": [
            ("p08_complete_general_kcut_from_json", p08_complete_general_kcut_from_json),
            ("p08_complete_general_kcut_jsonify_roundtrip", p08_complete_general_kcut_jsonify_roundtrip),
            ("p08_complete_general_set_part_from_json", p08_complete_general_set_part_from_json),
            ("p08_complete_general_set_part_jsonify_roundtrip", p08_complete_general_set_part_jsonify_roundtrip),
        ],
        "PYPHI-ACV-09": [
            ("p09_part_eq_none", p09_part_eq_none),
            ("p09_part_eq_tuple", p09_part_eq_tuple),
            ("p09_part_lt_mixed_labels", p09_part_lt_mixed_labels),
            ("p09_kpartition_normalize_mixed_labels", p09_kpartition_normalize_mixed_labels),
        ],
        "PYPHI-ACV-10": [
            ("p10_coarse_grain_overlap", p10_coarse_grain_overlap),
            ("p10_coarse_grain_empty_side", p10_coarse_grain_empty_side),
            ("p10_coarse_grain_multi_overlap", p10_coarse_grain_multi_overlap),
            ("p10_time_scale_bool_true", p10_time_scale_bool_true),
        ],
        "PYPHI-ACV-11": [
            ("p11_all_are_equal_list", p11_all_are_equal_list),
            ("p11_all_are_identical_tuple", p11_all_are_identical_tuple),
            ("p11_all_minima_list", p11_all_minima_list),
            ("p11_all_maxima_ndarray", p11_all_maxima_ndarray),
        ],
        "PYPHI-ACV-12": [
            ("p12_concept_style_system_concept_kwargs", p12_concept_style_system_concept_kwargs),
            ("p12_sia_concept_style_direct", p12_sia_concept_style_direct),
            ("p12_sia_with_progress_kwarg", p12_sia_with_progress_kwarg),
            ("p12_major_complex_concept_style", p12_major_complex_concept_style),
        ],
    }


def run_canonical_invariance():
    """Control C3: >= 30 canonical IIT 4.0 new_big_phi.sia() pairs."""
    nets = [
        ("basic_network", examples.basic_network()),
        ("triad_XOR_010", _make_triad_net("XOR", eps=0.10)),
        ("triad_AND_010", _make_triad_net("AND", eps=0.10)),
        ("triad_XOR_002", _make_triad_net("XOR", eps=0.02)),
        ("triad_AND_002", _make_triad_net("AND", eps=0.02)),
        ("triad_MAJ_002", _make_triad_net("MAJ", eps=0.02)),
    ]
    pairs = []
    for name, net in nets:
        for state in utils.all_states(net.size):
            try:
                sub = pyphi.Subsystem(net, state, net.node_indices)
            except pyphi.exceptions.StateUnreachableError:
                continue
            pairs.append((name, net, state))

    max_delta = 0.0
    mismatches = 0
    rows = []
    for name, net, state in pairs:
        s0 = pyphi.Subsystem(net, state, net.node_indices)
        r0 = new_big_phi.sia(s0)
        with all_patches():
            s1 = pyphi.Subsystem(net, state, net.node_indices)
            r1 = new_big_phi.sia(s1)
        delta = abs(float(r0.phi) - float(r1.phi))
        if delta > max_delta:
            max_delta = delta
        if delta > 0.0 or r0.partition != r1.partition:
            mismatches += 1
        rows.append(
            {
                "network": name,
                "state": list(state),
                "phi_baseline": float(r0.phi),
                "phi_patched": float(r1.phi),
                "delta": delta,
            }
        )
    return {
        "n_pairs": len(pairs),
        "mismatches": mismatches,
        "max_abs_delta_phi": max_delta,
        "passed": len(pairs) >= 30 and mismatches == 0 and max_delta == 0.0,
        "sample_rows": rows[:8],
    }


def main():
    t0 = time.perf_counter()
    hashes_before = _hash_pyphi_tree()
    probes_by_defect = build_probes()

    defect_results = {}
    total_probes = 0
    total_reproduced = 0
    total_indiv_fixed = 0
    total_teardown_clean = 0

    for defect_id, probes in probes_by_defect.items():
        base_rows = []
        indiv_rows = []
        teardown_rows = []

        # 1. Baseline
        for pname, pfn in probes:
            ok, detail = pfn()
            base_rows.append({"probe": pname, "ok": bool(ok), "detail": detail})
            total_probes += 1
            if not bool(ok):
                total_reproduced += 1

        # 2. Individual patch
        with PATCH_REGISTRY[defect_id]():
            for pname, pfn in probes:
                ok, detail = pfn()
                indiv_rows.append({"probe": pname, "ok": bool(ok), "detail": detail})
                if bool(ok):
                    total_indiv_fixed += 1

        # 3. Teardown check (must reproduce baseline defect again)
        for pname, pfn in probes:
            ok, detail = pfn()
            teardown_rows.append({"probe": pname, "ok": bool(ok), "detail": detail})

        teardown_ok = all(
            b["ok"] == t["ok"] for b, t in zip(base_rows, teardown_rows)
        )
        if teardown_ok:
            total_teardown_clean += 1

        defect_results[defect_id] = {
            "n_probes": len(probes),
            "baseline_reproduced": sum(1 for r in base_rows if not r["ok"]),
            "individual_fixed": sum(1 for r in indiv_rows if r["ok"]),
            "teardown_clean": teardown_ok,
            "baseline": base_rows,
            "individual_patched": indiv_rows,
        }

    # 4. Combined all_patches() + combined teardown
    total_combined_fixed = 0
    with all_patches():
        for defect_id, probes in probes_by_defect.items():
            comb_rows = []
            for pname, pfn in probes:
                ok, detail = pfn()
                comb_rows.append({"probe": pname, "ok": bool(ok), "detail": detail})
                if bool(ok):
                    total_combined_fixed += 1
            defect_results[defect_id]["combined_fixed"] = sum(
                1 for r in comb_rows if r["ok"]
            )
            defect_results[defect_id]["combined_patched"] = comb_rows

    # Combined teardown verification
    combined_teardown_ok = True
    for defect_id, probes in probes_by_defect.items():
        for (pname, pfn), b in zip(probes, defect_results[defect_id]["baseline"]):
            ok, _ = pfn()
            if ok != b["ok"]:
                combined_teardown_ok = False

    # 5. Control C3: canonical IIT 4.0 sia() invariance
    c3 = run_canonical_invariance()

    # 6. Control C1: read-only site-packages/pyphi/ SHA-256 check
    hashes_after = _hash_pyphi_tree()
    modified_files = [
        k for k in set(hashes_before) | set(hashes_after)
        if hashes_before.get(k) != hashes_after.get(k)
    ]
    c1 = {
        "total_py_files": len(hashes_before),
        "modified_files": len(modified_files),
        "passed": len(hashes_before) == 77 and len(modified_files) == 0,
    }
    c2 = {
        "individual_teardowns_clean": total_teardown_clean,
        "total_defects": len(probes_by_defect),
        "combined_teardown_clean": combined_teardown_ok,
        "passed": total_teardown_clean == len(probes_by_defect) and combined_teardown_ok,
    }

    # Hypothesis verdicts
    n_defects = len(probes_by_defect)
    defects_reproduced = sum(
        1 for d in defect_results.values() if d["baseline_reproduced"] == d["n_probes"]
    )
    ac_ids = [f"PYPHI-ACV-0{i}" for i in range(1, 6)]
    cut_ids = [f"PYPHI-ACV-0{i}" for i in range(6, 10)]
    val_ids = ["PYPHI-ACV-10", "PYPHI-ACV-11", "PYPHI-ACV-12"]

    hypotheses = {
        "H1": {
            "description": "All 12/12 pre-registered defects reproduce deterministically on unmodified PyPhi 4.0",
            "supported": defects_reproduced == n_defects and total_reproduced == total_probes,
            "evidence": f"{defects_reproduced}/{n_defects} defects, {total_reproduced}/{total_probes} probes reproduced",
        },
        "H2": {
            "description": "Every individual patch resolves 100% of its target probes",
            "supported": total_indiv_fixed == total_probes,
            "evidence": f"{total_indiv_fixed}/{total_probes} probes fixed individually",
        },
        "H3": {
            "description": "Combined all_patches() resolves 100% of probes simultaneously with zero conflicts",
            "supported": total_combined_fixed == total_probes,
            "evidence": f"{total_combined_fixed}/{total_probes} probes fixed simultaneously",
        },
        "H4": {
            "description": "Actual-causation patches (01-05) restore end-to-end Transition/find_mip/nice_true_ces integrity",
            "supported": all(
                defect_results[i]["combined_fixed"] == defect_results[i]["n_probes"]
                for i in ac_ids
            ),
            "evidence": f"{sum(defect_results[i]['combined_fixed'] for i in ac_ids)}/{sum(defect_results[i]['n_probes'] for i in ac_ids)} AC probes fixed",
        },
        "H5": {
            "description": "Cut-model patches (06-09) restore SystemPartition/Cut/CompleteGeneralKCut/Part invariants",
            "supported": all(
                defect_results[i]["combined_fixed"] == defect_results[i]["n_probes"]
                for i in cut_ids
            ),
            "evidence": f"{sum(defect_results[i]['combined_fixed'] for i in cut_ids)}/{sum(defect_results[i]['n_probes'] for i in cut_ids)} cut probes fixed",
        },
        "H6": {
            "description": "Validator, utility, and concept-style patches (10-12) resolve all API/validation defects",
            "supported": all(
                defect_results[i]["combined_fixed"] == defect_results[i]["n_probes"]
                for i in val_ids
            ),
            "evidence": f"{sum(defect_results[i]['combined_fixed'] for i in val_ids)}/{sum(defect_results[i]['n_probes'] for i in val_ids)} validator/util/concept-style probes fixed",
        },
    }

    elapsed = time.perf_counter() - t0
    summary = {
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "pyphi_path": str(Path(pyphi.__file__).resolve().parent),
        "runtime_seconds": round(elapsed, 3),
        "n_defects": n_defects,
        "defects_reproduced": defects_reproduced,
        "total_probes": total_probes,
        "baseline_reproduced": total_reproduced,
        "individual_fixed": total_indiv_fixed,
        "combined_fixed": total_combined_fixed,
        "controls": {"C1": c1, "C2": c2, "C3": c3},
        "hypotheses": hypotheses,
        "defects": defect_results,
    }

    out_path = THIS_DIR / "results.json"
    out_path.write_text(json.dumps(summary, indent=2) + "\n")

    print(f"PYPHI_AUDIT_SUMMARY: {defects_reproduced}/{n_defects} defects reproduced, {total_reproduced}/{total_probes} baseline probes failed")
    print(f"PATCH_EFFICACY: individual={total_indiv_fixed}/{total_probes}, combined={total_combined_fixed}/{total_probes}")
    print(f"CONTROL_C1: {c1['modified_files']}/{c1['total_py_files']} pyphi files modified (PASS={c1['passed']})")
    print(f"CONTROL_C2: {c2['individual_teardowns_clean']}/{c2['total_defects']} individual + combined={c2['combined_teardown_clean']} clean teardowns (PASS={c2['passed']})")
    print(f"CONTROL_C3: {c3['n_pairs']} canonical sia() pairs, mismatches={c3['mismatches']}, max_delta_phi={c3['max_abs_delta_phi']:.6f} bits (PASS={c3['passed']})")
    verdicts = " ".join(f"{k}={'S' if v['supported'] else 'R'}" for k, v in hypotheses.items())
    print(f"HYPOTHESES: {verdicts}")
    print(f"RUNTIME_SECONDS: {elapsed:.3f}")


if __name__ == "__main__":
    main()
