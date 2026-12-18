# onset_equation_out_of_sample (FS-45) — findings

Out-of-sample test of the "+1" input-noise onset equation from #1476. Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0…0), PyPhi `1.2.1.dev1470+gb78d0e342`
(pin `b78d0e342`), `/workspace/obgs-venv`, **`graphillion` is a one-file stub** (system Φ does not use it), at most 2 workers, every PyPhi value cached to disk.
Hypotheses and call rules committed first (`b4572433`, predictions to 9 decimals for all 52 tables); `study.py` pushed before the run (`55b16c6e`).

## Answer

**On the 42 tables whose voters all feed the hub, the equation predicted the onset to within 5e-6 every time (42 of 42).** On the 10 tables with a voter the rule ignores, there is no onset at all:
Φ is exactly 0 at every probe, because the system is reducible. By my own pre-registered rule the overall verdict is therefore **REFUTED** (42 of 52 = 80.8 %, below the 90 % line). I did not
predict that failure (H5 said those tables would match their known onsets); I had only flagged it as a possible binding-event problem.

**Scores (pre-registered, literal): H1 REFUTED, H2 REFUTED, H3 REFUTED, H4 SUPPORTED, H5 REFUTED.** Pre-registered separate tallies: non-dummy tables R1 42/42, R2 42/42, R3 42/42, R4 42/42; dummy tables R1 0/10.

- **R1 (probe pair straddles the prediction):** Φ(η\*−5e-6) ≥ −1e-9 and Φ(η\*+5e-6) < −1e-9. 42 of 52; the 10 misses are the dummy-voter tables (Φ = 0 on both sides, PyPhi's `sia` returns no cause or effect: the system is reducible).
- **R2 (Φ just above the onset equals p1·log2(p1/f)):** 42 of 52; on the 42 the largest difference is 6.1e-16 (tolerance 1e-9).
- **R3 (specified effect state 0…0 below, 10…0 above):** 42 of 52, same 42.
- **R4 (no earlier negative at η\*−0.02):** 52 of 52 (for the dummy tables trivially, since Φ = 0 everywhere).
- **H5 (dummy tables match the known onsets):** REFUTED, 0 of 10.

Every table was run (none skipped by the time limit).

## The 42 tables (predicted vs bracket)

Probe pair is a width-1e-5 bracket centred on the prediction (this replaces a bisection from a 0.01 grid, see hypotheses.md; it requires the onset within 5e-6 of the prediction, so it is
stricter than the bisection criterion). Tables 1–42 in run order, weights as in hypotheses.md (voter-relabelling duplicates removed; "5v w11233q5" = weights 1,1,2,3,3 quota 5).

| # | table | f | predicted η\* | bracket tested (lo, hi] | Φ(lo) | Φ(hi) | result |
|---|---|---|---:|---|---:|---:|---|
| 1 | 5v w12345q7 | 19/32 | 0.475787368 | (0.475782368, 0.475792368] | +0.000167 | -0.053336 | inside |
| 2 | 5v w11133q4 | 11/16 | 0.447909148 | (0.447904148, 0.447914148] | +0.003177 | -0.102740 | inside |
| 3 | 5v w11224q4 | 11/16 | 0.446896349 | (0.446891349, 0.446901349] | +0.000944 | -0.102741 | inside |
| 4 | 5v w11222q4 | 19/32 | 0.477542119 | (0.477537119, 0.477547119] | +0.000468 | -0.053336 | inside |
| 5 | 5v w22233q6 | 17/32 | 0.492950526 | (0.492945526, 0.492955526] | +0.000212 | -0.018213 | inside |
| 6 | 5v w12234q4 | 25/32 | 0.416839986 | (0.416834986, 0.416844986] | +0.001432 | -0.147493 | inside |
| 7 | 5v w11113q3 | 21/32 | 0.456815002 | (0.456810002, 0.456820002] | +0.001057 | -0.086727 | inside |
| 8 | 5v w11222q3 | 25/32 | 0.425177330 | (0.425172330, 0.425182330] | +0.007373 | -0.147492 | inside |
| 9 | 5v w22334q7 | 9/16 | 0.485456592 | (0.485451592, 0.485461592] | +0.000376 | -0.035991 | inside |
| 10 | 5v w11233q5 | 9/16 | 0.484348645 | (0.484343645, 0.484353645] | +0.000202 | -0.035992 | inside |
| 11 | 5v w11223q3 | 13/16 | 0.407396855 | (0.407391855, 0.407401855] | +0.007310 | -0.160976 | inside |
| 12 | 5v w12234q6 | 9/16 | 0.484348645 | (0.484343645, 0.484353645] | +0.000202 | -0.035992 | inside |
| 13 | 5v w11225q5 | 19/32 | 0.471000459 | (0.470995459, 0.471005459] | +0.000390 | -0.053338 | inside |
| 14 | 5v w11222q2 | 29/32 | 0.350555490 | (0.350550490, 0.350560490] | +0.007116 | -0.193272 | inside |
| 15 | 5v w11233q3 | 27/32 | 0.385366443 | (0.385361443, 0.385371443] | +0.005549 | -0.173417 | inside |
| 16 | 5v w12233q4 | 3/4 | 0.433931324 | (0.433926324, 0.433936324] | +0.001904 | -0.133203 | inside |
| 17 | 5v w11123q4 | 19/32 | 0.475787368 | (0.475782368, 0.475792368] | +0.001556 | -0.053336 | inside |
| 18 | 5v w12335q7 | 17/32 | 0.491825485 | (0.491820485, 0.491830485] | +0.000049 | -0.018214 | inside |
| 19 | 5v w11235q5 | 21/32 | 0.452935753 | (0.452930753, 0.452940753] | +0.000380 | -0.086727 | inside |
| 20 | 5v w22345q8 | 17/32 | 0.492429505 | (0.492424505, 0.492434505] | +0.000137 | -0.018213 | inside |
| 21 | 5v w12235q5 | 23/32 | 0.436804492 | (0.436799492, 0.436809492] | +0.000616 | -0.118254 | inside |
| 22 | 4v w1122q3 | 5/8 | 0.466800115 | (0.466795115, 0.466805115] | +0.004191 | -0.070251 | inside |
| 23 | 5v w11133q3 | 25/32 | 0.406022841 | (0.406017841, 0.406027841] | +0.001136 | -0.147494 | inside |
| 24 | 5v w11123q3 | 3/4 | 0.426717458 | (0.426712458, 0.426722458] | +0.001881 | -0.133204 | inside |
| 25 | 5v w11234q5 | 5/8 | 0.466800115 | (0.466795115, 0.466805115] | +0.000533 | -0.070251 | inside |
| 26 | 5v w11223q4 | 21/32 | 0.460642216 | (0.460637216, 0.460647216] | +0.001020 | -0.086726 | inside |
| 27 | 5v w12234q5 | 11/16 | 0.451808471 | (0.451803471, 0.451813471] | +0.000952 | -0.102740 | inside |
| 28 | 5v w12223q4 | 23/32 | 0.442859999 | (0.442854999, 0.442864999] | +0.000706 | -0.118253 | inside |
| 29 | 5v w12233q5 | 21/32 | 0.460642216 | (0.460637216, 0.460647216] | +0.000320 | -0.086726 | inside |
| 30 | 5v w11224q5 | 9/16 | 0.483059540 | (0.483054540, 0.483064540] | +0.000446 | -0.035993 | inside |
| 31 | 5v w11114q4 | 17/32 | 0.489206103 | (0.489201103, 0.489211103] | +0.000062 | -0.018217 | inside |
| 32 | 4v w1113q3 | 9/16 | 0.479557807 | (0.479552807, 0.479562807] | +0.000506 | -0.035994 | inside |
| 33 | 5v w11122q3 | 23/32 | 0.442859999 | (0.442854999, 0.442864999] | +0.003981 | -0.118253 | inside |
| 34 | 5v w11334q6 | 17/32 | 0.491825485 | (0.491820485, 0.491830485] | +0.000049 | -0.018214 | inside |
| 35 | 4v w1223q4 | 9/16 | 0.483059540 | (0.483054540, 0.483064540] | +0.000452 | -0.035993 | inside |
| 36 | 5v w12334q6 | 5/8 | 0.469249350 | (0.469244350, 0.469254350] | +0.000461 | -0.070250 | inside |
| 37 | 5v w11124q4 | 5/8 | 0.463450167 | (0.463445167, 0.463455167] | +0.000546 | -0.070252 | inside |
| 38 | 5v w12225q6 | 17/32 | 0.491116977 | (0.491111977, 0.491121977] | +0.000055 | -0.018215 | inside |
| 39 | 5v w11335q6 | 19/32 | 0.473741438 | (0.473736438, 0.473746438] | +0.000394 | -0.053337 | inside |
| 40 | 5v w11134q4 | 23/32 | 0.431114187 | (0.431109187, 0.431119187] | +0.002371 | -0.118255 | inside |
| 41 | 5v w12245q6 | 21/32 | 0.457469775 | (0.457464775, 0.457474775] | +0.000409 | -0.086726 | inside |
| 42 | 5v w12223q5 | 19/32 | 0.477542119 | (0.477537119, 0.477547119] | +0.000468 | -0.053336 | inside |

At the upper end every one of the 42 has the S-alone cut as MIP, effect φ < 0 and cause φ > 0 (42 of 42). The 18 tables with η\* > 0.47 (flagged in advance as the likeliest to miss)
all passed; their Φ below the onset is as small as +4.9e-05, and above it as large as −0.018.

## The dummy-voter tables (#43–52)

Tables 43–52 have one to three voters the rule never looks at (for example (1,2,2,4) q4 = (2,1,1) q2 plus an ignored voter). The equation sees only p1 and f, so it predicts the same onset as the
rule without the extra voter (e.g. #44: 0.409062235, the 1-of-2 onset). PyPhi gives Φ = 0 at η\*±5e-6 and at η\*−0.02, and a coarse walk upward from η\* to 0.5 never finds a negative.
In these tables the hub receives no input from the ignored voter, so the whole system has a part that only reads from it and the system is reducible: Φ is 0 whatever η is. This matches binding-event
caveat 2 written in advance, but the prediction (H5) said the onsets would match, which was wrong. The equation is a statement about hubs whose every voter matters; it does not describe reducible systems.

## Scope and limits

- 52 tables = all weighted threshold rules with weights in {1,…,5}, 4 or 5 voters, 1/2 < f < 1, de-duplicated by table up to voter relabelling, after excluding the 14 tables bisected in #1460, #1472, #1476. Larger weights and six voters were not run.
- The onset is checked only at 1e-5 resolution (5e-6 around the prediction). Φ for a single state 0…0 only; high-quota tables follow by duality at 1…1 (not re-run).
- The probe pair does not by itself show there is no negative below the onset; R4 checks one point (η\*−0.02) per table.
- Many tables share an onset (the equation depends on the table only through its counts of yes outcomes by number of yes votes); the 42 are 42 distinct tables but fewer distinct predictions.

## Process, disclosed

- **Pre-run work:** enumeration and root-finding (no PyPhi on the tables) and 3 timing probes of two PyPhi evaluations each (listed in hypotheses.md) before the commit.
- **Miscount in hypotheses.md:** it says "17 of the 42 non-dummy tables" have η\* > 0.47; the correct count is 18 (counted from its own table). No prediction changes.
- **First run crashed** at table 43 (a reducible system returns no effect, and my code dereferenced it; `results/run_output_attempt1_crashed.txt`, tables 1–42 had finished and were cached,
  29–170 s per table at load ≈ 8–30). I patched `phi_at` to record reducible systems as Φ = 0 and reran with the same command; the rerun reused the 126 cached values, so its recorded per-table seconds
  are ≈ 0 (`results/run_output.txt`, `results/results.json`). The patch changes nothing for the 42 irreducible tables. No rule was changed after seeing results.
- The deadline was never reached (25 minutes allowed).

Reproduce: `python -m org_frontier.studies.onset_equation_out_of_sample.study --quick` (list of 52 tables with predictions, plus a 1of2 control against #1460 and one PyPhi check, seconds);
`--compute --jobs 2` for everything (about 20 minutes of compute at 2 workers on a loaded box, cached).
