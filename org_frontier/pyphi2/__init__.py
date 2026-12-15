"""PyPhi 2.0 path for the lab.

``requirements.txt`` stays on the legacy ``feature/iit-4.0`` pin. This package
runs the published controls on upstream PyPhi 2.0 (``Substrate`` / ``analyze``,
preset ``iit4_2023``) and can install a thin ``Network`` / ``Subsystem`` /
``new_big_phi.sia`` shim so the classifier imports on that line.

See ``org_frontier/studies/pyphi2_controls/README.md``.
"""

from org_frontier.pyphi2.legacy_api import install

__all__ = ["install"]
