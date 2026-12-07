# quorum_shared_block — hypotheses (fixed before computing Φ)

**Question.** In `quorum_pair_errors` (#1364), a three-party majority hub returned to Φ = 0 when
two of its three readings shared every error. A post hoc check showed why: the update became a
clean majority followed by an output slip. Does that rule carry over to five parties? Which
shared blocks zero a 3-of-5 majority, and what happens to the other quotas?

**Forms (fixed).** Five-party unit-weight hubs from Probe 457 (`table_of((1,1,1,1,1), q)`,
`labels_for(5)`, `cm_numeric`), quota q ∈ {1, 2, 3, 4, 5}. Node 0 is S; P1..P5 copy the actual S.

**Error model (fixed).** η = 0.2. The readings of P1..Pk (a block of size k) share one coin: with
probability η all k flip, otherwise none. The other 5 − k readings flip independently with
probability η. k ∈ {0, 2, 3, 4, 5}. Grid: 5 quotas × 5 blocks = 25 cases.

**Design step done before writing this file (no Φ computed).** I checked which cases make the
update equal a clean q-of-5 quorum plus an independent output slip, i.e.
P(S′ = 1 | x) = η + (1 − 2η)·quorum(x) for all 32 inputs. Only q = 3 with k = 4 and k = 5 do.
`run.py` recomputes and prints this check.

**Readings.** As in #1364: whole-system Φ = max over reachable states (`classify`); maximizing
cores from `new_big_phi.maximal_complex`.

**Controls (abort if any fails).** C1: Probe 457 `gate_c1`. C2: at k = 0, the TPM equals
`input_tpm(table, 5, 0.2)` entrywise (1e-12). Also, 3-of-5 whole Φ = 0.004260 (±5e-7), the
value `five_six_node_quorum_ties` reports on main for independent noise at e = 0.2.

## H1 — the output-slip cases read zero

3-of-5 with k = 4 and with k = 5: whole Φ ≤ PHI_EPS.

## H2 — a block of two or three is not enough

3-of-5 with k ∈ {0, 2, 3}: whole Φ > PHI_EPS in each.

## H3 — the rule is "at most one independent reading"

H1 and H2 both hold. Then a five-party majority needs four of its five readings to share errors
before it zeroes, just as a three-party majority needs two of three.

## H4 — other quotas stay positive

For q ∈ {1, 2, 4, 5}, whole Φ > PHI_EPS at every k.

## H5 — duality

|Φ(q, k) − Φ(6 − q, k)| ≤ 1e-6 for every q and k.

## H6 — majority never binds the full group

No maximizing core of 3-of-5 is {S, P1..P5} in any case.

## Prediction

H1, H2, H3, H5 and H6 hold. H4 is the least sure: I have not checked whether k = 5 keeps OR and
AND positive at five parties (at three parties it did, in #1361).
