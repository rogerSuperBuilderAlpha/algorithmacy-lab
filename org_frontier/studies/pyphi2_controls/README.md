# PyPhi 2.0 controls

Re-run of the published system-φ controls on upstream PyPhi 2.0, plus a thin
shim that lets the classifier call `Network` / `Subsystem` / `new_big_phi.sia`
under `pyphi.iit4_2023`.

`requirements.txt` stays on `feature/iit-4.0` at `b78d0e342`. That is the
reference build for `ci/reproduce.py` and for `third_party/pyphi_iit4_mv`.
PyPhi 2.0 is a separate install, `requirements-pyphi2.txt`, and it needs
Python 3.13 or newer.

## Run

On the legacy pin the control script prints the recorded table. On PyPhi 2.0
it recomputes the table and exits non-zero if a line differs.

```bash
python -m org_frontier.pyphi2.controls
python -m org_frontier.pyphi2.run_instrument
```

`run_instrument` installs the shim when `pyphi.Network` is missing, then runs
`python -m org_frontier.classifier.validate`.
