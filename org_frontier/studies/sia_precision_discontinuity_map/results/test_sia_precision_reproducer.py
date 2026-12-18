"""Standalone pytest reproducer for PyPhi 4.0 sia_minimization_key PRECISION discontinuity.

Demonstrates the 1.0-bit jump discontinuity on 3-node orbit 53 (code=307),
state=(0,0,1), subsystem=(0,2) at eps=1e-6 between PRECISION=6 and PRECISION=12.
"""
import numpy as np
import pyphi
from pyphi import new_big_phi


def _orbit53_code307_network(eps: float):
    tpm = np.zeros((8, 3), dtype=float)
    for s in range(8):
        x0, x1, x2 = (s >> 0) & 1, (s >> 1) & 1, (s >> 2) & 1
        tpm[s, 0] = float((3 >> (x1 | (x2 << 1))) & 1)
        tpm[s, 1] = float((3 >> (x0 | (x2 << 1))) & 1)
        tpm[s, 2] = float((1 >> (x0 | (x1 << 1))) & 1)
    cm = np.zeros((3, 3), dtype=int)
    for j in range(3):
        for i in range(3):
            for s in range(8):
                if tpm[s, j] != tpm[s ^ (1 << i), j]:
                    cm[i, j] = 1
                    break
    ntpm = (1.0 - eps) * tpm + eps * (1.0 - tpm) if eps > 0 else tpm
    return pyphi.Network(ntpm, cm=cm)


def test_sia_phi_precision_invariance_orbit53():
    net = _orbit53_code307_network(eps=1e-6)
    phis = {}
    for prec in (4, 6, 8, 10, 12, 15):
        with pyphi.config.override(PRECISION=prec):
            sub = pyphi.Subsystem(net, (0, 0, 1), (0, 2))
            phis[prec] = float(new_big_phi.sia(sub).phi)
    spread = max(phis.values()) - min(phis.values())
    assert spread < 1e-3, f"PRECISION-dependent sia.phi jump detected: {phis} (spread={spread:.6f})"
