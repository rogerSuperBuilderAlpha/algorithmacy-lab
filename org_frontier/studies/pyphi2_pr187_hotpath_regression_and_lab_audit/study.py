"""PR #187 (404a74b81) Round 28 hot-path regression hunt and lab end-to-end audit."""
from __future__ import annotations

import json
import time
from pathlib import Path
import numpy as np
import pyphi
from pyphi import actual, macro, relations, substrate_generator as sg

pyphi.config.parallel = False
pyphi.config.progress_bars = False


def make_strong_asym(n: int, seed: int = 700):
    rng = np.random.default_rng(seed + n)
    w = np.zeros((n, n))
    for i in range(n):
        w[i, (i + 1) % n] = rng.uniform(0.8, 1.4)
        w[(i + 1) % n, i] = rng.uniform(0.3, 0.9)
        w[i, i] = rng.uniform(0.5, 1.0)
        w[i, (i + 2) % n] = rng.uniform(0.1, 0.5)
    return sg.build_substrate("ising", w), (1,) * n


def main() -> None:
    t0 = time.perf_counter()
    checks = {}

    for ver in ("IIT_4_0_2023", "IIT_4_0_2026"):
        sub, st = make_strong_asym(5)
        res = pyphi.analyze(sub, st, formalism=ver, parallel=False, progress=False)
        assert float(res.phi) > 0.05 and len(res.distinctions) == 31
        checks[f"analyze_n5_{ver}"] = {"phi": round(float(res.phi), 10), "n_dist": len(res.distinctions)}

    sub7, st7 = make_strong_asym(7)
    sys7 = pyphi.System(sub7, st7)
    for mode in ("EXACT", "UPPER_BOUND"):
        with pyphi.config.override(mip_search=mode):
            s = sys7.sia(formalism="IIT_4_0_2026", parallel=False, progress=False)
        assert float(s.phi) > 0.05
        checks[f"sia_n7_{mode}"] = round(float(s.phi), 10)

    sub4, st4 = make_strong_asym(4)
    tr = pyphi.Transition(sub4, (0, 1, 0, 1), (1, 0, 1, 0), (0, 1, 2, 3), (0, 1, 2, 3))
    acc = actual.account(tr, parallel=False, progress=False)
    assert len(acc) > 0
    checks["ac_account_n4"] = {"n_events": len(acc), "sum_alpha": round(sum(float(e.alpha) for e in acc), 10)}

    mres = macro.complexes(sub4, [st4], parallel=False, progress=False)
    assert len(mres.complexes) > 0
    checks["macro_n4"] = {"n_complexes": len(mres.complexes), "top_phi": round(float(mres.complexes[0].phi), 10)}

    ces4 = pyphi.System(sub4, st4).ces(parallel=False, progress=False)
    ra = relations.relations(ces4, relation_computation="ANALYTICAL")
    rc = relations.relations(ces4, relation_computation="CONCRETE")
    assert int(ra.num_relations()) == int(rc.num_relations())
    assert abs(float(ra.sum_phi()) - float(rc.sum_phi())) < 1e-9
    checks["relations_n4_parity"] = {"num": int(ra.num_relations()), "sum_phi": round(float(ra.sum_phi()), 10)}

    rsub = sg.random_substrate(8, seed=500)
    assert rsub.tpm is not None
    checks["sg_random_n8_ok"] = True

    out_path = Path(__file__).parent / "results" / "verify_run.json"
    out_path.write_text(json.dumps({"elapsed_s": round(time.perf_counter() - t0, 4), "checks": checks}, indent=2) + "\n")
    print(f"Round 28 verification OK in {time.perf_counter() - t0:.2f}s ({len(checks)} checks)")


if __name__ == "__main__":
    main()
