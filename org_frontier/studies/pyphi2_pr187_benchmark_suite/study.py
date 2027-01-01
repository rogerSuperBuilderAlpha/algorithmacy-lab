#!/usr/bin/env python3
"""Round 44 Track 3: Reproducible Benchmark Suite comparing:
  - main (bffcf18ea, /tmp/venv-pyphi2)
  - PR #187 unpatched (404a74b81, /tmp/venv-pyphi-pr187)
  - PR #187 + PW-16 (404a74b81 + 0001-PW16-gate-exact-phi-in-minimum-ties-pr187.patch)
across representative workloads (each timed in a clean subprocess with peak RSS MB).
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

WORKER = Path(__file__).parent / "_bench_worker.py"

WORKLOADS = [
    "mc_asym_n5",
    "mc_asym_n6",
    "mc_asym_n7",
    "mc_asym_n8",
    "mc_sym_n6",
    "mc_sym_n8",
    "analyze_n4",
    "analyze_n5",
    "ub_n14",
    "ub_n16",
    "ub_n20",
    "ub_n24",
    "macro_n4",
    "macro_n6",
    "actual_n4",
]


def run_one(py_bin: str, workload: str, extra_env: dict[str, str] | None = None, timeout: float = 45.0) -> dict[str, Any]:
    env = os.environ.copy()
    env["PYPHI_WELCOME_OFF"] = "1"
    if extra_env:
        env.update(extra_env)
    try:
        proc = subprocess.run(
            [py_bin, str(WORKER), workload],
            env=env,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
        if proc.returncode != 0:
            err_tail = (proc.stderr or proc.stdout or "").strip().splitlines()[-1:]
            return {"status": "error", "reason": err_tail[0] if err_tail else f"rc={proc.returncode}"}
        return json.loads(proc.stdout.strip().splitlines()[-1])
    except subprocess.TimeoutExpired:
        return {"status": "timeout", "reason": f">{timeout}s"}


def main() -> None:
    t0 = time.perf_counter()
    targets = [
        ("main", "/tmp/venv-pyphi2/bin/python", None),
        ("pr187", "/tmp/venv-pyphi-pr187/bin/python", None),
        ("pr187_pw16", "/tmp/venv-pyphi-pr187/bin/python", {"PYTHONPATH": "/tmp/pyphi-pr187-pw16"}),
    ]
    # Note: if /tmp/pyphi-pr187-pw16 is missing (e.g. clean box), skip pw16 gracefully
    if not Path("/tmp/pyphi-pr187-pw16").is_dir():
        targets = targets[:2]

    rows = []
    for wl in WORKLOADS:
        entry: dict[str, Any] = {"workload": wl}
        for label, py_bin, env in targets:
            if not Path(py_bin).is_file():
                entry[label] = {"status": "missing_venv"}
                continue
            # Skip main on ub_n* (main has no FactoredTPM/UPPER_BOUND)
            if label == "main" and wl.startswith("ub_"):
                entry[label] = {"status": "unsupported", "reason": "no FactoredTPM/UPPER_BOUND on main"}
                continue
            entry[label] = run_one(py_bin, wl, extra_env=env, timeout=35.0)
        # Compute speedup & parity diffs
        m = entry.get("main", {})
        p = entry.get("pr187", {})
        pw = entry.get("pr187_pw16", {})
        if m.get("status") == "ok" and p.get("status") == "ok":
            entry["speedup_pr187_vs_main"] = round(m["time_s"] / max(1e-6, p["time_s"]), 2)
            entry["phi_diff_pr187_vs_main"] = round(abs(m["phi"] - p["phi"]), 12)
        if p.get("status") == "ok" and pw.get("status") == "ok":
            entry["speedup_pw16_vs_pr187"] = round(p["time_s"] / max(1e-6, pw["time_s"]), 2)
            entry["phi_diff_pw16_vs_pr187"] = round(abs(p["phi"] - pw["phi"]), 12)
        rows.append(entry)
        m_s = f"{m['time_s']:.3f}s" if m.get("status") == "ok" else m.get("status", "n/a")
        p_s = f"{p['time_s']:.3f}s" if p.get("status") == "ok" else p.get("status", "n/a")
        pw_s = f"{pw['time_s']:.3f}s" if pw.get("status") == "ok" else pw.get("status", "n/a")
        sp1 = f"{entry['speedup_pr187_vs_main']}x" if "speedup_pr187_vs_main" in entry else "-"
        sp2 = f"{entry['speedup_pw16_vs_pr187']}x" if "speedup_pw16_vs_pr187" in entry else "-"
        print(f"  [{wl:12s}] main={m_s:9s} pr187={p_s:9s} pw16={pw_s:9s} | 187/main={sp1:7s} pw16/187={sp2:7s}", flush=True)

    out = {
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "rows": rows,
    }
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "results" / "summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"TRACK 3 DONE elapsed_s={out['elapsed_s']}")


if __name__ == "__main__":
    main()
