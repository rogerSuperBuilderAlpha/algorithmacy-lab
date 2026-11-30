"""Table-only predictions for alloff_tt_and_other_states. No PyPhi / sia calls."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from org_frontier.studies.weighted_step_test.derivation import g_of, step  # noqa: E402

TT_3LIGHT = (0, 4, 8, 12, 16, 20, 24, 28)

CASES = {
    "T15": dict(
        w=(3, 2, 1, 1, 1), q=5, eta=0.15, n=5, st=(0, 0, 0, 0, 0, 0),
        state="000000", window=(0.49253, 0.49453), jump=5, kind="alloff",
    ),
    "T30": dict(
        w=(3, 2, 1, 1, 1), q=5, eta=0.30, n=5, st=(0, 0, 0, 0, 0, 0),
        state="000000", window=(0.48621, 0.48821), jump=5, kind="alloff",
    ),
    "FL20": dict(
        w=(2, 2, 1, 1), q=4, eta=0.20, n=4, st=(1, 1, 1, 1, 0),
        state="11110", window=(0.48471, 0.48671), jump=4, kind="onelight",
        g_on_idx=7, g_off_idx=3,
    ),
    "GL20": dict(
        w=(2, 2, 2, 1, 1), q=4, eta=0.20, n=5, st=(1, 1, 1, 1, 1, 0),
        state="111110", window=(0.49582, 0.49782), jump=5, kind="onelight",
        g_on_idx=15, g_off_idx=7,
    ),
}


def three_light_place(w, q, eta):
    g = g_of(w, q, eta)
    g0 = float(g[0])
    gm = sum(float(g[x]) for x in TT_3LIGHT) / len(TT_3LIGHT)
    r = (1 - g0) / (1 - gm)
    return 1 - 0.5 * (r ** (1 / 3)), r


def one_light_place(w, q, eta, g_on_idx, g_off_idx):
    g = g_of(w, q, eta)
    gon, goff = float(g[g_on_idx]), float(g[g_off_idx])
    r = gon / ((gon + goff) / 2)
    return 1 - 0.5 * r, r


def predict_case(name):
    c = CASES[name]
    w, q, eta = c["w"], c["q"], c["eta"]
    zeros = step(w, q, eta, "zeros")
    ones = step(w, q, eta, "ones")
    out = dict(
        case=name, w=c["w"], q=c["q"], n=c["n"], eta=eta, st=c["st"],
        state=c["state"], window=c["window"], jump=c["jump"], kind=c["kind"],
        zeros_class=zeros, ones_class=ones,
    )
    if c["kind"] == "alloff":
        jeps, jr = three_light_place(w, q, eta)
        out.update(eps=zeros, three_light_eps=jeps, three_light_r=jr)
    else:
        eps, r = one_light_place(w, q, eta, c["g_on_idx"], c["g_off_idx"])
        out.update(eps=eps, ratio=r)
    return out


if __name__ == "__main__":
    for name in ("T15", "T30", "FL20", "GL20"):
        p = predict_case(name)
        extra = ""
        if p["kind"] == "alloff":
            extra = f" ones={p['ones_class']:.10f} three={p['three_light_eps']:.10f}"
        else:
            extra = f" ones={p['ones_class']:.10f} zeros={p['zeros_class']:.10f}"
        print(
            f"{p['case']} {p['state']} eta={p['eta']} "
            f"pred={p['eps']:.10f}{extra} "
            f"window=({p['window'][0]:.5f}, {p['window'][1]:.5f}]"
        )
