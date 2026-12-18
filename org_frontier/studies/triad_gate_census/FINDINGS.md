# triad_gate_census — findings

Hypotheses: [`hypotheses.md`](hypotheses.md), fixed on 7 Dec 2026 in commit 6de980c0 before `run.py`
existed, and pushed unchanged as the first commit of this branch. Every number below is in
[`results/run_output.txt`](results/run_output.txt) and [`results/results.json`](results/results.json)
(`python -m org_frontier.studies.triad_gate_census.run --write`, PyPhi b78d0e342).

**Forms.** 64 three-node triads: mediator `S' = f(W, C)` for all 16 two-input gates, and each
party reads S straight or inverted. Deterministic and with flip noise η = 0.1 on every node.

**Control C1: PASS.** AND with straight readouts: whole Φ 2.000000, core W+S+C. Veto
(`W AND NOT C`): whole Φ 0, core W+S at 2.000000. XNOR: whole Φ 0.500000. These match the
coordination-logic atlas (D1, D9, A22).

| | verdict | what the run shows |
|---|---|---|
| H1 relabeling invariance | **SUPPORTED** | 7 classes (six of 8 forms, one of 16); whole Φ, core Φ and core size are equal inside every class, in both settings |
| H2 a gate must read both parties | **SUPPORTED** | all 24 one-input or constant forms have whole Φ 0, in both settings |
| H3 parity rule, with the dropped party | **REFUTED** | the rule itself held on all 32 AND-type forms (below); the clause naming which party drops out failed |
| H4 parity gates all alike | **SUPPORTED** | all 8 XOR/XNOR forms: whole Φ 0.500000, core W+S+C, 4 irreducible states. hypotheses.md said 16 forms; 2 gates × 4 readouts is 8 |
| H5 noise does not rescue a mismatch | **SUPPORTED** | at η = 0.1 all 16 matched forms have whole Φ 1.155438; all 16 mismatched forms have whole Φ 0 |

## The rule that held

Write an AND-type gate (true on exactly one or exactly three input pairs) as
`f = σ ⊕ ((W ⊕ a) ∧ (C ⊕ b))`, and each party's readout as p (0 straight, 1 inverted). Let
`u = p_W ⊕ a ⊕ σ` and `v = p_C ⊕ b ⊕ σ`: the count, mod 2, of sign flips around each party's loop.

- **u = v (16 forms):** whole Φ 2.000000 and core W+S+C, deterministic; 1.155438 at η = 0.1.
- **u ≠ v (16 forms):** whole Φ 0 in both settings; the best part is a two-node pair, Φ 2.000000.

A mediator gate that inverts one party's input binds the triad only if the flips around the two
parties' loops agree. The atlas's two unexplained misses, D1 (veto) and D4 (implication), are both
u ≠ v forms.

## Why H3 failed

H3 also said the party whose number is 1 is the one left out. That is not a property of the form.
The run checks the maximal complex at every reachable state: in **all 16** mismatched forms, both
W+S and S+C are two-node complexes with Φ 2.000000, at different states. Which pair the run
reports as "the core" is set by the order states are visited. The dropped party is a tie.

## Limits

Three nodes; one noise level, the same on all nodes. Parties only copy (or invert) S; parties with
memory were not tried.
