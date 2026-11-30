"""Cases for f1_g222_census. No sia / no new Phi."""
from __future__ import annotations
import itertools

ETA, EPS = 0.20, 0.475
F1 = dict(W=(2, 2, 1, 1), Q=4, N=5, n_parts=1061)
G = dict(W=(2, 2, 2, 1, 1), Q=4, N=6, n_parts=7896)
F1_ONE_LIGHT = ("11110", "11101")
G_ONE_LIGHT = ("111110", "111101")
G_CLASS = ("000000", "111111", "011111", "100000", "111110", "111101", "111011", "101111")


def all_f1_states():
    return ["".join(bits) for bits in itertools.product("01", repeat=5)]


def st_of(state):
    return tuple(int(c) for c in state)


if __name__ == "__main__":
    print(f"eta={ETA} eps={EPS} f1_n={len(all_f1_states())} g_class={list(G_CLASS)}")
    print("F1 one-light-off", F1_ONE_LIGHT, "all-on 11111 all-off 00000")
    print("G one-light-off", G_ONE_LIGHT, "all-on 111111 all-off 000000")
