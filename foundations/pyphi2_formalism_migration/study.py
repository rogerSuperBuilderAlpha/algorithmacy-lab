"""Verify and summarize PyPhi 2.0 formalism invariance and noise-curve artifacts."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifacts() -> tuple[dict, dict]:
    inv = json.loads((RESULTS / "formalism_invariance.json").read_text(encoding="utf-8"))
    noise = json.loads((RESULTS / "noise_curve_big_phi.json").read_text(encoding="utf-8"))
    return inv, noise


def summarize() -> dict:
    inv, noise = load_artifacts()
    inv_rows = inv.get("rows", [])
    max_diff = max((abs(float(r.get("max_big_phi_diff", 0.0))) for r in inv_rows), default=0.0)
    noise_rows = noise.get("rows", [])
    return {
        "n_invariance_forms": len(inv_rows),
        "max_big_phi_diff": max_diff,
        "n_noise_rows": len(noise_rows),
    }


if __name__ == "__main__":
    summary = summarize()
    print(json.dumps(summary, indent=2))
