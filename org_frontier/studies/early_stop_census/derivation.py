"""Cases and helpers for early_stop_census. No sia / no new Phi."""
from __future__ import annotations

import itertools

W, Q, N = (3, 1, 1, 1), 4, 5
ETA, EPS = 0.20, 0.475
N_PARTS = 1061
ONE_LIGHT_OFF = ("11110", "11101", "11011")
ALL_ON = "11111"
ALL_OFF = "00000"
RATIO = 4 * EPS * (1 - EPS)


def all_states():
    return ["".join(bits) for bits in itertools.product("01", repeat=N)]


def st_of(state):
    return tuple(int(c) for c in state)


def predict_case(state):
    return dict(
        state=state,
        st=st_of(state),
        eta=ETA,
        eps=EPS,
        ratio=RATIO,
        kind=(
            "one_light_off" if state in ONE_LIGHT_OFF
            else "all_on" if state == ALL_ON
            else "all_off" if state == ALL_OFF
            else "other"
        ),
    )


if __name__ == "__main__":
    print(f"W={W} Q={Q} eta={ETA} eps={EPS} n_states={len(all_states())} ratio={RATIO:.16f}")
    for s in ONE_LIGHT_OFF + (ALL_ON, ALL_OFF):
        p = predict_case(s)
        print(f"{p['state']} kind={p['kind']} eta={p['eta']} eps={p['eps']}")
