"""PR #187 (404a74b81) Round 31 audit: disk cache keys, MCP server parity,
mip_search under formalism=, and macro analysis with non-binary units.

Writes results/summary.json. Runs in under a minute. The MCP part runs on older
PyPhi commits when the optional pyphi[mcp] dependencies are installed. On commits
without the server, the study computes the same system's values through the Python API.
"""
from __future__ import annotations

import asyncio
import json
import os
import sys
import tempfile
import time
import warnings
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi
from pyphi import cache, macro, substrate_generator as sg

pyphi.config.progress_bars = False


def ring(n: int, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed + n)
    w = np.zeros((n, n))
    for i in range(n):
        w[i, (i + 1) % n] = rng.uniform(0.8, 1.4)
        w[(i + 1) % n, i] = rng.uniform(0.3, 0.9)
        w[i, i] = rng.uniform(0.5, 1.0)
        w[i, (i + 2) % n] = rng.uniform(0.1, 0.5)
    return w


def disk_cache_isolation() -> dict:
    sub = sg.build_substrate("ising", ring(5, 6))
    cases = [
        ("whole_11111", (1, 1, 1, 1, 1), None),
        ("sub012_bg11", (1, 1, 1, 1, 1), (0, 1, 2)),
        ("sub012_bg00", (1, 1, 1, 0, 0), (0, 1, 2)),
        ("sub012_bg01", (1, 1, 1, 0, 1), (0, 1, 2)),
        ("sub234_bg11", (1, 1, 1, 1, 1), (2, 3, 4)),
        ("sub01_bg111", (1, 1, 1, 1, 1), (0, 1)),
        ("sub01_bg100", (1, 1, 1, 0, 0), (0, 1)),
    ]

    def run(disk: bool) -> dict:
        out = {}
        with pyphi.config.override(disk_cache_results=disk):
            for name, st, subset in cases:
                s = pyphi.System(sub, st, subset=subset) if subset else pyphi.System(sub, st)
                out[name] = float(s.sia().phi)
                out[name + "_n_distinctions"] = len(s.ces())
        return out

    cwd = os.getcwd()
    with tempfile.TemporaryDirectory() as d, warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        os.chdir(d)
        try:
            ref = run(False)
            cache.clear_all()
            first = run(True)
            cache.clear_all()
            second = run(True)
            files = sum(len(f) for _, _, f in os.walk(d))
        finally:
            os.chdir(cwd)
    mism = [k for k in ref if not (ref[k] == first[k] == second[k])]
    return {"cases": len(cases), "values": ref, "mismatches": mism, "files": files,
            "warnings": [str(w.message)[:160] for w in caught][:5]}


def mip_search_under_formalism() -> dict:
    n = 13
    sub = sg.build_substrate("ising", ring(n, 700))
    st = (1,) * n
    out = {}
    with pyphi.config.override(mip_search="UPPER_BOUND"):
        a = pyphi.System(sub, st).sia()
        b = pyphi.System(sub, st).sia(formalism="IIT_4_0_2026")
    with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
        c = pyphi.System(sub, st).sia()
    out["n13"] = {
        "override_only": {"phi": float(a.phi), "mip_search": str(a.mip_search)},
        "override_then_formalism_kwarg": {"phi": float(b.phi), "mip_search": str(b.mip_search)},
        "preset_then_option": {"phi": float(c.phi), "mip_search": str(c.mip_search)},
    }
    n = 22
    rng = np.random.default_rng(5)
    factors, parents = [], []
    for i in range(n):
        p = rng.uniform(0.1, 0.9, size=(2, 2))
        p[1, :] = np.clip(p[1, :] + 0.3, 0, 0.97)
        factors.append(np.stack([1 - p, p], axis=-1))
        parents.append(sorted({(i - 1) % n, i}))
    big = pyphi.Substrate.from_factors(factors, parents)
    st = (1,) * n
    res = {}
    for tag, fn in [
        ("sia", lambda: pyphi.System(big, st).sia()),
        ("sia_formalism_2026", lambda: pyphi.System(big, st).sia(formalism="IIT_4_0_2026")),
        ("analyze_formalism_2026", lambda: pyphi.analyze(big, st, formalism="IIT_4_0_2026", compute="sia")),
    ]:
        with pyphi.config.override(mip_search="UPPER_BOUND"):
            try:
                s = fn()
                s = getattr(s, "sia", s)
                res[tag] = {"ok": True, "phi": float(s.phi), "mip_search": str(s.mip_search)}
            except ValueError as e:
                res[tag] = {"ok": False, "error": str(e)[:240]}
    out["n22"] = res
    return out


def macro_nonbinary() -> dict:
    rng = np.random.default_rng(31)
    alphabet = (3, 2, 2)
    factors, parents = [], []
    for i in range(3):
        shape = tuple(alphabet) + (alphabet[i],)
        p = rng.dirichlet(np.ones(alphabet[i]) * 0.7, size=int(np.prod(shape[:-1]))).reshape(shape)
        factors.append(p)
        parents.append([0, 1, 2])
    sub = pyphi.Substrate.from_factors(factors, parents, alphabet=list(alphabet))
    try:
        macro.complexes(sub, [(2, 1, 0)], parallel=False, progress=False)
        return {"raised": False}
    except ValueError as e:
        return {"raised": True, "error": str(e)[:200]}


def _payload(res) -> dict:
    sc = getattr(res, "structuredContent", None)
    if isinstance(sc, dict) and sc:
        return sc.get("result", sc) if set(sc) == {"result"} else sc
    return json.loads(res.content[0].text)


def _phi(summary):
    if isinstance(summary, dict):
        for k in ("phi", "system_phi", "phi_s", "big_phi"):
            if k in summary:
                return summary[k]
    return summary


async def _mcp_parity() -> dict:
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client

    w = np.zeros((3, 3))
    for i in range(3):
        w[i, (i + 1) % 3] = 1.1
        w[(i + 1) % 3, i] = 0.6
        w[i, i] = 0.7
    sub = sg.build_substrate("ising", w)
    jt = np.asarray(sub.joint_tpm())
    sbn = jt[..., 1].reshape(-1, 3, order="F").tolist()
    state = [1, 0, 1]
    out = {}
    exe = str(Path(sys.executable).with_name("pyphi-mcp"))
    params = StdioServerParameters(command=exe, args=[], env={**os.environ, "PYPHI_WELCOME_OFF": "1"})
    async with stdio_client(params) as (r, wr), ClientSession(r, wr) as s:
        await s.initialize()
        out["n_tools"] = len((await s.list_tools()).tools)
        b = _payload(await s.call_tool("build_substrate", {"tpm": sbn}))
        handle = b["handle"]
        got = {}
        for f in ("IIT_4_0_2026", "IIT_4_0_2026", "IIT_4_0_2023"):
            sc = _payload(await s.call_tool("analyze", {"handle": handle, "state": state, "formalism": f}))
            got.setdefault(f, []).append({"summary": sc.get("summary"), "reused": sc.get("reused")})
        out["mcp"] = got
        bad = await s.call_tool("analyze", {"handle": handle, "state": [1, 0], "formalism": "IIT_4_0_2026"})
        out["bad_state_is_error"] = bool(bad.isError)
    sub2 = pyphi.Substrate(pyphi.convert.to_multidimensional(np.asarray(sbn))) if hasattr(pyphi, "convert") else sub
    out["direct_phi_s"] = {f: float(pyphi.System(sub2, tuple(state)).sia(formalism=f).phi) for f in ("IIT_4_0_2026", "IIT_4_0_2023")}
    return out


def _mcp_server_available() -> bool:
    # Updating a checkout can leave cached bytecode in the removed package.
    return (Path(pyphi.__file__).resolve().parent / "mcp" / "__init__.py").is_file()


def _removed_mcp_parity() -> dict:
    w = np.zeros((3, 3))
    for i in range(3):
        w[i, (i + 1) % 3] = 1.1
        w[(i + 1) % 3, i] = 0.6
        w[i, i] = 0.7
    sub = sg.build_substrate("ising", w)
    jt = np.asarray(sub.joint_tpm())
    sbn = jt[..., 1].reshape(-1, 3, order="F").tolist()
    sub2 = pyphi.Substrate(pyphi.convert.to_multidimensional(np.asarray(sbn))) if hasattr(pyphi, "convert") else sub
    state = (1, 0, 1)
    return {
        "skipped": "PyPhi no longer provides the MCP server",
        "direct_phi_s": {
            f: float(pyphi.System(sub2, state).sia(formalism=f).phi)
            for f in ("IIT_4_0_2026", "IIT_4_0_2023")
        },
    }


def mcp_parity() -> dict:
    if not _mcp_server_available():
        return _removed_mcp_parity()
    try:
        import mcp  # noqa: F401
    except ModuleNotFoundError:
        return {"skipped": "pyphi[mcp] not installed"}
    return asyncio.run(_mcp_parity())


def main() -> None:
    t0 = time.perf_counter()
    out = {
        "study": "pyphi2_pr187_interfaces_cache_upper_bound_audit",
        "pyphi_version": pyphi.__version__,
        "disk_cache_isolation": disk_cache_isolation(),
        "mip_search_under_formalism": mip_search_under_formalism(),
        "macro_nonbinary": macro_nonbinary(),
        "mcp_parity": mcp_parity(),
    }
    out["elapsed_s"] = round(time.perf_counter() - t0, 2)
    path = Path(__file__).parent / "results" / "summary.json"
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(out, indent=2, default=str) + "\n")
    print(json.dumps(out, indent=2, default=str))


if __name__ == "__main__":
    main()
