"""Thin PyPhi 1.x surface on top of PyPhi 2.0.

The lab's instrument calls ``pyphi.Network``, ``pyphi.Subsystem``, and
``pyphi.new_big_phi.sia(...).phi``. PyPhi 2.0 removed those names. ``install()``
puts them back, and ``sia().phi`` is system φ under ``pyphi.iit4_2023``
(``formalism="IIT_4_0_2023"``). That is the preset that reproduces the legacy
pin's non-negative controls. The 2026 default caps deterministic gates at
φ_s = 0, so the shim does not use it. PyPhi 2.0 also clamps a negative
system φ to 0 on ``phi`` and keeps the signed value on ``signed_phi``. The
2-of-4 hub at η = 0.47 is −0.064486657 on the legacy pin and 0.0 on
``sia().phi`` here.

``install()`` does nothing when ``pyphi.Network`` is already present. On
PyPhi 2.0 at ``00b5adaf``, ``Substrate`` takes ``unit_labels``. The shim
still accepts the legacy ``node_labels`` argument and passes it through as
``unit_labels``. The same commit renamed
``pyphi.convert.state_by_node2state_by_state`` to
``state_by_unit2state_by_state``. The shim restores the legacy convert
name so the classifier can still find reachable states. The multivalued
overlay and study scripts that read cause/effect repertoires, partition
tables, or ``pyphi.conf`` knobs still need the legacy pin: this shim
covers the system-φ call the classifier makes, not those internals.
"""

from __future__ import annotations

import sys
import types

_INSTALLED = False


def _is_unreachable(exc: BaseException) -> bool:
    name = type(exc).__name__
    return "Unreachable" in name


def install() -> bool:
    """Add the legacy names onto the imported ``pyphi`` module.

    Returns True when the shim was installed, False when this process is
    already on the legacy API (or PyPhi is not importable).
    """
    global _INSTALLED
    if _INSTALLED:
        return True
    try:
        import pyphi
    except ImportError:
        return False
    # PyPhi 2.0's ``__getattr__`` raises AttributeError for Network, and
    # hasattr treats that as absence.
    if hasattr(pyphi, "Network"):
        return False

    import pyphi.convert as convert
    import pyphi.exceptions as exceptions

    # PyPhi 2.0 at 4abcfc99 renamed the state-by-node converter.
    if not hasattr(convert, "state_by_node2state_by_state") and hasattr(
        convert, "state_by_unit2state_by_state"
    ):
        convert.state_by_node2state_by_state = convert.state_by_unit2state_by_state

    class Network:
        """State-by-node TPM holder. ``substrate`` is the PyPhi 2.0 object."""

        def __init__(self, tpm, cm=None, node_labels=None):
            kwargs = {}
            if cm is not None:
                kwargs["cm"] = cm
            if node_labels is not None:
                # PyPhi 2.0 at 4abcfc99 renamed Substrate node_labels to unit_labels.
                kwargs["unit_labels"] = node_labels
            self.tpm = tpm
            self.cm = cm
            self.node_labels = node_labels
            self.substrate = pyphi.Substrate(tpm, **kwargs)

    class Subsystem:
        """One state of a ``Network``. Construction runs the 2023 system analysis."""

        def __init__(self, network, state):
            self.network = network
            self.state = tuple(state)
            try:
                self._sia = pyphi.analyze(
                    network.substrate,
                    self.state,
                    formalism="IIT_4_0_2023",
                    compute="sia",
                    progress=False,
                    parallel=False,
                )
            except Exception as exc:
                if isinstance(exc, exceptions.StateUnreachableError) or _is_unreachable(exc):
                    raise exceptions.StateUnreachableError(str(exc)) from exc
                raise

    new_big_phi = types.ModuleType("pyphi.new_big_phi")

    def sia(subsystem):
        return subsystem._sia

    new_big_phi.sia = sia

    # ``exact_phi`` imports ``pyphi.tpm`` for trajectory simulation. PyPhi 2.0
    # has no ``tpm`` module. The classifier does not call ``simulate``.
    tpm = types.ModuleType("pyphi.tpm")

    def simulate(*_args, **_kwargs):
        raise NotImplementedError(
            "pyphi.tpm.simulate is not on the PyPhi 2.0 path. "
            "The legacy pin at b78d0e342 still provides it."
        )

    tpm.simulate = simulate

    # The shared classifier still writes the PyPhi 1.x configuration names.
    # Map only those two names when this PyPhi 2.0 shim is installed.
    config_type = type(pyphi.config)
    aliases = (("PROGRESS_BARS", "progress_bars"), ("PARALLEL", "parallel"))
    mapped = {
        old: new
        for old, new in aliases
        if isinstance(getattr(config_type, new, None), property)
        and not hasattr(config_type, old)
    }

    if mapped:
        original_setattr = config_type.__setattr__

        def compatible_setattr(self, name, value):
            original_setattr(self, mapped.get(name, name), value)

        config_type.__setattr__ = compatible_setattr
        for old, new in mapped.items():
            def reader(self, new=new):
                return getattr(self, new)
            setattr(config_type, old, property(reader))

    pyphi.Network = Network
    pyphi.Subsystem = Subsystem
    pyphi.new_big_phi = new_big_phi
    pyphi.tpm = tpm
    sys.modules["pyphi.new_big_phi"] = new_big_phi
    sys.modules["pyphi.tpm"] = tpm
    _INSTALLED = True
    return True
