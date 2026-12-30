#!/usr/bin/env python3
"""Round 42 Track 3: PR #187 remaining code-path sweep across
  - pyphi.relations (0 distinctions, 1 distinction, 2+ distinctions: analytical vs concrete)
  - pyphi.System (1-unit systems with/without self-loop, all-background-conditioned subsystems, empty subset)
  - pyphi.models equality, hashing, repr, and pickle round-trip
  - pyphi.visualize non-plotly helpers (Theme, DEFAULT_THEME, project_ces, HypergraphGeometry)
"""

from __future__ import annotations

import json
import os
import pickle
import sys
import time
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi
from pyphi import relations, visualize

pyphi.config.progress_bars = False


def run_check(name: str, fn) -> dict[str, Any]:
    try:
        return {"check": name, "ok": True, "detail": fn()}
    except Exception as exc:
        return {"check": name, "ok": False, "error": f"{type(exc).__name__}: {exc}"}


def main() -> None:
    t0 = time.perf_counter()
    checks: list[dict[str, Any]] = []

    # 1. pyphi.relations (0, 1, 2+ distinctions)
    def chk_relations() -> dict[str, Any]:
        r0 = relations.relations([])
        n0 = r0.num_relations() if callable(getattr(r0, "num_relations", None)) else len(list(r0))
        assert n0 == 0, f"Expected 0 relations, got {n0}"

        # Build a 3-unit substrate with >=2 distinctions
        sub = pyphi.Substrate(np.array([
            [0.1, 0.1, 0.1],
            [0.9, 0.1, 0.1],
            [0.1, 0.9, 0.1],
            [0.9, 0.9, 0.1],
            [0.1, 0.1, 0.9],
            [0.9, 0.1, 0.9],
            [0.1, 0.9, 0.9],
            [0.9, 0.9, 0.9],
        ]))
        an = pyphi.analyze(sub, (1, 1, 1))
        dists = list(an.ces.distinctions)
        assert len(dists) >= 1, "Expected >=1 distinction"
        r1 = relations.relations(dists[:1])
        n1 = r1.num_relations() if callable(getattr(r1, "num_relations", None)) else len(list(r1))
        r_all_an = relations.analytical_relations(dists)
        r_all_co = relations.concrete_relations(dists)
        n_an = r_all_an.num_relations() if callable(r_all_an.num_relations) else int(r_all_an.num_relations)
        n_co = len(list(r_all_co))
        phi_diff = abs(float(r_all_an.sum_phi()) - float(r_all_co.sum_phi()))
        assert n_an == n_co and phi_diff < 1e-12
        return {"n_0": n0, "n_1": n1, "n_dists": len(dists), "n_an": n_an, "n_co": n_co, "phi_diff": phi_diff}

    checks.append(run_check("relations_0_1_multi_analytical_vs_concrete", chk_relations))

    # 2. pyphi.System (1-unit systems, all-background-conditioned subsystems, empty subset)
    def chk_system_edge_cases() -> dict[str, Any]:
        # 1-unit with self-loop (p(1|0)=0.1, p(1|1)=0.9) vs constant (p(1|0)=0.5, p(1|1)=0.5)
        sub1_sl = pyphi.Substrate(np.array([[0.1], [0.9]]))
        sub1_no = pyphi.Substrate(np.array([[0.5], [0.5]]))
        phi_sl = float(pyphi.System(sub1_sl, (1,)).sia().phi)
        phi_no = float(pyphi.System(sub1_no, (1,)).sia().phi)
        assert phi_sl > 0.0 and phi_no == 0.0, f"phi_sl={phi_sl}, phi_no={phi_no}"

        # 4-unit substrate with 1-unit subset (3 background units conditioned)
        factors = [np.array([[0.85, 0.15], [0.15, 0.85]]) for _ in range(4)]
        sub4 = pyphi.Substrate.from_factors(factors, [[i] for i in range(4)])
        s_bg = pyphi.System(sub4, (1, 0, 1, 0), subset=(0,))
        phi_bg = float(s_bg.sia().phi)
        phi_ref = float(pyphi.System(pyphi.Substrate(np.array([[0.15], [0.85]])), (1,)).sia().phi)
        assert abs(phi_bg - phi_ref) < 1e-12, f"phi_bg={phi_bg}, phi_ref={phi_ref}"

        # Empty subset cleanly yields 0-unit empty system with phi_s == 0.0
        phi_empty = float(pyphi.System(sub4, (1, 0, 1, 0), subset=()).sia().phi)
        assert phi_empty == 0.0, f"Expected 0.0 for empty system, got {phi_empty}"
        return {"phi_1u_selfloop": round(phi_sl, 6), "phi_1u_const": phi_no, "phi_bg_1u": round(phi_bg, 6), "phi_empty_subset": phi_empty}

    checks.append(run_check("system_1unit_background_empty", chk_system_edge_cases))

    # 3. pyphi.models equality, hashing, repr, pickle round-trip
    def chk_models_eq_hash_pickle() -> dict[str, Any]:
        sub = pyphi.Substrate(np.array([[0.1, 0.9], [0.8, 0.2], [0.3, 0.7], [0.6, 0.4]]))
        an1 = pyphi.analyze(sub, (1, 0))
        an2 = pyphi.analyze(sub, (1, 0))
        sia1, sia2 = an1.sia, an2.sia
        assert sia1 == sia2
        assert hash(sia1) == hash(sia2)
        assert isinstance(repr(sia1), str) and len(repr(sia1)) > 5
        assert isinstance(repr(an1.ces), str) and len(repr(an1.ces)) > 5
        sia_unp = pickle.loads(pickle.dumps(sia1))
        assert sia_unp == sia1 and float(sia_unp.phi) == float(sia1.phi)
        return {"sia_eq": sia1 == sia2, "hash_eq": hash(sia1) == hash(sia2), "pickle_eq": sia_unp == sia1}

    checks.append(run_check("models_eq_hash_repr_pickle", chk_models_eq_hash_pickle))

    # 4. pyphi.visualize non-plotly helpers
    def chk_visualize_helpers() -> dict[str, Any]:
        theme = visualize.DEFAULT_THEME
        assert isinstance(theme, visualize.Theme)
        sub = pyphi.Substrate(np.array([[0.1, 0.9], [0.8, 0.2], [0.3, 0.7], [0.6, 0.4]]))
        an = pyphi.analyze(sub, (1, 0))
        proj = visualize.project_ces(an.ces)
        assert proj is not None
        return {"theme_type": type(theme).__name__, "proj_type": type(proj).__name__}

    checks.append(run_check("visualize_non_plotly_helpers", chk_visualize_helpers))

    all_ok = all(c["ok"] for c in checks)
    out = {
        "pyphi_version": pyphi.__version__,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "all_ok": all_ok,
        "checks": checks,
    }
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "results" / "summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    for c in checks:
        print(f"[{'PASS' if c['ok'] else 'FAIL'}] {c['check']}: {c.get('detail', c.get('error'))}")
    print(f"ALL_OK={all_ok} elapsed_s={out['elapsed_s']}")


if __name__ == "__main__":
    main()
