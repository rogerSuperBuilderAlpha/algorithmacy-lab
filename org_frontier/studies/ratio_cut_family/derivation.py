"""Family positions and case list for ratio_cut_family. No sia / no new Phi."""
from __future__ import annotations

# 11110 (off light = node 4): three 6-one 2-parts and three 8-one 3-parts.
FAMILY_11110 = (24, 171, 280, 203, 412, 511)
# 10111 (off heavy = node 1): analogous six cuts to {1, other voter}.
FAMILY_10111 = (26, 171, 282, 87, 203, 343)
N = 5
N_PARTS = 1061

CASES = {
    "C20a": dict(W=(3, 1, 1, 1), Q=4, state="11110", st=(1, 1, 1, 1, 0), eta=0.20, eps=0.460, family=FAMILY_11110),
    "C20b": dict(W=(3, 1, 1, 1), Q=4, state="11110", st=(1, 1, 1, 1, 0), eta=0.20, eps=0.490, family=FAMILY_11110),
    "F20a": dict(W=(2, 2, 1, 1), Q=4, state="11110", st=(1, 1, 1, 1, 0), eta=0.20, eps=0.460, family=FAMILY_11110),
    "W20a": dict(W=(4, 1, 1, 1), Q=5, state="11110", st=(1, 1, 1, 1, 0), eta=0.20, eps=0.460, family=FAMILY_11110),
    "H20a": dict(W=(3, 1, 1, 1), Q=4, state="10111", st=(1, 0, 1, 1, 1), eta=0.20, eps=0.460, family=FAMILY_10111),
}
CASE_NAMES = ("C20a", "C20b", "F20a", "W20a", "H20a")
ONES_CLASS = ("C20a", "C20b", "F20a", "W20a")


def predict_case(name):
    c = dict(CASES[name])
    c["case"] = name
    c["ratio"] = 4 * c["eps"] * (1 - c["eps"])
    return c


if __name__ == "__main__":
    print(f"FAMILY_11110={FAMILY_11110}")
    print(f"FAMILY_10111={FAMILY_10111}")
    for name in CASE_NAMES:
        p = predict_case(name)
        print(f"{p['case']} W={p['W']} Q={p['Q']} {p['state']} eta={p['eta']} eps={p['eps']} ratio={p['ratio']:.16f} family={p['family']}")
