"""Run the classifier's instrument validation on whichever PyPhi is installed.

On PyPhi 2.0 this installs the ``iit4_2023`` shim first, then calls
``org_frontier.classifier.validate``. On the legacy pin the shim is a no-op
and the same validation runs on ``pyphi.Network``.

    python -m org_frontier.pyphi2.run_instrument
"""

from __future__ import annotations

import sys


def main() -> int:
    from org_frontier.pyphi2.legacy_api import install

    installed = install()
    if installed:
        print("pyphi2 shim: iit4_2023 Network/Subsystem/new_big_phi.sia")
    else:
        print("pyphi2 shim: not installed (legacy Network API)")
    from org_frontier.classifier.validate import main as validate

    return validate()


if __name__ == "__main__":
    sys.exit(main())
