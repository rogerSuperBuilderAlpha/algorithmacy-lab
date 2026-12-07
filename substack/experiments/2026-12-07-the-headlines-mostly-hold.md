# We re-ran five of our main results with the settings changed. Four held; one number moved.

The lab's best-known results about three-party coordination came from one set of software settings and one
random seed. We checked whether they depend on those choices. Before running anything, we wrote down which
results we expected to survive and which we expected to break.

**What we changed.** The rounding precision of the software (13 digits down to 4). The rule for how a system is
cut into parts when measuring how much it hangs together. The rule for how smaller pieces are split. The random
seed. The thresholds for calling a value zero or "on" a level.

**What held.**

- *Most three-party setups land on one of four fixed values.* The original run gave 90% (1,659 setups). With
  other seeds it was 89%; with other settings 87% to 91%.
- *A setup hangs together at only about a third of the situations it can be in.* 0.36 to 0.37 everywhere.
- *About half of setups hang together in just one situation.* 49.5% in the original; about 45% with other
  seeds. Still near half, but a little under.
- *With an AND-style go-between, only the go-between is indispensable; with an XOR-style one, everyone is.*
  Same answer under every setting.

**What moved.** When the go-between responds to both people in the same direction, the original said the score
is exactly 2. Under a different cutting rule it is exactly 1. The order still holds: same-direction beats
XOR-style (0.5), which beats mixed-direction (0). So the ranking is solid, but the number 2 belongs to the
default cutting rule, not to the setup itself.

**Where we were wrong.** We expected the different cutting rule to break the four-values result and the
indispensable-go-between result. It did not. Three of our five predictions held; two failed because the results
were sturdier than we guessed.

**A limit.** Three of the settings we changed gave the same numbers as each other. We did not check whether the
software actually used those settings in this calculation, so we do not count them as strong evidence.

Study and numbers: [`org_frontier/studies/replication_audit/`](../../org_frontier/studies/replication_audit/).
