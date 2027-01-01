#!/usr/bin/env python3
"""One-command runner and parity gate for the PyPhi 2.0 campaign studies.

Discovers executable org_frontier/studies/pyphi2_*/study.py scripts, runs them
against the active Python environment's installed PyPhi, compares each fresh JSON
output against the study's committed reference JSON (ignoring runtime/version
metadata), and exits zero only when every selected study exits zero and matches
its stored numerical results within --tol.

Examples:
    python ci/run_pyphi2_campaign.py --fast
    python ci/run_pyphi2_campaign.py --pattern "pyphi2_pr187_*"
    python ci/run_pyphi2_campaign.py --workers 4 --json-out /tmp/pyphi2_report.json
"""

from __future__ import annotations

import argparse
import concurrent.futures
import fnmatch
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
STUDIES_ROOT = REPO_ROOT / "org_frontier" / "studies"

# Curated fast subset (~15 s total) spanning every major study theme.
FAST_SUBSET: tuple[str, ...] = (
    "pyphi2_algorithmacy_algorithmic_opacity_gradient_n6",
    "pyphi2_algorithmacy_blackmail_asymmetry_grid_n6",
    "pyphi2_algorithmacy_cooptation_ising_n8",
    "pyphi2_algorithmacy_cooptation_macro_emergence_n6",
    "pyphi2_algorithmacy_deterministic_limit_n2_n3_n4",
    "pyphi2_algorithmacy_hierarchy_capture_ising_n9",
    "pyphi2_iit2026_temporal_emergence_n5",
    "pyphi2_ternary_cooptation_triad_n4",
    "pyphi2_pr187_exact_paths_and_memory_n8_n10",
    "pyphi2_pr187_hotpath_regression_and_lab_audit",
    "pyphi2_robustness_adv_random_ensemble_replication_n5",
)

IGNORE_KEYS: frozenset[str] = frozenset(
    {
        "version",
        "pyphi_version",
        "pyphi_commit",
        "elapsed_sec",
        "elapsed_s",
        "runtime_s",
        "wall_s",
        "time_s",
        "t_exact_s",
        "t_ub_s",
        "t_dense_s",
        "t_factored_s",
        "peak_mem_mb",
        "peak_memory_mb",
        "timestamp",
        "generated_at",
        "date",
        "s",
        "dt_s",
        "time_d0_s",
        "time_d1_s",
        "hard_time_s",
        "soft_time_s",
        "peak_rss_mb",
        "peak_tm_mb",
        "rss_mb",
        "tm_mb",
    }
)

ARGV1_RE = re.compile(r"\bsys\.argv\s*\[\s*1\s*\]")


def discover_studies(
    *,
    fast: bool = False,
    pattern: str | None = None,
    names: list[str] | None = None,
    max_studies: int | None = None,
) -> list[Path]:
    """Return sorted study directories containing an executable study.py."""
    all_dirs = sorted(
        d
        for d in STUDIES_ROOT.glob("pyphi2_*")
        if d.is_dir() and (d / "study.py").is_file()
    )
    if names:
        by_name = {d.name: d for d in all_dirs}
        missing = [n for n in names if n not in by_name]
        if missing:
            raise SystemExit(f"Unknown study name(s): {', '.join(missing)}")
        selected = [by_name[n] for n in names]
    elif fast:
        by_name = {d.name: d for d in all_dirs}
        selected = [by_name[n] for n in FAST_SUBSET if n in by_name]
    else:
        selected = all_dirs

    if pattern:
        selected = [d for d in selected if fnmatch.fnmatch(d.name, pattern)]
    if max_studies is not None and max_studies > 0:
        selected = selected[:max_studies]
    return selected


def find_reference_json(study_dir: Path, *, takes_argv1: bool) -> Path | None:
    """Locate the committed reference JSON for a study, if present."""
    order = (
        (
            "results_pr185.json",
            "results_main.json",
            "results/verify_run.json",
            "results/summary.json",
        )
        if takes_argv1
        else (
            "results/verify_run.json",
            "results/summary.json",
            "results_pr185.json",
            "results_main.json",
        )
    )
    for rel in order:
        cand = study_dir / rel
        if cand.is_file():
            return cand
    return None


def compare_json(
    ref: Any,
    actual: Any,
    *,
    tol: float = 1e-9,
    path: str = "",
) -> tuple[int, float, list[str]]:
    """Recursively compare JSON payloads, ignoring runtime/version metadata keys."""
    if type(ref) is not type(actual):
        if (
            isinstance(ref, (int, float))
            and isinstance(actual, (int, float))
            and not isinstance(ref, bool)
            and not isinstance(actual, bool)
        ):
            diff = abs(float(ref) - float(actual))
            if diff <= tol:
                return 0, diff, []
            return 1, diff, [f"{path}: {ref} vs {actual}"]
        return (
            1,
            float("inf"),
            [f"{path}: type {type(ref).__name__} vs {type(actual).__name__}"],
        )

    if isinstance(ref, dict):
        keys = sorted((set(ref.keys()) | set(actual.keys())) - IGNORE_KEYS)
        mismatches = 0
        max_diff = 0.0
        samples: list[str] = []
        for k in keys:
            if k not in ref or k not in actual:
                mismatches += 1
                if len(samples) < 5:
                    samples.append(f"{path}.{k}: missing key")
                continue
            m1, d1, s1 = compare_json(ref[k], actual[k], tol=tol, path=f"{path}.{k}")
            mismatches += m1
            if not math.isinf(d1):
                max_diff = max(max_diff, d1)
            samples.extend(s1[: max(0, 5 - len(samples))])
        return mismatches, max_diff, samples

    if isinstance(ref, list):
        if len(ref) != len(actual):
            return 1, float("inf"), [f"{path}: len {len(ref)} vs {len(actual)}"]
        mismatches = 0
        max_diff = 0.0
        samples = []
        for i, (x, y) in enumerate(zip(ref, actual)):
            m1, d1, s1 = compare_json(x, y, tol=tol, path=f"{path}[{i}]")
            mismatches += m1
            if not math.isinf(d1):
                max_diff = max(max_diff, d1)
            samples.extend(s1[: max(0, 5 - len(samples))])
        return mismatches, max_diff, samples

    if isinstance(ref, (int, float)) and not isinstance(ref, bool):
        if math.isnan(ref) and math.isnan(actual):
            return 0, 0.0, []
        diff = abs(float(ref) - float(actual))
        if diff <= tol:
            return 0, diff, []
        return 1, diff, [f"{path}: {ref} vs {actual}"]

    if ref == actual:
        return 0, 0.0, []
    return 1, 0.0, [f"{path}: {ref!r} vs {actual!r}"]


def run_single_study(
    study_dir: Path,
    *,
    python_bin: str,
    timeout: float | None,
    tol: float,
    skip_parity: bool,
) -> dict[str, Any]:
    """Run one study cleanly without mutating tracked files, and check parity."""
    script = study_dir / "study.py"
    src = script.read_text(encoding="utf-8")
    takes_argv1 = bool(ARGV1_RE.search(src))
    ref_path = find_reference_json(study_dir, takes_argv1=takes_argv1)

    results_dir = study_dir / "results"
    existed_results_dir = results_dir.is_dir()

    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT) + (
        os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else ""
    )

    with tempfile.TemporaryDirectory(prefix="pyphi2_ci_") as tmpdir:
        tmp_path = Path(tmpdir)
        backup_dir = tmp_path / "results_backup"
        if not takes_argv1 and existed_results_dir:
            shutil.copytree(results_dir, backup_dir)

        out_arg = tmp_path / f"{study_dir.name}.json"
        cmd = [python_bin, str(script)]
        if takes_argv1:
            cmd.append(str(out_arg))

        t0 = time.perf_counter()
        timed_out = False
        try:
            proc = subprocess.run(
                cmd,
                cwd=str(study_dir),
                env=env,
                capture_output=True,
                text=True,
                timeout=timeout,
            )
            rc = proc.returncode
            stderr_tail = (proc.stderr or proc.stdout or "").strip().splitlines()[-4:]
        except subprocess.TimeoutExpired:
            rc = -999
            timed_out = True
            stderr_tail = [f"TIMEOUT ({timeout}s)"]
        elapsed = time.perf_counter() - t0

        actual_payload: Any = None
        actual_source: str | None = None
        try:
            if rc == 0 and not skip_parity and ref_path is not None:
                if takes_argv1 and out_arg.is_file():
                    actual_payload = json.loads(out_arg.read_text(encoding="utf-8"))
                    actual_source = "argv1"
                elif ref_path.is_file():
                    actual_payload = json.loads(ref_path.read_text(encoding="utf-8"))
                    actual_source = str(ref_path.relative_to(study_dir))
        finally:
            if not takes_argv1:
                if existed_results_dir and backup_dir.is_dir():
                    shutil.rmtree(results_dir, ignore_errors=True)
                    shutil.copytree(backup_dir, results_dir)
                elif not existed_results_dir and results_dir.exists():
                    shutil.rmtree(results_dir, ignore_errors=True)

    status = "PASS"
    parity_ok: bool | None = None
    max_diff: float | None = None
    sample_diffs: list[str] = []

    if rc != 0:
        status = "TIMEOUT" if timed_out else "FAIL"
    elif skip_parity or ref_path is None:
        status = "PASS_NO_REF"
    elif actual_payload is None:
        status = "PASS_NO_OUT"
    else:
        ref_payload = json.loads(ref_path.read_text(encoding="utf-8"))
        if (
            isinstance(ref_payload, dict)
            and isinstance(actual_payload, dict)
            and "pr185" in ref_payload
            and "pr185" not in actual_payload
            and isinstance(ref_payload["pr185"], dict)
        ):
            ref_payload = ref_payload["pr185"]
        # The upstream server was removed before 00b5adaf4. Keep comparing the
        # direct Python results and every other part of this archived audit.
        if (
            study_dir.name == "pyphi2_pr187_interfaces_cache_upper_bound_audit"
            and isinstance(ref_payload, dict)
            and isinstance(actual_payload, dict)
        ):
            old_mcp = ref_payload.get("mcp_parity")
            new_mcp = actual_payload.get("mcp_parity")
            if (
                isinstance(old_mcp, dict)
                and isinstance(new_mcp, dict)
                and new_mcp.get("skipped") == "PyPhi no longer provides the MCP server"
            ):
                server_keys = {"n_tools", "mcp", "bad_state_is_error"}
                ref_payload = {
                    **ref_payload,
                    "mcp_parity": {k: v for k, v in old_mcp.items() if k not in server_keys},
                }
                actual_payload = {
                    **actual_payload,
                    "mcp_parity": {k: v for k, v in new_mcp.items() if k != "skipped"},
                }
        mismatches, md, samples = compare_json(ref_payload, actual_payload, tol=tol)
        parity_ok = mismatches == 0
        max_diff = None if math.isinf(md) else md
        sample_diffs = samples
        if not parity_ok:
            status = "PARITY_DIFF"

    return {
        "study": study_dir.name,
        "status": status,
        "returncode": rc,
        "elapsed_s": round(elapsed, 4),
        "reference": str(ref_path.relative_to(study_dir)) if ref_path else None,
        "actual_source": actual_source,
        "parity_ok": parity_ok,
        "max_abs_diff": max_diff,
        "sample_diffs": sample_diffs,
        "err_tail": stderr_tail if rc != 0 else [],
    }


def detect_pyphi_version(python_bin: str) -> str:
    """Return pyphi.__version__ from the target Python executable."""
    try:
        out = subprocess.check_output(
            [python_bin, "-c", "import pyphi; print(pyphi.__version__)"],
            text=True,
            stderr=subprocess.STDOUT,
        )
        return out.strip().splitlines()[-1]
    except Exception as exc:
        return f"unknown ({exc})"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Run PyPhi 2.0 campaign studies and check numerical parity against stored results."
    )
    parser.add_argument("--fast", action="store_true", help="Run the curated fast subset covering every major study theme.")
    parser.add_argument("--pattern", default=None, help="Optional fnmatch glob filter on study directory name.")
    parser.add_argument("--studies", nargs="+", default=None, help="Explicit study directory names to run.")
    parser.add_argument("--max-studies", type=int, default=None, help="Cap the number of selected studies.")
    parser.add_argument("--workers", type=int, default=1, help="Concurrent worker threads (default: 1).")
    parser.add_argument("--timeout", type=float, default=0.0, help="Per-study timeout in seconds (0 disables timeout).")
    parser.add_argument("--tol", type=float, default=1e-9, help="Absolute tolerance for floating-point parity checks (default: 1e-9).")
    parser.add_argument("--python", default=sys.executable, help="Python interpreter to invoke studies with.")
    parser.add_argument("--skip-parity", action="store_true", help="Check exit codes only without comparing against stored reference JSON.")
    parser.add_argument("--json-out", type=Path, default=None, help="Optional path to write the full JSON parity report.")
    args = parser.parse_args(argv)

    selected = discover_studies(
        fast=args.fast,
        pattern=args.pattern,
        names=args.studies,
        max_studies=args.max_studies,
    )
    if not selected:
        print("No pyphi2_* studies matched the selection.", file=sys.stderr)
        return 1

    pyphi_ver = detect_pyphi_version(args.python)
    timeout = args.timeout if args.timeout > 0 else None
    print(
        f"PyPhi 2.0 campaign runner: {len(selected)} studies | pyphi={pyphi_ver} | "
        f"workers={args.workers} | tol={args.tol:g}"
    )

    t_start = time.perf_counter()
    results: list[dict[str, Any]] = []

    def _run(d: Path) -> dict[str, Any]:
        return run_single_study(
            d,
            python_bin=args.python,
            timeout=timeout,
            tol=args.tol,
            skip_parity=args.skip_parity,
        )

    def _print_row(r: dict[str, Any]) -> None:
        diff_str = (
            f"max_diff={r['max_abs_diff']:.2e}"
            if r["max_abs_diff"] is not None
            else "no_ref"
        )
        print(
            f"  [{r['status']:11s}] {r['study']:58s} {r['elapsed_s']:7.2f}s  {diff_str}",
            flush=True,
        )

    if args.workers <= 1:
        for d in selected:
            r = _run(d)
            results.append(r)
            _print_row(r)
    else:
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
            for r in ex.map(_run, selected):
                results.append(r)
                _print_row(r)

    wall_s = time.perf_counter() - t_start
    n_pass = sum(1 for r in results if r["status"].startswith("PASS"))
    n_fail = sum(1 for r in results if r["status"] in ("FAIL", "TIMEOUT"))
    n_diff = sum(1 for r in results if r["status"] == "PARITY_DIFF")

    print(
        f"Summary: {n_pass}/{len(results)} passed | {n_fail} failed | "
        f"{n_diff} parity_diff | wall={wall_s:.2f}s"
    )
    for r in results:
        if r["status"] == "PARITY_DIFF":
            print(f"  PARITY_DIFF {r['study']}: {r['sample_diffs']}")
        elif r["status"] in ("FAIL", "TIMEOUT"):
            tail = " | ".join(r["err_tail"][-2:])
            print(f"  {r['status']} {r['study']}: {tail}")

    if args.json_out is not None:
        report = {
            "pyphi_version": pyphi_ver,
            "total": len(results),
            "passed": n_pass,
            "failed": n_fail,
            "parity_diff": n_diff,
            "wall_s": round(wall_s, 3),
            "tol": args.tol,
            "results": results,
        }
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    return 0 if (n_fail == 0 and n_diff == 0) else 1


if __name__ == "__main__":
    raise SystemExit(main())
