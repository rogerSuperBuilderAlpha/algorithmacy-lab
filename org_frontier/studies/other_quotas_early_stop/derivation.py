"""Cases and family positions for other_quotas_early_stop. No sia / no new Phi."""
from __future__ import annotations

W, N = (3, 1, 1, 1), 5
ST = (1, 1, 1, 1, 0)
STATE = "11110"
FAMILY = (24, 171, 280, 203, 412, 511)
FAMILY_SIX_ONE = (24, 171, 280)
POS_ISO_151, POS_ISO_152 = 151, 152
N_PARTS = 1061

CASES = {
    "Q3a": dict(Q=3, eta=0.15, eps=0.470),
    "Q3b": dict(Q=3, eta=0.15, eps=0.490),
    "Q3c": dict(Q=3, eta=0.30, eps=0.470),
    "Q3d": dict(Q=3, eta=0.30, eps=0.490),
    "Q5a": dict(Q=5, eta=0.15, eps=0.470),
    "Q5b": dict(Q=5, eta=0.15, eps=0.490),
    "Q5c": dict(Q=5, eta=0.30, eps=0.470),
    "Q5d": dict(Q=5, eta=0.30, eps=0.490),
}
CASE_NAMES = ("Q3a", "Q3b", "Q3c", "Q3d", "Q5a", "Q5b", "Q5c", "Q5d")


def predict_case(name):
    c = CASES[name]
    return dict(
        case=name,
        W=W,
        Q=c["Q"],
        eta=c["eta"],
        eps=c["eps"],
        st=ST,
        state=STATE,
        family=FAMILY,
        ratio=4 * c["eps"] * (1 - c["eps"]),
    )


if __name__ == "__main__":
    print(f"W={W} state={STATE} family={FAMILY}")
    for name in CASE_NAMES:
        p = predict_case(name)
        print(f"{p['case']} Q={p['Q']} eta={p['eta']} eps={p['eps']} ratio={p['ratio']:.16f}")
