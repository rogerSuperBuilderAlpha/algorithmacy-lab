# Switch drivers: is the R1 gain about R1, or about the switch no longer being a twin of R1? (fifth candidate)

Fixed before this study's computation.

## Gap

`gate_census_r1` found that driving the switch from the reader R1 (G' = R1) instead of the platform (G' = P)
keeps the same 28 of 48 forms non-zero but raises 16 values: 4 single-odd AND/OR forms from 0.415037 to
0.830075 and 12 XOR-platform forms from 0.5 to 2.0. Four explanations were pre-registered and refuted:
extra delay (`switch_delay`), loop membership (`switch_loop_member`), copying an echo the platform reads
(`echo_switch`) and reachable states (`switch_reachability`). The `gate_census_r1` backlog still lists the
census with the switch driven by R2 or C1, which has never been run.

## Fifth candidate (label: CANDIDATE, pre-registered here, not yet tested anywhere)

Model (as `gate_census`): five nodes P, R1, R2, C1, G; platform P' = AND/OR/XOR of (R1, R2); R1' = P;
R2' = C1; C1' = f(P, G) for all 16 truth tables f (bit 2·P + G); switch G' = driver.

When the driver is P, R1 and G both copy P, so they are exact twins: at every reachable state R1 = G, and the
group contains two parts that always say the same thing. Redundant twins make a cut that separates them cheap.
When the driver is R1, G copies what R1 held a step earlier, so the twins are broken (G lags R1).

Candidate: the gain is not about R1 as such. It appears whenever the switch is not a twin of R1, so any other
driver (R2 or C1) should give the same gain as R1.

Disclosure: before writing this I looked at one single state-level probe of AND_g04 (cut and the cause and
effect sides) while scoping the study. It showed the minimum cut changing from 2 parts to 3 parts and the
cause side rising above the effect side under G' = R1. No census value for R2 or C1 drivers has been computed
or seen.

## Model for this study

The 48 forms of `gate_census`, with drivers R2 (G' = R2) and C1 (G' = C1), exact IIT 4.0 full-group φ in
every reachable state (a state with at least one predecessor); whole Φ is the maximum over reachable states,
the same definition as `gate_census` (the control in `switch_reachability` showed this reproduces all 96
published values). Reference values for drivers P and R1 are the published `gate_census` and
`gate_census_r1` results. The quick check recomputes two forms under driver P and R1 as a control.

## Outcomes (threshold 1e-6)

Let X be the 12 XOR-platform forms with non-zero whole Φ under driver P (value 0.5 there), and S the 4
single-odd AND/OR forms (AND_g04, AND_g11, OR_g02, OR_g13; value 0.415037 under driver P).

- H1 (mechanical): under driver P, R1 = G at every reachable state of all 48 forms; under driver R1 there is
  a reachable state with R1 ≠ G in at least 40 of 48 forms.
- H2 (twin candidate, R2): under G' = R2, at least 10 of the 12 forms in X have whole Φ = 2.0.
- H3 (twin candidate, C1): under G' = C1, at least 10 of the 12 forms in X have whole Φ = 2.0.
- H4 (twin candidate, R2): under G' = R2, all 4 forms in S have whole Φ = 0.830075.
- H5 (twin candidate, C1): under G' = C1, all 4 forms in S have whole Φ = 0.830075.
- H6 (robust pattern): for each of the drivers R2 and C1, at least 40 of the 48 forms have the same zero or
  non-zero whole Φ as under driver P.

The candidate is SUPPORTED if H2–H5 all hold, REFUTED if at least two of H2–H5 fail, and MIXED otherwise.
