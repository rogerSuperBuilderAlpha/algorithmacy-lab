"""PyPhi 2.0 Study 21: Micro-to-macro coarse-graining emergence across cooptation regimes (n=6 micro -> n=3 macro)."""
from __future__ import annotations

import json
import sys
import time
import tracemalloc
import numpy as np
import pyphi

REGIMES = ["threat_and", "blackmail_asym", "inspiration_or", "reason_parity"]
NOISE_LEVELS = [0.05, 0.12, 0.22]
FORMALISMS = ["IIT_4_0_2023", "IIT_4_0_2026"]

# 3 macro units: (0,1), (2,3), (4,5); binary state grouping: ((0,), (1, 2)) (OR/threshold>=1) vs ((0, 1), (2,)) (AND/threshold==2)
GROUPINGS = {
    "or_macro": (1, 2),   # >=1 constituent ON -> macro 1
    "and_macro": (2,),    # both constituents ON -> macro 1
}

def build_block_cooptation_tpm(regime: str, eps: float) -> np.ndarray:
    """6-unit substrate organized as 3 two-unit blocks (0,1), (2,3), (4,5) coupled in a ring."""
    n = 6
    tpm = np.zeros((1 << n, n), dtype=float)
    for s in range(1 << n):
        b = [(s >> u) & 1 for u in range(n)]
        # Block summaries (majority/OR of each pair)
        blk = [b[0] | b[1], b[2] | b[3], b[4] | b[5]]
        for u in range(n):
            bi = u // 2
            left = blk[(bi - 1) % 3]
            right = blk[(bi + 1) % 3]
            self_blk = blk[bi]
            if regime == "threat_and":
                tgt = left & right
            elif regime == "blackmail_asym":
                tgt = left & (self_blk | right)
            elif regime == "inspiration_or":
                tgt = left | right
            elif regime == "reason_parity":
                tgt = left ^ right ^ self_blk
            else:
                raise ValueError(regime)
            eu = eps + 0.005 * u
            tpm[s, u] = (1.0 - eu) if tgt else eu
    return tpm

def main() -> None:
    out_path = sys.argv[1]
    tracemalloc.start()
    t0 = time.perf_counter()
    partition = ((0, 1), (2, 3), (4, 5))
    states = [(0, 0, 0, 0, 0, 0), (1, 0, 0, 0, 0, 0), (1, 1, 0, 0, 1, 0), (1, 0, 1, 0, 1, 0)]
    records = []

    for regime in REGIMES:
        for eps in NOISE_LEVELS:
            tpm = build_block_cooptation_tpm(regime, eps)
            sub = pyphi.Substrate(tpm)
            for form in FORMALISMS:
                preset = pyphi.iit4_2023 if form == "IIT_4_0_2023" else pyphi.iit4_2026
                with pyphi.config.override(**preset, progress_bars=False):
                    for st in states:
                        micro_phi = float(pyphi.System(sub, st).sia().phi)
                        for gname, on_counts in GROUPINGS.items():
                            m_units = tuple(
                                pyphi.macro.MacroUnit(
                                    constituents=grp,
                                    update_grain=1,
                                    mapping=pyphi.macro.coarse_grain(len(grp), on_counts),
                                )
                                for grp in partition
                            )
                            msys = pyphi.macro.MacroSystem.from_micro(sub, m_units, (st,))
                            macro_phi = float(msys.sia().phi)
                            records.append({
                                "regime": regime,
                                "eps": eps,
                                "formalism": form,
                                "grouping": gname,
                                "state": list(st),
                                "micro_phi_s": micro_phi,
                                "macro_phi_s": macro_phi,
                                "emergence_delta": macro_phi - micro_phi,
                            })

    elapsed = time.perf_counter() - t0
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    summary = {}
    for form in FORMALISMS:
        summary[form] = {}
        for regime in REGIMES:
            rows = [r for r in records if r["formalism"] == form and r["regime"] == regime and r["grouping"] == "or_macro"]
            summary[form][regime] = {
                "mean_micro_phi_s": round(float(np.mean([r["micro_phi_s"] for r in rows])), 6),
                "mean_macro_phi_s": round(float(np.mean([r["macro_phi_s"] for r in rows])), 6),
                "emergence_rate": round(float(np.mean([1.0 if r["macro_phi_s"] > r["micro_phi_s"] + 1e-12 else 0.0 for r in rows])), 4),
            }

    payload = {
        "study": "pyphi2_macro_coarse_grain_n6",
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "elapsed_s": round(elapsed, 3),
        "peak_mb": round(peak / (1024 * 1024), 3),
        "n_records": len(records),
        "summary_or_macro": summary,
        "records": records,
    }
    with open(out_path, "w") as f:
        json.dump(payload, f, indent=2)
    print(f"study21 ({payload['pyphi_version']}): {len(records)} micro/macro pairs in {payload['elapsed_s']}s, peak={payload['peak_mb']}MB")

if __name__ == "__main__":
    main()
