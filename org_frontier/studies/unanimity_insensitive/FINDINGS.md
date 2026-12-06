# Five parties: insensitivity at the unanimous states stops binding in 0 of 20 cases, and the other count-only commits bind

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), max over reachable states, tie-aware (`org_frontier.tie_aware`; "binds" means
binds under some tie choice, `phi_some > 1e-9`). Hypotheses (`hypotheses.md`, first pushed as commit `183f46dd` on
`study/unanimity-insensitive`) were fixed before the five-party scoring. Disclosures: the rule was read off the stored
three- and four-party results before the predictions were written (so those two agreements are in-sample); one timing
run of five-party at-least-three was started and its result not seen before the predictions; the full run was done once.

## Rule

A commit h (parties copy S, S' = h(P1..Pn)) is **unanimity-insensitive** if h(all 0) equals h at every input with a
single 1, and h(all 1) equals h at every input with a single 0. For count-only commits with profile h0..hn that is
h0 = h1 and h(n-1) = hn.

## Setup

Five parties; all 62 non-constant count-only profiles split into 14 insensitive and 48 not (`run.py --quick`). Scored:
all 14 insensitive; 10 of the 48 others (seed 2812); 6 random non-count-only insensitive tables (seed 2812). 30 commits.

## Results

| five-party sample | commits | bind (some tie choice) | bind (every tie choice) | bind (default choice) |
|---|---:|---:|---:|---:|
| count-only, insensitive | 14 | 0 | 0 | 0 |
| count-only, not insensitive | 10 | 10 | 6 | 8 |
| non-count-only, insensitive | 6 | 0 | 0 | 0 |

| hypothesis | verdict |
|---|---|
| H1: counts 256 / 4 (three-party), 62 / 14 / 48 (five-party count-only) | SUPPORTED |
| H2: 0 of 14 insensitive count-only commits bind | SUPPORTED (0 of 14) |
| H3: at least 9 of 10 sampled non-insensitive count-only commits bind | SUPPORTED (10 of 10) |
| H4: 0 of 6 non-count-only insensitive commits bind | SUPPORTED (0 of 6) |
| H5: no Φ above 5.0 | SUPPORTED (largest 0.2451) |
| H6: every binding count-only commit binds by default too | **REFUTED** (8 of 10; the other two bind only under another tie choice) |

## Post hoc (found after H1-H6 were scored; descriptions, not tests)

From `posthoc.py` and `results/posthoc.json`:

- Stored three-party results (all 256 tables, in-sample): insensitive on both sides 4 tables, 0 bind; on one side only
  56, 8 bind; on neither 196, 52 bind.
- Stored four-party results (all 65,536 tables, in-sample): both sides 256, 0 bind; one side only 7,680, 512 bind
  (260 under every tie choice); neither 57,600, 7,424 bind (380 under every tie choice).
- Five-party sample: 9 of the 10 count-only commits that are not insensitive are insensitive on exactly one side, and all
  9 bind, so one-sided insensitivity does not stop binding.
- Binding five-party Φ values (under some tie choice): 0.053679 (2), 0.0625 (1), 0.072874 (3), 0.140052 (3), 0.245112 (1).
  The four-party count-only commits reached up to 4.0; those were the AND-type extremes, which were not in this random sample.
- Four of the 10 binding five-party count-only commits are tie-dependent (bind under some, not every, tie choice).

## What it means

Across three, four and five parties, no commit that ignores a single party's change of mind from a unanimous input
(on both the all-0 and all-1 sides) has ever bound: 0 of 4 (three parties), 0 of 256 (four) and 0 of 20 sampled (five),
and for count-only commits the rule picks out exactly the non-binders at three and four parties (all of them) and
in the five-party sample. The three- and four-party agreements were found before the predictions; only the
five-party agreement is a test, and it is a sample, not a census (24 of 62 count-only profiles and 6 of the
about 4 million (2^22) insensitive tables, nearly all not count-only). The rule is sufficient, not necessary: many commits that fail it
also do not bind. No derivation of why is given.
