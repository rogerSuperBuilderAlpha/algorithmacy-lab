# parity_party_memory — findings

Hypotheses: [`hypotheses.md`](hypotheses.md), commit fc758c20, pushed before `run.py` existed.
Every number below is in [`results/run_output.txt`](results/run_output.txt),
[`results/summary_output.txt`](results/summary_output.txt) and [`results/results.json`](results/results.json)
(`python -m org_frontier.studies.parity_party_memory.run --write`, then `... .summarize`; PyPhi b78d0e342).

**Forms.** W, S, C. Mediator `S' = m(W, C)`, m in {XOR, XNOR, AND}. Each party reads S and its own last
bit through any of the 16 two-input rules: `W' = h_W(S, W)`, `C' = h_C(S, C)`. 768 forms, deterministic
and with flip noise η = 0.1 on every node.

**Control C1: PASS.** AND copy/copy 2.000000 (core W+S+C); XOR and XNOR copy/copy 0.500000; AND
toggle/toggle 2.000000; AND copy/toggle 0.

| | verdict | what the run shows |
|---|---|---|
| H1 a party must read S | **SUPPORTED** | every form with a party that ignores S has whole Φ 0, all mediators, both settings |
| H2 parity ceiling 0.5 holds with memory | **REFUTED** | 64 XOR forms reach whole Φ 1.000000 |
| H3 XOR and XNOR are one mediator | **SUPPORTED** | after mapping h(S, o) to h(NOT S, o), all 256 pairs match in both settings |
| H4 parity tolerates memory | **REFUTED** | 44 of the 144 XOR pairs where both parties read S have whole Φ 0 |
| H5 noise does not rescue | **SUPPORTED** | no form with deterministic whole Φ 0 is above 0 at η = 0.1 |

## What it shows

**Deterministic whole Φ, the 144 pairs where both parties read S:**

| mediator | 0 | 0.333333 | 0.5 | 1.0 | 2.0 |
|---|---|---|---|---|---|
| XOR | 44 | 4 | 32 | 64 | – |
| XNOR | 44 | 4 | 32 | 64 | – |
| AND | 112 | – | – | – | 32 |

1. **Memory can double a parity triad's Φ, but then a pair is the tighter unit.** In all 64 forms with
   whole Φ 1.000000 the maximal complex is a two-node pair (S+C or W+S) with Φ 2.000000. The only XOR
   forms whose core is the full triad are 8 forms, all at 0.500000.
2. **Mixing copy-like and toggle-like parties is what does it.** With the four simple rules (copy, invert,
   toggle = S XOR own, untoggle = NOT(S XOR own)): both parties copy-like (copy/invert) or both toggle-like
   (toggle/untoggle) gives 0.500000 with core W+S+C; one of each gives 1.000000 with core a pair at 2.000000.
3. **Parity is more forgiving than AND, not immune.** Under AND, 112 of 144 pairs break to 0; under XOR,
   44 of 144 do.
4. **With noise (η = 0.1):** the 64 doubled forms all fall to 0.618190; the other 36 nonzero XOR forms spread over
   0.260181–0.408856. 0.618190 and 0.376945 are the same values #1407's platform-competency triad reported
   under its XOR arbiter. Under AND, 30 forms give 1.155438 and 2 give 1.069850.
5. **0.333333 (not pre-registered):** 4 XOR forms, each with a party using an AND/NOR-type memory rule;
   their maximal complex is the single node C (self-loop) at 1.000000.

## Limits

Three nodes, one noise level, mediators read only the two parties (no mediator memory; see
`three_input_mediator`).
