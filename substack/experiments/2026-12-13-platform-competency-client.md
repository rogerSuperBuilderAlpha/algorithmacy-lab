# If the client cannot read the verdict or state intent, the platform splits into worker and arbiter

*Experiment post, 13 December 2026. Study: `org_frontier/studies/platform_competency_client/`.*

Last week's experiment gave the worker three skills (stating intent to the arbiter, reading the arbiter's
verdict, keeping track over rounds) and always left the client fully connected: the arbiter listened to the
client, and the client heard the verdict. This experiment takes those connections away from the client, one at
a time, with the worker's skills fixed. We measured how much the three parties act as one system (Φ,
integrated information) and also the worker and arbiter on their own. We wrote down five predictions first.

**What held.**

- Full client: Φ = 1.155 (arbiter needs both inputs, AND) and 0.618 (XOR). Same as last week.
- A client who cannot read the verdict: Φ = 0 for the whole system. So is a client the arbiter does not listen
  to, and a client with neither. The client drops out.
- In every one of those cases the worker and arbiter alone still hang together (Φ from 0.427 to 1.374).
  The pair does not need the client.
- A client who keeps track as well changes nothing: the numbers match the full client exactly.

**One thing we did not predict.** With the AND arbiter and a full client, the worker–arbiter pair alone (Φ = 1.374)
scores higher than all three parties together (1.155). By IIT's own rule the part with the highest score is the
real unit, so even then the integrated unit is the worker and arbiter and the client sits outside it. Under XOR
the three together (0.618) beat the pair (0.494). We did not register this comparison beforehand.

**What it means.** For the client to be part of the platform, two links both have to exist: the arbiter must
take the client's input, and the client must hear the verdict. Remove either and the platform becomes the worker
and the arbiter. A client's own memory adds nothing.

**Limits.** Three nodes, one noise level, worker skills fixed, two arbiter rules.
