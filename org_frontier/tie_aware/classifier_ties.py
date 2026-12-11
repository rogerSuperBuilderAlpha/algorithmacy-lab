"""Tie-aware verdict: does a form bind under SOME / EVERY PyPhi tie choice?

Lives beside, not inside, ``org_frontier/classifier/``: a change under that directory triggers the full
CI reproduce set. Reads the classifier's helpers; changes none of its behaviour.

    from org_frontier.tie_aware import classify_rules_ties
    v = classify_rules_ties([lambda x: x[1], lambda x: x[0] & x[2], lambda x: x[1]])
    v.binds_some, v.binds_every, v.phi_default, v.phi_some, v.phi_every
"""
import itertools
import os
import sys
from dataclasses import dataclass
from typing import Callable, Sequence

_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np
import pyphi
from pyphi import new_big_phi
from pyphi.models.subsystem import SystemStateSpecification

from foundations.proxy_audit.exact_phi import reachable_states
from org_frontier.classifier.classifier import PHI_EPS, cm_from_rules, tpm_from_rules

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

@dataclass
class TieVerdict:
    """Verdict that counts PyPhi's arbitrary tie-break instead of hiding it.

    PyPhi returns one cause state and one effect state per system state even when several are
    tied for maximal intrinsic information ("State ties are arbitrarily broken (for now)"). This
    scores every tied (cause, effect) pair. Per reachable state, ``min`` and ``max`` run over the
    tie choices; the form-level numbers then take the max over reachable states:

    phi_default  -- the ordinary classifier's number (PyPhi's tie-break).
    phi_every    -- max over states of the MIN over tie choices: Φ you get whichever tie is chosen.
    phi_some     -- max over states of the MAX over tie choices: Φ you get under the luckiest choice.

    ``binds_every`` is phi_every > eps, ``binds_some`` is phi_some > eps, ``tie_dependent`` is
    binds_some and not binds_every.
    """
    phi_default: float
    phi_every: float
    phi_some: float
    n_states: int
    n_tied_states: int
    max_choices: int
    eps: float = PHI_EPS

    @property
    def binds_default(self) -> bool:
        return self.phi_default > self.eps

    @property
    def binds_some(self) -> bool:
        return self.phi_some > self.eps

    @property
    def binds_every(self) -> bool:
        return self.phi_every > self.eps

    @property
    def tie_dependent(self) -> bool:
        return self.binds_some != self.binds_every

    @property
    def value_tie_dependent(self) -> bool:
        return abs(self.phi_some - self.phi_every) > max(self.eps, 1e-6)


def classify_ties(tpm_sbn: np.ndarray, cm: np.ndarray, eps: float = PHI_EPS) -> TieVerdict:
    """Tie-aware classification of a form given its state-by-node TPM and connectivity matrix."""
    n = cm.shape[0]
    net = pyphi.Network(tpm_sbn, cm=cm)
    dflt = lo = hi = 0.0
    tied = maxc = 0
    states = reachable_states(tpm_sbn, n)
    for s in states:
        sub = pyphi.Subsystem(net, tuple((s >> i) & 1 for i in range(n)))
        dflt = max(dflt, float(new_big_phi.sia(sub).phi))
        si = new_big_phi.system_intrinsic_information(sub)
        causes = si.cause.ties or [si.cause]
        effects = si.effect.ties or [si.effect]
        k = len(causes) * len(effects)
        maxc = max(maxc, k)
        if k == 1:
            phis = [float(new_big_phi.sia(sub, system_state=SystemStateSpecification(
                cause=causes[0], effect=effects[0])).phi)]
        else:
            tied += 1
            phis = [float(new_big_phi.sia(sub, system_state=SystemStateSpecification(
                cause=c, effect=e)).phi) for c, e in itertools.product(causes, effects)]
        lo, hi = max(lo, min(phis)), max(hi, max(phis))
    return TieVerdict(phi_default=dflt, phi_every=lo, phi_some=hi, n_states=len(states),
                      n_tied_states=tied, max_choices=maxc, eps=eps)


def classify_rules_ties(rules: Sequence[Callable], eps: float = PHI_EPS) -> TieVerdict:
    """Convenience: tie-aware verdict from per-party Boolean rules."""
    return classify_ties(tpm_from_rules(rules), cm_from_rules(rules), eps=eps)
