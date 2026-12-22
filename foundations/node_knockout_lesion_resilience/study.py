"""Verify and summarize the Wave 97 node-knockout lesion resilience study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    archs = d["architectures"]
    by_key = {(a["arch"], a["eps"]): a for a in archs}
    return {
        "n_configs": len(archs),
        "lvrs_tm": {f"{a['arch']}@{a['eps']}": a["lesion_vulnerability_ratio"]["LVR_TM"] for a in archs},
        "hub_xor_algo_tm_clamp0": by_key[("shared_mediator_hub_xor", 0.05)]["lesions"][0]["clamp_0"]["mass_TRUE_MACRO"],
        "hub_xor_algo_tm_clamp1": by_key[("shared_mediator_hub_xor", 0.05)]["lesions"][0]["clamp_1"]["mass_TRUE_MACRO"],
        "hierarchy_exec_phi_asymmetry": by_key[("hierarchy_and_n5", 0.05)]["lesions"][0]["polarity_asymmetry"]["abs_diff_E_Phi"],
        "bg_probe_errors": d["background_conditioning_probe"]["n_analyze_bg_errors"],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
