"""Cases for w2111_early_stop_error. No sia / no new Phi."""
from __future__ import annotations
import itertools

W, Q, N = (2, 1, 1, 1), 3, 5
ETA, EPS = 0.25, 0.470
N_PARTS = 1061
ONE_LIGHT_OFF = ("11110", "11101", "11011")
# Candidate zero-error states, by analogy with (3,1,1,1) and F1. Not already measured at this (η, ε).
CANDIDATE_ZERO = ("00000", "11111", "01111", "10000")


def all_states():
    return ["".join(bits) for bits in itertools.product("01", repeat=N)]


def st_of(state):
    return tuple(int(c) for c in state)


if __name__ == "__main__":
    print(f"W={W} Q={Q} eta={ETA} eps={EPS} n_states={len(all_states())}")
    print("one-light-off", ONE_LIGHT_OFF, "candidate-zero", CANDIDATE_ZERO)
