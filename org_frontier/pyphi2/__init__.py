"""PyPhi 2.0 path for new studies.

Install ``requirements-pyphi2.txt`` (Python ≥ 3.13). The pin is
``wmayner/pyphi`` ``main`` at ``e2085e6e55164bd0f7b5b32418e44abd7961a7ea``
(version ``2.0.0rc5.dev170``). This package recomputes the published controls
on ``Substrate`` / ``analyze`` and can install a thin ``Network`` /
``Subsystem`` / ``new_big_phi.sia`` shim so the classifier imports there.

``requirements.txt`` stays on ``feature/iit-4.0`` at ``b78d0e342`` so
``ci/reproduce.py`` can keep reproducing the archived corpus. ``sia().phi``
on the shim is PyPhi 2.0's non-negative system φ; a legacy negative value
is ``signed_phi``.

See ``org_frontier/studies/pyphi2_controls/README.md``.
"""

from org_frontier.pyphi2.legacy_api import install

__all__ = ["install"]
