"""Cases for w2111_stop_at_zero. No sia / no new Phi."""
from __future__ import annotations

W, Q, N = (2, 1, 1, 1), 3, 5
ETA, EPS = 0.20, 0.465
N_PARTS = 1061
# Nodes: 0 = S, 1 = weight-2, 2, 3, 4 = lights.
# The eight states in which lights 3 and 4 are in opposite states.
OPPOSITE_LIGHTS = ("00001", "00010", "01101", "01110", "10001", "10010", "11101", "11110")
ONE_LIGHT_OFF = ("11110", "11101")
# 11011 has lights 3 and 4 both on (light 2 off). Contrast, not in OPPOSITE_LIGHTS.
CONTRAST = ("11011",)
STOP_ROWS = [3, 4]
STOP_PARTS = [[0, 1, 2], [3, 4]]
STOP_POS = 23


def st_of(state):
    return tuple(int(c) for c in state)


if __name__ == "__main__":
    print(f"W={W} Q={Q} eta={ETA} eps={EPS} opposite={','.join(OPPOSITE_LIGHTS)} contrast={','.join(CONTRAST)}")
