# Findings: Surgical Directed-Edge Lesions on Six Triadic Forms (IIT 4.0 2026)

- **PyPhi:** `wmayner/pyphi` `main` `929093f0d152741ae2c10ad6af809eaf34753a51`; formalism `IIT_4_0_2026`; ε = 0.05.
- **Edge cut u→v:** column v of the state-by-node TPM is averaged over u ∈ {0, 1} with 0.5/0.5, so v becomes independent of u and keeps its dependence on its other parents. The cm is the exact minimal cm inferred from the post-cut TPM.
- **Triads:** ORACY = `oracy_ring` (W′=C, S′=W, C′=S); LITERACY = `literacy_moderator` (W′=C∧S, S′=S, C′=W∧S); AND, XOR, MAJ, W_AND_NOT_C with W′=C′=S.
- **Active edges:** ORACY has W→S, S→C, C→W. LITERACY has S→W, S→C, W→C, C→W. AND, XOR and W_AND_NOT_C have W→S, C→S, S→W, S→C. MAJ adds S→S. Direct human–human edges W→C and C→W exist only in LITERACY (ORACY has only C→W). Only active edges are cut; a paired cut that includes an inactive edge reduces to the active edge(s) in the pair (see column "active edges cut").
- **Macro:** strict TRUE_MACRO = maximal macro complex is multi-node and φ_macro > φ_micro + 1e-6; lenient also counts TIED_UNRESOLVED states whose best record is multi-node and above micro (Wave 109). Δφ_s = E_π[φ_macro candidate − φ_micro].
- **Actual shares:** α of each causal link split equally among its mechanism nodes.

## Results (54 systems)

| Triad | Condition | Active edges cut | E_π[φ_s] | E_π[Φ] | E_π[D] | E_π[R] | E_π[φ_macro] | TM strict | TM lenient | Δφ_s | W/S/C % |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| ORACY | `intact` | - | 0.22200 | 3.2989 | 3.00 | 1.50 | 0.2363 | 37.5% | 37.5% | 0.0143 | 33.3/33.3/33.3 |
| ORACY | `cut_W->S` | W->S | 0.00000 | 0.8797 | 1.00 | 0.00 | 0.0000 | 0.0% | 0.0% | 0.0000 | 25.0/25.0/50.0 |
| ORACY | `cut_S->C` | S->C | 0.00000 | 0.8797 | 1.00 | 0.00 | 0.0000 | 0.0% | 0.0% | 0.0000 | 50.0/25.0/25.0 |
| ORACY | `cut_C->W` | C->W | 0.00000 | 0.8797 | 1.00 | 0.00 | 0.0000 | 0.0% | 0.0% | 0.0000 | 25.0/50.0/25.0 |
| ORACY | `pair_data_ingestion` | W->S | 0.00000 | 0.8797 | 1.00 | 0.00 | 0.0000 | 0.0% | 0.0% | 0.0000 | 25.0/25.0/50.0 |
| ORACY | `pair_recommendation_output` | S->C | 0.00000 | 0.8797 | 1.00 | 0.00 | 0.0000 | 0.0% | 0.0% | 0.0000 | 50.0/25.0/25.0 |
| ORACY | `pair_direct_human_contact` | C->W | 0.00000 | 0.8797 | 1.00 | 0.00 | 0.0000 | 0.0% | 0.0% | 0.0000 | 25.0/50.0/25.0 |
| ORACY | `pair_isolate_W` | W->S | 0.00000 | 0.8797 | 1.00 | 0.00 | 0.0000 | 0.0% | 0.0% | 0.0000 | 25.0/25.0/50.0 |
| ORACY | `pair_isolate_C` | S->C | 0.00000 | 0.8797 | 1.00 | 0.00 | 0.0000 | 0.0% | 0.0% | 0.0000 | 50.0/25.0/25.0 |
| LITERACY | `intact` | - | 0.00000 | 4.5863 | 3.34 | 8.99 | 0.1110 | 0.0% | 0.0% | 0.1110 | 24.7/50.5/24.7 |
| LITERACY | `cut_S->W` | S->W | 0.00000 | 2.6917 | 2.93 | 3.47 | 0.1902 | 50.0% | 50.0% | 0.1902 | 20.2/55.2/24.5 |
| LITERACY | `cut_S->C` | S->C | 0.00000 | 2.6917 | 2.93 | 3.47 | 0.1902 | 50.0% | 50.0% | 0.1902 | 24.5/55.2/20.2 |
| LITERACY | `cut_W->C` | W->C | 0.00000 | 2.3108 | 1.93 | 2.41 | 0.0740 | 0.0% | 0.0% | 0.0740 | 18.6/58.4/23.0 |
| LITERACY | `cut_C->W` | C->W | 0.00000 | 2.3108 | 1.93 | 2.41 | 0.0740 | 0.0% | 0.0% | 0.0740 | 23.0/58.4/18.6 |
| LITERACY | `pair_recommendation_output` | S->W, S->C | 0.00000 | 2.8452 | 3.00 | 3.00 | 0.1605 | 16.5% | 16.5% | 0.1605 | 23.0/53.9/23.0 |
| LITERACY | `pair_direct_human_contact` | W->C, C->W | 0.00000 | 1.4574 | 0.99 | 0.99 | 0.0740 | 0.0% | 0.0% | 0.0740 | 13.6/72.8/13.6 |
| LITERACY | `pair_isolate_W` | S->W | 0.00000 | 2.6917 | 2.93 | 3.47 | 0.1902 | 50.0% | 50.0% | 0.1902 | 20.2/55.2/24.5 |
| LITERACY | `pair_isolate_C` | S->C | 0.00000 | 2.6917 | 2.93 | 3.47 | 0.1902 | 50.0% | 50.0% | 0.1902 | 24.5/55.2/20.2 |
| AND | `intact` | - | 0.01482 | 4.1230 | 3.15 | 4.81 | 0.0498 | 16.4% | 34.5% | 0.0790 | 27.4/45.3/27.4 |
| AND | `cut_W->S` | W->S | 0.00000 | 1.1992 | 1.95 | 1.95 | 0.3446 | 100.0% | 100.0% | 0.3446 | 21.0/49.3/29.7 |
| AND | `cut_C->S` | C->S | 0.00000 | 1.1992 | 1.95 | 1.95 | 0.3446 | 100.0% | 100.0% | 0.3446 | 29.7/49.3/21.0 |
| AND | `cut_S->W` | S->W | 0.00000 | 1.3009 | 1.92 | 1.92 | 0.0739 | 36.9% | 36.9% | 0.0739 | 10.2/46.3/43.5 |
| AND | `cut_S->C` | S->C | 0.00000 | 1.3009 | 1.92 | 1.92 | 0.0739 | 36.9% | 36.9% | 0.0739 | 43.5/46.3/10.2 |
| AND | `pair_data_ingestion` | W->S, C->S | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.0000 | 0.0% | 0.0% | 0.0000 | 25.4/49.1/25.4 |
| AND | `pair_recommendation_output` | S->W, S->C | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.0000 | 0.0% | 0.0% | 0.0000 | 29.3/41.5/29.3 |
| AND | `pair_isolate_W` | W->S, S->W | 0.00000 | 1.4001 | 2.00 | 2.00 | 0.3446 | 100.0% | 100.0% | 0.3446 | 0.0/50.0/50.0 |
| AND | `pair_isolate_C` | C->S, S->C | 0.00000 | 1.4001 | 2.00 | 2.00 | 0.3446 | 100.0% | 100.0% | 0.3446 | 50.0/50.0/0.0 |
| XOR | `intact` | - | 0.20091 | 2.3227 | 1.91 | 1.78 | 0.3517 | 90.5% | 90.5% | 0.1508 | 25.3/49.4/25.3 |
| XOR | `cut_W->S` | W->S | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.0000 | 0.0% | 0.0% | 0.0000 | 25.4/49.1/25.4 |
| XOR | `cut_C->S` | C->S | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.0000 | 0.0% | 0.0% | 0.0000 | 25.4/49.1/25.4 |
| XOR | `cut_S->W` | S->W | 0.00000 | 0.5498 | 1.00 | 0.50 | 0.0000 | 0.0% | 0.0% | 0.0000 | 12.5/50.0/37.5 |
| XOR | `cut_S->C` | S->C | 0.00000 | 0.6598 | 1.00 | 1.00 | 0.0000 | 0.0% | 0.0% | 0.0000 | 37.5/50.0/12.5 |
| XOR | `pair_data_ingestion` | W->S, C->S | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.0000 | 0.0% | 0.0% | 0.0000 | 25.4/49.1/25.4 |
| XOR | `pair_recommendation_output` | S->W, S->C | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.0000 | 0.0% | 0.0% | 0.0000 | 25.0/50.0/25.0 |
| XOR | `pair_isolate_W` | W->S, S->W | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.0000 | 0.0% | 0.0% | 0.0000 | 0.0/50.0/50.0 |
| XOR | `pair_isolate_C` | C->S, S->C | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.0000 | 0.0% | 0.0% | 0.0000 | 50.0/50.0/0.0 |
| MAJ | `intact` | - | 0.05550 | 13.6016 | 5.21 | 43.93 | 0.0864 | 9.5% | 9.5% | 0.0309 | 25.4/49.2/25.4 |
| MAJ | `cut_W->S` | W->S | 0.00000 | 2.5646 | 2.68 | 6.04 | 0.3886 | 100.0% | 100.0% | 0.3886 | 16.3/56.5/27.1 |
| MAJ | `cut_C->S` | C->S | 0.00000 | 2.5646 | 2.68 | 6.04 | 0.3886 | 100.0% | 100.0% | 0.3886 | 27.1/56.5/16.3 |
| MAJ | `cut_S->W` | S->W | 0.00000 | 2.7740 | 2.68 | 6.04 | 0.1675 | 50.0% | 50.0% | 0.1675 | 10.5/54.3/35.2 |
| MAJ | `cut_S->C` | S->C | 0.00000 | 2.9896 | 2.68 | 6.04 | 0.1675 | 50.0% | 50.0% | 0.1675 | 35.2/54.3/10.5 |
| MAJ | `pair_data_ingestion` | W->S, C->S | 0.00000 | 0.2915 | 0.75 | 0.00 | 0.3886 | 0.0% | 0.0% | 0.3886 | 21.0/58.1/21.0 |
| MAJ | `pair_recommendation_output` | S->W, S->C | 0.00000 | 0.4372 | 0.75 | 0.75 | 0.0370 | 0.0% | 0.0% | 0.0370 | 21.9/56.2/21.9 |
| MAJ | `pair_isolate_W` | W->S, S->W | 0.00000 | 3.0049 | 2.68 | 6.04 | 0.3886 | 100.0% | 100.0% | 0.3886 | 0.0/60.6/39.4 |
| MAJ | `pair_isolate_C` | C->S, S->C | 0.00000 | 3.0049 | 2.68 | 6.04 | 0.3886 | 100.0% | 100.0% | 0.3886 | 39.4/60.6/0.0 |
| W_AND_NOT_C | `intact` | - | 0.00000 | 1.2330 | 2.00 | 1.87 | 0.2284 | 95.2% | 95.2% | 0.2284 | 28.3/48.7/23.0 |
| W_AND_NOT_C | `cut_W->S` | W->S | 0.00000 | 0.8271 | 1.95 | 0.00 | 0.3446 | 100.0% | 100.0% | 0.3446 | 20.7/49.3/30.0 |
| W_AND_NOT_C | `cut_C->S` | C->S | 0.00000 | 1.1992 | 1.95 | 1.95 | 0.3446 | 100.0% | 100.0% | 0.3446 | 29.7/49.3/21.0 |
| W_AND_NOT_C | `cut_S->W` | S->W | 0.00000 | 0.7383 | 1.68 | 0.00 | 0.0812 | 11.7% | 11.7% | 0.0812 | 16.1/45.6/38.4 |
| W_AND_NOT_C | `cut_S->C` | S->C | 0.00000 | 1.3009 | 1.92 | 1.92 | 0.0739 | 36.9% | 36.9% | 0.0739 | 43.5/46.3/10.2 |
| W_AND_NOT_C | `pair_data_ingestion` | W->S, C->S | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.0000 | 0.0% | 0.0% | 0.0000 | 25.4/49.1/25.4 |
| W_AND_NOT_C | `pair_recommendation_output` | S->W, S->C | 0.00000 | 0.0000 | 0.00 | 0.00 | 0.0000 | 0.0% | 0.0% | 0.0000 | 29.3/41.5/29.3 |
| W_AND_NOT_C | `pair_isolate_W` | W->S, S->W | 0.00000 | 0.8447 | 2.00 | 0.00 | 0.3446 | 100.0% | 100.0% | 0.3446 | 0.0/50.0/50.0 |
| W_AND_NOT_C | `pair_isolate_C` | C->S, S->C | 0.00000 | 1.4001 | 2.00 | 2.00 | 0.3446 | 100.0% | 100.0% | 0.3446 | 50.0/50.0/0.0 |

## Achilles' heel ranking (single-edge cuts)

| Triad | Largest φ_s drop | Largest TRUE_MACRO drop | Single cuts eliminating TRUE_MACRO |
|---|---|---|---|
| ORACY | W->S | W->S | W->S, S->C, C->W |
| LITERACY | S->W | W->C | W->C, C->W |
| AND | W->S | S->W | none |
| XOR | W->S | W->S | W->S, C->S, S->W, S->C |
| MAJ | W->S | S->W | none |
| W_AND_NOT_C | W->S | S->W | none |

## Interpretation

1. **Every single active directed-edge cut drives E_π[φ_s] to 0** in all six triads: removing one directed link makes the micro system reducible on average.
2. **Micro integration and macro co-option come apart.** In AND and MAJ, cutting one input edge to the mediator (W→S or C→S) raises TRUE_MACRO from 16.4% (AND) and 9.5% (MAJ) to 100%, even though φ_s falls to 0. LITERACY, with 0% TRUE_MACRO intact, gains 50.0% TRUE_MACRO when either S→W or S→C is cut. Partial disconnection can therefore *increase* macro-level co-option.
3. **Single cuts eliminate TRUE_MACRO only in some forms.** ORACY: any of its three edges (37.5% → 0%). XOR: any of its four edges (90.5% → 0%). LITERACY: either direct human–human edge W→C or C→W (Φ 4.5863 → 2.3108, TRUE_MACRO stays 0%). In AND, MAJ and W_AND_NOT_C no single cut removes TRUE_MACRO; the output-side cuts S→W and S→C reduce it most in W_AND_NOT_C (95.2% → 11.7% and 36.9%).
4. **Paired cuts.** Data-ingestion and recommendation-output cuts drive Φ and TRUE_MACRO to 0 in AND, XOR and W_AND_NOT_C; in MAJ they leave Φ 0.2915 and 0.4372 but TRUE_MACRO 0%. Isolating one human (cut(W→S, S→W) or cut(C→S, S→C)) leaves TRUE_MACRO at 100% in AND, MAJ and W_AND_NOT_C, but 0% in XOR.
5. **XOR input cut removes both inputs.** Averaging XOR(W, C) over W gives 0.5 regardless of C, so cut(W→S) makes S independent of both inputs and Φ = 0 (cm after cut has no inputs to S). This is a property of XOR marginalization, not an implementation error.

## PyPhi 2.0 audit: cm over-specification (Bug #28 / Wave 107 class)

Passing `cm=np.ones((3,3))` instead of the exact minimal cm changes Φ in 3 of 54 systems (φ_s unchanged):
- XOR `cut_S->W`: max |ΔΦ| = 0.2199, max |Δφ_s| = 0.0000
- MAJ `intact`: max |ΔΦ| = 2.0352, max |Δφ_s| = 0.0000
- MAJ `cut_S->W`: max |ΔΦ| = 0.5132, max |Δφ_s| = 0.0000

- XOR cut(S→W) and cut(S→C) are exact W↔C mirrors, yet with minimal cm they give E_π[Φ] 0.5498 vs 0.6598; with the full cm both give 0.6598. At state (0,1,0) the minimal-cm cut(S→W) has 0 relations (Φ 0.43985) while its mirror has 1 relation (Φ 0.659775). This matches the known W↔C swap relation asymmetry logged in Wave 104 (`repros/repro_wave104_one_sided_broadcast_swap_relation_asymmetry.py`), here triggered by cm specification.
- MAJ cut(S→W) vs cut(S→C) are also exact mirrors: E_π[Φ] 2.7740 vs 2.9896 with minimal cm; full cm gives 2.9896 for both.
- MAJ intact: full cm lowers Φ at (1,1,0) and (0,1,1) from 2.91494 to 0.879699.
- No crashes, non-finite values or other exceptions: 0 issues logged. No new PyPhi 2.0 bug beyond these known classes.
