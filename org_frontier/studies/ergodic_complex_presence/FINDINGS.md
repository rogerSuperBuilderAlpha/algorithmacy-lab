# ergodic_complex_presence — findings

**Verdict: NO_PRESENCE_LINK.** On 3,000 fresh three-node forms with self-input, the reading
taken from this morning's two studies did not survive as a whole. One part held: the mediator's
place in the complex barely moves attractor count (H2). The main part could not be tested: only
13 of 3,000 forms have no complex, under the pre-set floor of 30, so H1 counts as refuted. Φ's
rank links to ergodic richness were weaker here and fell under the 0.20 margin (H3, H4 refuted).

Hypotheses committed alone in `8f696fe9` before `study.py` existed. 3,000 forms (2,999 distinct)
computed in 158.23 s with 3 workers. Gate passed (memoryless triadic Φ = 2, core WSC; sticky
dyadic Φ = 0). `--ci` recomputes 30 rows from scratch: 30/30 match.

## Results

| | value |
|---|---:|
| forms with a complex / without | 2,987 / 13 |
| S in core / complex with S out | 1,718 / 1,269 |
| triadic (whole-form Φ > 0) | 1,701 |
| mean attractors: has complex / none | 1.8393 / 1.1538 (diff 0.6855) |
| mean attractors among forms with a complex: S in / S out | 1.8906 / 1.7699 (diff 0.1207) |
| ρ(Φ, basin entropy) | 0.1259 (p 0.0005) |
| ρ(Φ, attractor count) | 0.1955 (p 0.0005) |

## Hypotheses

| hypothesis | result |
|---|---|
| H1 has-complex forms ≥ 0.5 more attractors, p < 0.05 | **REFUTED** — untestable: 13 no-complex forms, under the floor of 30 (raw diff 0.6855, no p computed) |
| H2 among forms with a complex, \|S in − S out\| < 0.25 | **SUPPORTED** (0.1207) |
| H3 ρ(Φ, entropy) ≥ 0.20 | **REFUTED** (0.1259) |
| H4 ρ(Φ, count) ≥ 0.20 | **REFUTED** (0.1955) |

The prediction (all four hold) failed on H1, H3 and H4.

## Reading

With self-input allowed, almost every form has some complex, so "has a complex or not" stops
splitting the family and cannot explain much there. The finding that does replicate is the
negative one from B4: once a form has a complex, whether the mediator belongs to it changes the
attractor count by about a tenth of an attractor. The Φ–richness rank link that was 0.35–0.38 on
the no-self-input family (PR #1362) is positive here but weaker (0.13–0.20), so that link depends
on the family.

## Limits

One random sample (seed 13). Three nodes. The no-complex group is too small to read. The
13 no-complex forms have 1 attractor (11 forms) or 2 (2 forms) — descriptive only, from
`results/forms.csv`. No organization is measured.

## Reproduce

```
python org_frontier/studies/ergodic_complex_presence/study.py --compute --jobs 3   # ~3 min
python org_frontier/studies/ergodic_complex_presence/study.py --ci                 # ~8 s
```

Output of the `--ci` run: `results/analyze_output.txt`.
