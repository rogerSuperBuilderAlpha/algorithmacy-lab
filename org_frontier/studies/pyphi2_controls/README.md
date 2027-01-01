# PyPhi 2.0 controls

Re-run of the published system-φ controls on upstream PyPhi 2.0, plus a thin
shim that lets the classifier call `Network` / `Subsystem` / `new_big_phi.sia`
under `pyphi.iit4_2023`.

New studies use this pin. `requirements-pyphi2.txt` installs `wmayner/pyphi`
`main` at `00b5adaf4f7520ea19333448cc9076f7f73bf366` (`2.0.0rc5.dev1415+g00b5adaf4`) and
needs Python 3.13 or newer. `requirements.txt` stays on `feature/iit-4.0` at
`b78d0e342` so `ci/reproduce.py` and `third_party/pyphi_iit4_mv` keep
reproducing the archived corpus. The workflow `.github/workflows/pyphi2.yml`
runs the two commands below on the 2.0 pin.

## Run

On the legacy pin the control script prints the recorded table. On PyPhi 2.0
at `00b5adaf` it recomputes the table and exits non-zero if a line differs or
the installed commit is not that pin.

```bash
python -m org_frontier.pyphi2.controls
python -m org_frontier.pyphi2.run_instrument
```

`run_instrument` installs the shim when `pyphi.Network` is missing, then runs
`python -m org_frontier.classifier.validate`.
