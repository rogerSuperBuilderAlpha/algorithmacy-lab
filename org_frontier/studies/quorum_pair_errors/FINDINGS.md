# quorum_pair_errors — findings

**Verdict: three of six hypotheses refuted, including the main one.** When only two of the three
readings share their errors, the majority hub still drops to Φ = 0 at full sharing (H1 refuted).
OR and AND lose the full group as soon as any sharing appears (H3 refuted). At full pair-sharing
majority has no core at all, so H6 fails too.

Hypotheses committed alone in `b46eda16` before `run.py` existed. Controls C1 (Probe 457 gate) and
C2 (ρ = 0 TPM equals Probe 464's `input_tpm`; majority Φ at η = 0.1 is 0.026981) passed.
Full output: `results/run_output.txt`; data: `results.json`.

**Disclosure.** The first launch of `run.py` crashed before reading any case: a summed probability
exceeded 1 by float round-off and PyPhi rejected the TPM. After the hypotheses were fixed I added a
clip of that one entry to [0, 1] and removed an assertion that had no effect, then relaunched. The
scoring code did not change.

## Results (whole-system Φ; maximizing cores)

| form | η | ρ = 0 | 0.25 | 0.5 | 0.75 | 1 |
|---|---|---:|---:|---:|---:|---:|
| majority | 0.1 | 0.026981 {S,P3} | 0.020049 | 0.013241 | 0.006557 | **0** (no core) |
| majority | 0.2 | 0.036624 {S,P3} | 0.027104 | 0.017822 | 0.008785 | **0** (no core) |
| OR = AND | 0.1 | 1.854569 full | 0.635362 {S,P1,P2} | 0.652534 | 0.669706 | 0.686877 {S,P2} |
| OR = AND | 0.2 | 1.041518 full | 0.368871 {S,P1,P2} | 0.390569 | 0.412268 | 0.433966 {S,P2} |

Majority cores for 0 < ρ < 1 are {S,P2,P3} or {S,P3} (see `results/run_output.txt`).

| hypothesis | result |
|---|---|
| H1 majority stays positive in every cell | **REFUTED** (0 at ρ = 1, both η) |
| H2 majority at ρ = 1 below ρ = 0 | SUPPORTED |
| H3 OR/AND core always the full group | **REFUTED** (full only at ρ = 0) |
| H4 Φ_OR = Φ_AND | SUPPORTED (identical in all 10 cells) |
| H5 majority never binds the full group | SUPPORTED |
| H6 at ρ = 1 majority's core contains P3 | **REFUTED** (no core) |

The prediction (H1–H5 hold) failed on H1 and H3.

## Reading

**Post hoc, not pre-registered** (`mechanism.py`, `results/mechanism_output.txt`): at ρ = 1 the
majority hub's update is exactly a clean 2-of-3 majority followed by an independent slip with
probability η: P(S′ = 1 | x) = η + (1 − 2η)·maj(x) for all 16 states (max deviation 0 at η = 0.1,
1.1e-16 at η = 0.2). If P1 and P2 agree, both readings flip together and the vote follows them;
if they disagree, P3 decides and flips with the same probability η. Either way the chance of a
wrong vote is η no matter what the parties actually did. So the noise carries no information about
the inputs. It is the same as noise on S's output. A clean 2-of-3 majority reads Φ = 0 (the C1b
gate), and so does this one. That is why fully pair-shared errors already return the hub to zero,
as fully shared errors do (#1361, `quorum_correlated_noise`). The independent third reading does
not rescue it.

For OR and AND the full group survives only under perfectly independent errors.

**Post hoc, not pre-registered** (`posthoc.py`, `results/posthoc_output.txt`): at η = 0.1, OR at
ρ = 0.001, 0.01 and 0.1 gives whole Φ 0.618258, 0.618877 and 0.625059, core {S,P1,P2}. The drop
from 1.854569 is a jump at ρ = 0, not a steep slope. Probably even a trace of pair-shared error breaks the
three-way symmetry that the full-group reading depends on. In the all-shared case (#1361), where the
symmetry is kept, OR's Φ rises instead.

At ρ = 1 the OR/AND core lists only {S,P2}; P1 and P2 are interchangeable there, so this is probably
a tie broken by PyPhi, as in #1361. Not tested here.

## Limits

Three parties, unit weights, two noise levels, five sharing levels. Toy models, not organizations.

## Reproduce

```
python -m org_frontier.studies.quorum_pair_errors.run        # ~1 min
python -m org_frontier.studies.quorum_pair_errors.posthoc    # ~6 s
python -m org_frontier.studies.quorum_pair_errors.mechanism  # ~2 s
```
