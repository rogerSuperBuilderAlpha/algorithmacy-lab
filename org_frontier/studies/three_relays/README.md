# Three relays (stopped: failed control, no results)

Pre-registered (hypotheses `aca6ce15`): a chain of three flip-prone relays between the parties' vote and the mediator. The run computed all
ten whole-group values and then **stopped on its own control**, as pre-registered; no results file exists and none of H1–H5 was scored. See
[FAILED_CONTROL.md](FAILED_CONTROL.md) for the control values and for the diagnosis: the control expectation was wrong (the earlier study
never ran three relays), shown in [`relay_control_diagnosis`](../relay_control_diagnosis/). `run.py` is kept as it was run. It is not
registered in `ci/reproduce.json` because the full run is hours long and has no valid control.

Files: [hypotheses.md](hypotheses.md), [FAILED_CONTROL.md](FAILED_CONTROL.md), [run.py](run.py).
