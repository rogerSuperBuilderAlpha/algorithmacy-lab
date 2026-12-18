"""Exact-Φ helper for a three-node form with arbitrary per-node firing probabilities."""
import os
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import exceptions, new_big_phi  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False


def tpm_from_probs(probs, n=3):
    """State-by-node TPM; probs[j](state_tuple) = P(node j = 1 next). Little-endian, as PyPhi."""
    tpm = np.zeros((2 ** n, n))
    for s in range(2 ** n):
        cur = tuple((s >> i) & 1 for i in range(n))
        for j in range(n):
            tpm[s, j] = float(probs[j](cur))
    return tpm


def numeric_cm(tpm):
    n = tpm.shape[1]
    cm = np.zeros((n, n), dtype=int)
    for j in range(n):
        for i in range(n):
            if any(abs(tpm[s, j] - tpm[s ^ (1 << i), j]) > 1e-12 for s in range(2 ** n)):
                cm[i, j] = 1
    return cm


def analyze(tpm, labels):
    """Whole Φ (max sia over reachable states) and core (max maximal-complex Φ over reachable states)."""
    n = tpm.shape[1]
    net = pyphi.Network(tpm, cm=numeric_cm(tpm), node_labels=labels)
    whole, wstate, core, cphi, nirr = 0.0, None, (), 0.0, 0
    for idx in reachable_states(tpm, n):
        st = tuple((idx >> i) & 1 for i in range(n))
        try:
            p = float(new_big_phi.sia(pyphi.Subsystem(net, st)).phi)
        except (exceptions.StateUnreachableError, ValueError):
            continue
        if p > 1e-9:
            nirr += 1
        if wstate is None or p > whole + 1e-12:
            whole, wstate = p, st
        try:
            mc = new_big_phi.maximal_complex(net, st)
        except (exceptions.StateUnreachableError, ValueError):
            continue
        if isinstance(mc, new_big_phi.NullPhiStructure):
            continue
        if float(mc.phi) > cphi + 1e-12:
            core, cphi = tuple(labels[i] for i in mc.node_indices), float(mc.phi)
    return dict(whole_phi=max(whole, 0.0), whole_state="".join(map(str, wstate or ())),
                n_irreducible=nirr, core="+".join(core), core_size=len(core), core_phi=max(cphi, 0.0))
