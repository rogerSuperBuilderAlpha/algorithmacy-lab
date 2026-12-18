"""Reversible in-memory patch prototypes for PyPhi 4.0 upstream PR candidates.

IMPORTANT: Never writes to site-packages/pyphi/ on disk. Every patch is applied
inside a try/finally context that restores the exact original attributes.
"""

from __future__ import annotations

import copy
import warnings
from typing import Any, Callable, Dict, List

import numpy as np
import pyphi
from pyphi import actual, cache as pyphi_cache, conf, config, jsonify, tpm as pyphi_tpm
from pyphi.direction import Direction
from pyphi.metrics import distribution as dist_metrics
from pyphi.new_big_phi import NullPhiStructure


def _make_xor_ring(n: int = 3, eps: float = 0.05) -> pyphi.Network:
    tpm = np.zeros((2**n, n), dtype=float)
    cm = np.zeros((n, n), dtype=int)
    for i in range(n):
        cm[(i - 1) % n, i] = 1
        cm[(i + 1) % n, i] = 1
    for s in range(2**n):
        bits = [(s >> i) & 1 for i in range(n)]
        for i in range(n):
            tpm[s, i] = (1.0 - eps) if (bits[(i - 1) % n] ^ bits[(i + 1) % n]) else eps
    return pyphi.Network(tpm, cm=cm, node_labels=tuple(f"N{i}" for i in range(n)))


def run_patch_01_actual_state_probability() -> Dict[str, Any]:
    """PATCH-01: Fix Transition.state_probability() for empty purview / 1-element repertoire."""
    net = _make_xor_ring(3, 0.05)
    tr = actual.Transition(net, (0, 1, 0), (1, 0, 1), (0, 1, 2), (0, 1, 2))
    orig = actual.Transition.state_probability

    before_err = None
    try:
        actual.directed_account(tr, Direction.CAUSE)
    except Exception as exc:
        before_err = f"{type(exc).__name__}: {exc}"

    def patched_state_probability(self, direction, repertoire, purview):
        if not purview or np.ndim(repertoire) == 0 or np.asarray(repertoire).size == 1:
            return float(np.asarray(repertoire).item())
        return orig(self, direction, repertoire, purview)

    actual.Transition.state_probability = patched_state_probability
    try:
        da = actual.directed_account(tr, Direction.CAUSE)
        acc = actual.account(tr)
        ac_sia = actual.sia(tr)
        passed = (
            before_err is not None
            and len(da) > 0
            and len(acc) > 0
            and float(ac_sia.alpha) >= 0.0
        )
        detail = {
            "before_error": before_err,
            "after_directed_account_len": len(da),
            "after_account_len": len(acc),
            "after_sia_alpha": float(ac_sia.alpha),
        }
    finally:
        actual.Transition.state_probability = orig

    return {
        "patch_id": "PATCH-01",
        "target": "pyphi/actual.py:291",
        "issue_id": "PYPHI-PCCA-01",
        "summary": "Handle empty-purview / size-1 repertoire in Transition.state_probability()",
        "passed": passed,
        "detail": detail,
    }


def run_patch_02_conf_override() -> Dict[str, Any]:
    """PATCH-02: Deep-copy snapshot, __enter__ capture, and diff-only restore in Config._override."""
    orig_snapshot = conf.Config.snapshot
    orig_init = conf._override.__init__
    orig_enter = conf._override.__enter__
    orig_exit = conf._override.__exit__
    orig_opt_set = conf.Option.__set__

    def patched_snapshot(self):
        return copy.deepcopy(self._values)

    def patched_init(self, conf_obj, **new_values):
        self.conf = conf_obj
        self.new_values = new_values
        self.initial_values = None

    def patched_enter(self):
        self.initial_values = self.conf.snapshot()
        self.conf.load_dict(self.new_values)

    def patched_exit(self, *exc):
        if self.initial_values is not None:
            changed = {
                k: v
                for k, v in self.initial_values.items()
                if self.conf._values.get(k) != v
            }
            self.conf.load_dict(changed)
        return False

    def patched_opt_set(self, obj, value):
        previous = obj._values[self.name]
        if value == previous and type(value) is type(previous):
            return
        return orig_opt_set(self, obj, value)

    conf.Config.snapshot = patched_snapshot
    conf._override.__init__ = patched_init
    conf._override.__enter__ = patched_enter
    conf._override.__exit__ = patched_exit
    conf.Option.__set__ = patched_opt_set
    try:
        with config.override(PROGRESS_BARS=False):
            config.RAY_CONFIG["__patch02_probe__"] = 999
        no_leak = "__patch02_probe__" not in config.RAY_CONFIG

        with warnings.catch_warnings(record=True) as rec:
            warnings.simplefilter("always")
            with config.override(PROGRESS_BARS=False):
                pass
        no_spurious_warn = len(rec) == 0

        @config.override(PRECISION=6)
        def _decorated():
            return config.PRECISION

        orig_sc = config.SHORTCIRCUIT_SIA
        config.SHORTCIRCUIT_SIA = not orig_sc
        try:
            _ = _decorated()
            no_clobber = config.SHORTCIRCUIT_SIA == (not orig_sc)
        finally:
            config.SHORTCIRCUIT_SIA = orig_sc

        passed = no_leak and no_spurious_warn and no_clobber
        detail = {
            "no_shallow_leak": no_leak,
            "no_spurious_warning": no_spurious_warn,
            "no_decorator_clobber": no_clobber,
        }
    finally:
        conf.Config.snapshot = orig_snapshot
        conf._override.__init__ = orig_init
        conf._override.__enter__ = orig_enter
        conf._override.__exit__ = orig_exit
        conf.Option.__set__ = orig_opt_set
        config.RAY_CONFIG.pop("__patch02_probe__", None)

    return {
        "patch_id": "PATCH-02",
        "target": "pyphi/conf.py:177,276,307-320",
        "issue_id": "PYPHI-PCCA-02",
        "summary": "Deep-copy Config.snapshot(), capture in _override.__enter__(), and skip no-op Option.__set__()",
        "passed": passed,
        "detail": detail,
    }


def run_patch_03_cache_decorator() -> Dict[str, Any]:
    """PATCH-03: Avoid mutable default dict in cache() and use sentinel in maxmem branch."""
    orig_cache = pyphi_cache.cache

    def patched_cache(cache=None, maxmem=config.MAXIMUM_CACHE_MEMORY_PERCENTAGE, typed=False):
        if cache is None:
            cache = {}
        sentinel = object()
        make_key = pyphi_cache._make_key

        def decorating_function(user_function, hits=0, misses=0):
            full = False
            cache_get = cache.get

            def wrapper(*args, **kwds):
                nonlocal hits, misses, full
                key = make_key(args, kwds, typed)
                result = cache_get(key, sentinel)
                if result is not sentinel:
                    hits += 1
                    return result
                result = user_function(*args, **kwds)
                if not maxmem or not full:
                    cache[key] = result
                    if maxmem:
                        full = pyphi_cache.cache_utils.memory_full()
                misses += 1
                return result

            def cache_info():
                return pyphi_cache._CacheInfo(hits, misses, len(cache))

            def cache_clear():
                nonlocal hits, misses, full
                cache.clear()
                hits = misses = 0
                full = False

            wrapper.cache_info = cache_info
            wrapper.cache_clear = cache_clear
            return pyphi_cache.update_wrapper(wrapper, user_function)

        return decorating_function

    pyphi_cache.cache = patched_cache
    try:
        @pyphi_cache.cache()
        def fn_a(x):
            return ("A", x)

        @pyphi_cache.cache()
        def fn_b(x):
            return ("B", x)

        ra = fn_a(7)
        rb = fn_b(7)
        no_collision = (ra == ("A", 7)) and (rb == ("B", 7))

        @pyphi_cache.cache(maxmem=50)
        def fn_none(x):
            return None

        fn_none(1)
        fn_none(1)
        fn_none(1)
        ci = fn_none.cache_info()
        caches_none = (ci.hits == 2 and ci.misses == 1)

        passed = no_collision and caches_none
        detail = {
            "no_cross_function_collision": no_collision,
            "none_cache_info": list(ci),
        }
    finally:
        pyphi_cache.cache = orig_cache

    return {
        "patch_id": "PATCH-03",
        "target": "pyphi/cache/__init__.py:21,61-74",
        "issue_id": "PYPHI-PCCA-03",
        "summary": "Replace mutable default cache={} with cache=None and use sentinel in maxmem branch",
        "passed": passed,
        "detail": detail,
    }


def run_patch_04_jsonify_numpy_and_null() -> Dict[str, Any]:
    """PATCH-04: Support all NumPy scalars and guard missing _ties in NullPhiStructure."""
    orig_jsonify = jsonify.jsonify
    orig_loadable = jsonify._loadable_models
    orig_null_sia_to_json = pyphi.new_big_phi.NullSystemIrreducibilityAnalysis.to_json

    def patched_jsonify(obj):
        if isinstance(obj, np.bool_):
            return bool(obj)
        if isinstance(obj, np.integer):
            return int(obj)
        if isinstance(obj, np.floating):
            return float(obj)
        return orig_jsonify(obj)

    def patched_loadable():
        m = orig_loadable()
        m["NullPhiStructure"] = NullPhiStructure
        m["NullSystemIrreducibilityAnalysis"] = pyphi.new_big_phi.NullSystemIrreducibilityAnalysis
        return m

    def patched_null_sia_to_json(self):
        d = copy.copy(self.__dict__)
        d.pop("_ties", None)
        return d

    jsonify.jsonify = patched_jsonify
    jsonify._loadable_models = patched_loadable
    pyphi.new_big_phi.NullSystemIrreducibilityAnalysis.to_json = patched_null_sia_to_json
    try:
        scalars_ok = True
        for val in (np.bool_(True), np.float32(0.25), np.int8(5)):
            s = jsonify.dumps({"v": val})
            loaded = jsonify.loads(s)
            if loaded["v"] != val.item():
                scalars_ok = False

        nps = NullPhiStructure()
        s_nps = jsonify.dumps(nps)
        null_dumps_ok = "NullPhiStructure" in s_nps

        passed = scalars_ok and null_dumps_ok
        detail = {
            "numpy_scalars_ok": scalars_ok,
            "null_phi_structure_dumps_ok": null_dumps_ok,
        }
    finally:
        jsonify.jsonify = orig_jsonify
        jsonify._loadable_models = orig_loadable
        pyphi.new_big_phi.NullSystemIrreducibilityAnalysis.to_json = orig_null_sia_to_json

    return {
        "patch_id": "PATCH-04",
        "target": "pyphi/jsonify.py:55-97,139-143",
        "issue_id": "PYPHI-PCCA-04",
        "summary": "Convert np.bool_/np.integer/np.floating in jsonify() and guard _ties in NullSystemIrreducibilityAnalysis.to_json()",
        "passed": passed,
        "detail": detail,
    }


def run_patch_05_validate_nan_tpm() -> Dict[str, Any]:
    """PATCH-05: Reject NaN/Inf probabilities in ExplicitTPM.validate()."""
    orig_validate = pyphi_tpm.ExplicitTPM.validate

    def patched_validate(self, check_independence=None):
        if not np.all(np.isfinite(self._tpm)):
            raise ValueError("Invalid TPM: probabilities must be finite (no NaN or Inf).")
        return orig_validate(self, check_independence=check_independence)

    pyphi_tpm.ExplicitTPM.validate = patched_validate
    try:
        tpm_nan = np.full((4, 2), 0.5, dtype=float)
        tpm_nan[0, 0] = np.nan
        raised_nan = False
        try:
            pyphi.Network(tpm_nan, cm=np.ones((2, 2), dtype=int))
        except ValueError:
            raised_nan = True

        net_ok = pyphi.Network(np.full((4, 2), 0.5, dtype=float))
        valid_ok = net_ok.size == 2

        passed = raised_nan and valid_ok
        detail = {"nan_rejected": raised_nan, "valid_tpm_accepted": valid_ok}
    finally:
        pyphi_tpm.ExplicitTPM.validate = orig_validate

    return {
        "patch_id": "PATCH-05",
        "target": "pyphi/tpm.py:ExplicitTPM.validate",
        "issue_id": "PYPHI-PCCA-05",
        "summary": "Reject NaN/Inf probabilities in ExplicitTPM.validate()",
        "passed": passed,
        "detail": detail,
    }


def run_patch_06_repertoire_distance_fallback() -> Dict[str, Any]:
    """PATCH-06: Add 2-argument fallback func(r1, r2) in repertoire_distance() for KLD/L1."""
    orig_rd = dist_metrics.repertoire_distance

    def patched_rd(r1, r2, direction=None, measure=None, **kwargs):
        func_key = config.REPERTOIRE_DISTANCE if measure is None else measure
        func = dist_metrics.measures[func_key]
        try:
            return func(r1, r2, direction=direction, **kwargs)
        except TypeError:
            try:
                return func(r1, r2, **kwargs)
            except TypeError:
                try:
                    return func(r1, r2, direction=direction)
                except TypeError:
                    return func(r1, r2)

    dist_metrics.repertoire_distance = patched_rd
    orig_sub_rd = pyphi.subsystem._repertoire_distance
    pyphi.subsystem._repertoire_distance = patched_rd
    prev_dist = config.REPERTOIRE_DISTANCE
    try:
        net = _make_xor_ring(3, 0.05)
        sub = pyphi.Subsystem(net, (0, 1, 0))
        config.REPERTOIRE_DISTANCE = "KLD"
        m = sub.find_mice(Direction.CAUSE, (0, 1))
        passed = float(m.phi) >= 0.0
        detail = {"kld_find_mice_phi": float(m.phi)}
    finally:
        config.REPERTOIRE_DISTANCE = prev_dist
        dist_metrics.repertoire_distance = orig_rd
        pyphi.subsystem._repertoire_distance = orig_sub_rd

    return {
        "patch_id": "PATCH-06",
        "target": "pyphi/metrics/distribution.py:731-739",
        "issue_id": "PYPHI-PCCA-06",
        "summary": "Add 2-arg func(r1, r2) fallback in repertoire_distance() so KLD/L1 work in find_mice()",
        "passed": passed,
        "detail": detail,
    }


ALL_PATCHES: List[Callable[[], Dict[str, Any]]] = [
    run_patch_01_actual_state_probability,
    run_patch_02_conf_override,
    run_patch_03_cache_decorator,
    run_patch_04_jsonify_numpy_and_null,
    run_patch_05_validate_nan_tpm,
    run_patch_06_repertoire_distance_fallback,
]


def run_all_patches() -> List[Dict[str, Any]]:
    return [fn() for fn in ALL_PATCHES]
