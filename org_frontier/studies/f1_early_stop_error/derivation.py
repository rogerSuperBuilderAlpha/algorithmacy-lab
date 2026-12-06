"""Cases and the already-measured F1 error table for f1_early_stop_error. No sia / no new Phi."""
from __future__ import annotations
import itertools

W, Q, N = (2, 2, 1, 1), 4, 5
ETA, EPS = 0.25, 0.470
N_PARTS = 1061
ONE_LIGHT_OFF = ("11110", "11101")
ZERO_ERROR = ("00000", "11111", "01111", "10000")

# Derived (not scored) errors at the already-measured F1 census point η=0.20, ε=0.475
# from f1_g222_census. error = reported nphi - true-minimum nphi.
DERIVED_ETA, DERIVED_EPS = 0.20, 0.475
DERIVED_ONE_LIGHT_ERROR = 0.001479999010  # 11110 and 11101, also 01101 and 01110
DERIVED_MAX_ERROR = 0.003073040338  # 01011
DERIVED_MIN_POS_ERROR = 0.000932216875  # 00001 and 00010


def all_states():
    return ["".join(bits) for bits in itertools.product("01", repeat=N)]


def st_of(state):
    return tuple(int(c) for c in state)


if __name__ == "__main__":
    print(f"W={W} Q={Q} eta={ETA} eps={EPS} n_states={len(all_states())}")
    print(f"derived eta={DERIVED_ETA} eps={DERIVED_EPS} one_light_err={DERIVED_ONE_LIGHT_ERROR} max={DERIVED_MAX_ERROR} min_pos={DERIVED_MIN_POS_ERROR}")
    print("one-light-off", ONE_LIGHT_OFF, "zero-error", ZERO_ERROR)
