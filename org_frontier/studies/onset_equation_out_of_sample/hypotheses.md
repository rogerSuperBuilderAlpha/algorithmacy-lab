# onset_equation_out_of_sample (FS-45) — hypotheses

Out-of-sample test of the "+1" input-noise onset equation derived in #1476 (FS-43). Committed before any PyPhi run on the tables below.

**Disclosure of what was run before this commit.** (1) Enumeration of tables and root-finding of the equation (no PyPhi). (2) Three timing probes
with exact PyPhi (two evaluations each, 1 ≤ cost ≤ 119 s) on 3 listed tables, run only to measure cost, at η = η\*∓0.01: (1,1,1,3) q3 [Φ(0.47) = +0.00073, Φ(0.49) = −0.01783],
(1,1,2,3,3) q5 [Φ(0.47) = +0.00039, Φ(0.49) = −0.02317], (1,1,1,2,2) q3 [Φ(0.43) = +0.00501, Φ(0.45) = −0.10368]. All three are consistent with the predictions below
(sign flip between those points) but are 0.02-wide, so they do not pre-empt the 1e-5 test. (3) The #1476 code was copied and adapted.

## Equation under test (state 0…0, n voters, table t, input noise η)

- p1(η) = Σₓ t(x) · η^|x| · (1 − η)^(n − |x|);  f = Σₓ t(x) / 2ⁿ.
- ii(1) = p1 · [log2(p1 / f) + 1];  ii(0) = (1 − p1) · [log2((1 − p1) / (1 − f)) + 1].
- **Predicted onset η\* = the first η in (0, 0.5) with ii(1) > ii(0)**, found by bisection to 1e-13 and printed to 9 decimals below.
- Predicted Φ just above η\*: **p1 · log2(p1 / f)**, negative because p1 < f there.

## Table selection

Every weighted threshold rule with weights in {1,…,5}, 4 or 5 voters, quota 1…Σw, with 1/2 < f < 1, **deduplicated by table up to relabelling the voters**
(a table and its voter permutations have identical p1, f and Φ), excluding every table bisected in #1460, #1472, #1476 (1-of-n for n = 2…5, 2of4, 2of5,
(2,1,1) q2, (2,1,1,1) q2, (3,2,1,1) q2 and q3, (2,1,1,1,1) q2 and q3, (2,2,1,1,1) q2 and their aliases). Result: **52 tables, 42 with no dummy voter and 10 with one to three
dummy voters**. (f = 1/2 tables are self-dual with no onset below 0.5, already covered by #1476's H4; f = 1 is the always-yes rule, excluded.) The tables are listed in
the order they are run: the 42 non-dummy tables in a fixed random order (`random.Random(45).shuffle`), then the 10 dummy tables. Weights shown are the lightest representative.
Many tables share an onset to 9 decimals because the equation sees a table only through its yes-counts by number of yes votes; that is expected, not a duplicate.

**Compute:** --jobs 2, every PyPhi evaluation cached. Workers take tables in this order and stop starting new tables after 25 minutes of wall time; tables not reached are
reported as **not run** and excluded from every verdict (no skipping or reordering after seeing results). Per table: three exact PyPhi evaluations at state 0…0.

| # | name | f | dummy voters | n | weights, quota | predicted η\* | p1(η\*) | probe low η\*−5e-6 | probe high η\*+5e-6 |
|---|---|---|---:|---:|---|---:|---:|---:|---:|
| 1 | n5_w12345q7 | 19/32 | 0 | 5 | 1,2,3,4,5 q7 | 0.475787368 | 0.555514067 | 0.475782368 | 0.475792368 |
| 2 | n5_w11133q4 | 11/16 | 0 | 5 | 1,1,1,3,3 q4 | 0.447909148 | 0.611969095 | 0.447904148 | 0.447914148 |
| 3 | n5_w11224q4 | 11/16 | 0 | 5 | 1,1,2,2,4 q4 | 0.446896349 | 0.611969095 | 0.446891349 | 0.446901349 |
| 4 | n5_w11222q4 | 19/32 | 0 | 5 | 1,1,2,2,2 q4 | 0.477542119 | 0.555514067 | 0.477537119 | 0.477547119 |
| 5 | n5_w22233q6 | 17/32 | 0 | 5 | 2,2,2,3,3 q6 | 0.492950526 | 0.518461982 | 0.492945526 | 0.492955526 |
| 6 | n5_w12234q4 | 25/32 | 0 | 5 | 1,2,2,3,4 q4 | 0.416839986 | 0.670806295 | 0.416834986 | 0.416844986 |
| 7 | n5_w11113q3 | 21/32 | 0 | 5 | 1,1,1,1,3 q3 | 0.456815002 | 0.592975490 | 0.456810002 | 0.456820002 |
| 8 | n5_w11222q3 | 25/32 | 0 | 5 | 1,1,2,2,2 q3 | 0.425177330 | 0.670806295 | 0.425172330 | 0.425182330 |
| 9 | n5_w22334q7 | 9/16 | 0 | 5 | 2,2,3,3,4 q7 | 0.485456592 | 0.536955626 | 0.485451592 | 0.485461592 |
| 10 | n5_w11233q5 | 9/16 | 0 | 5 | 1,1,2,3,3 q5 | 0.484348645 | 0.536955626 | 0.484343645 | 0.484353645 |
| 11 | n5_w11223q3 | 13/16 | 0 | 5 | 1,1,2,2,3 q3 | 0.407396855 | 0.691405006 | 0.407391855 | 0.407401855 |
| 12 | n5_w12234q6 | 9/16 | 0 | 5 | 1,2,2,3,4 q6 | 0.484348645 | 0.536955626 | 0.484343645 | 0.484353645 |
| 13 | n5_w11225q5 | 19/32 | 0 | 5 | 1,1,2,2,5 q5 | 0.471000459 | 0.555514067 | 0.470995459 | 0.471005459 |
| 14 | n5_w11222q2 | 29/32 | 0 | 5 | 1,1,2,2,2 q2 | 0.350555490 | 0.759740465 | 0.350550490 | 0.350560490 |
| 15 | n5_w11233q3 | 27/32 | 0 | 5 | 1,1,2,3,3 q3 | 0.385366443 | 0.712810175 | 0.385361443 | 0.385371443 |
| 16 | n5_w12233q4 | 3/4 | 0 | 5 | 1,2,2,3,3 q4 | 0.433931324 | 0.650792558 | 0.433926324 | 0.433936324 |
| 17 | n5_w11123q4 | 19/32 | 0 | 5 | 1,1,1,2,3 q4 | 0.475787368 | 0.555514067 | 0.475782368 | 0.475792368 |
| 18 | n5_w12335q7 | 17/32 | 0 | 5 | 1,2,3,3,5 q7 | 0.491825485 | 0.518461982 | 0.491820485 | 0.491830485 |
| 19 | n5_w11235q5 | 21/32 | 0 | 5 | 1,1,2,3,5 q5 | 0.452935753 | 0.592975490 | 0.452930753 | 0.452940753 |
| 20 | n5_w22345q8 | 17/32 | 0 | 5 | 2,2,3,4,5 q8 | 0.492429505 | 0.518461982 | 0.492424505 | 0.492434505 |
| 21 | n5_w12235q5 | 23/32 | 0 | 5 | 1,2,2,3,5 q5 | 0.436804492 | 0.631215296 | 0.436799492 | 0.436809492 |
| 22 | n4_w1122q3 | 5/8 | 0 | 4 | 1,1,2,2 q3 | 0.466800115 | 0.574173558 | 0.466795115 | 0.466805115 |
| 23 | n5_w11133q3 | 25/32 | 0 | 5 | 1,1,1,3,3 q3 | 0.406022841 | 0.670806295 | 0.406017841 | 0.406027841 |
| 24 | n5_w11123q3 | 3/4 | 0 | 5 | 1,1,1,2,3 q3 | 0.426717458 | 0.650792558 | 0.426712458 | 0.426722458 |
| 25 | n5_w11234q5 | 5/8 | 0 | 5 | 1,1,2,3,4 q5 | 0.466800115 | 0.574173558 | 0.466795115 | 0.466805115 |
| 26 | n5_w11223q4 | 21/32 | 0 | 5 | 1,1,2,2,3 q4 | 0.460642216 | 0.592975490 | 0.460637216 | 0.460647216 |
| 27 | n5_w12234q5 | 11/16 | 0 | 5 | 1,2,2,3,4 q5 | 0.451808471 | 0.611969095 | 0.451803471 | 0.451813471 |
| 28 | n5_w12223q4 | 23/32 | 0 | 5 | 1,2,2,2,3 q4 | 0.442859999 | 0.631215296 | 0.442854999 | 0.442864999 |
| 29 | n5_w12233q5 | 21/32 | 0 | 5 | 1,2,2,3,3 q5 | 0.460642216 | 0.592975490 | 0.460637216 | 0.460647216 |
| 30 | n5_w11224q5 | 9/16 | 0 | 5 | 1,1,2,2,4 q5 | 0.483059540 | 0.536955626 | 0.483054540 | 0.483064540 |
| 31 | n5_w11114q4 | 17/32 | 0 | 5 | 1,1,1,1,4 q4 | 0.489206103 | 0.518461982 | 0.489201103 | 0.489211103 |
| 32 | n4_w1113q3 | 9/16 | 0 | 4 | 1,1,1,3 q3 | 0.479557807 | 0.536955626 | 0.479552807 | 0.479562807 |
| 33 | n5_w11122q3 | 23/32 | 0 | 5 | 1,1,1,2,2 q3 | 0.442859999 | 0.631215296 | 0.442854999 | 0.442864999 |
| 34 | n5_w11334q6 | 17/32 | 0 | 5 | 1,1,3,3,4 q6 | 0.491825485 | 0.518461982 | 0.491820485 | 0.491830485 |
| 35 | n4_w1223q4 | 9/16 | 0 | 4 | 1,2,2,3 q4 | 0.483059540 | 0.536955626 | 0.483054540 | 0.483064540 |
| 36 | n5_w12334q6 | 5/8 | 0 | 5 | 1,2,3,3,4 q6 | 0.469249350 | 0.574173558 | 0.469244350 | 0.469254350 |
| 37 | n5_w11124q4 | 5/8 | 0 | 5 | 1,1,1,2,4 q4 | 0.463450167 | 0.574173558 | 0.463445167 | 0.463455167 |
| 38 | n5_w12225q6 | 17/32 | 0 | 5 | 1,2,2,2,5 q6 | 0.491116977 | 0.518461982 | 0.491111977 | 0.491121977 |
| 39 | n5_w11335q6 | 19/32 | 0 | 5 | 1,1,3,3,5 q6 | 0.473741438 | 0.555514067 | 0.473736438 | 0.473746438 |
| 40 | n5_w11134q4 | 23/32 | 0 | 5 | 1,1,1,3,4 q4 | 0.431114187 | 0.631215296 | 0.431109187 | 0.431119187 |
| 41 | n5_w12245q6 | 21/32 | 0 | 5 | 1,2,2,4,5 q6 | 0.457469775 | 0.592975490 | 0.457464775 | 0.457474775 |
| 42 | n5_w12223q5 | 19/32 | 0 | 5 | 1,2,2,2,3 q5 | 0.477542119 | 0.555514067 | 0.477537119 | 0.477547119 |
| 43 | n4_w1224q4 | 5/8 | 1 | 4 | 1,2,2,4 q4 | 0.459929629 | 0.574173558 | 0.459924629 | 0.459934629 |
| 44 | n4_w1133q3 | 3/4 | 2 | 4 | 1,1,3,3 q3 | 0.409062235 | 0.650792558 | 0.409057235 | 0.409067235 |
| 45 | n4_w1222q2 | 7/8 | 1 | 4 | 1,2,2,2 q2 | 0.357989281 | 0.735377458 | 0.357984281 | 0.357994281 |
| 46 | n5_w12244q6 | 5/8 | 1 | 5 | 1,2,2,4,4 q6 | 0.466800115 | 0.574173558 | 0.466795115 | 0.466805115 |
| 47 | n5_w12222q4 | 11/16 | 1 | 5 | 1,2,2,2,2 q4 | 0.451808471 | 0.611969095 | 0.451803471 | 0.451813471 |
| 48 | n5_w11144q4 | 3/4 | 3 | 5 | 1,1,1,4,4 q4 | 0.409062235 | 0.650792558 | 0.409057235 | 0.409067235 |
| 49 | n5_w12224q4 | 3/4 | 1 | 5 | 1,2,2,2,4 q4 | 0.426717458 | 0.650792558 | 0.426712458 | 0.426722458 |
| 50 | n5_w12244q4 | 13/16 | 1 | 5 | 1,2,2,4,4 q4 | 0.395245001 | 0.691405006 | 0.395240001 | 0.395250001 |
| 51 | n5_w11333q3 | 7/8 | 2 | 5 | 1,1,3,3,3 q3 | 0.357989281 | 0.735377458 | 0.357984281 | 0.357994281 |
| 52 | n5_w12222q2 | 15/16 | 1 | 5 | 1,2,2,2,2 q2 | 0.320830270 | 0.787228583 | 0.320825270 | 0.320835270 |

## Call rules (pre-registered)

Probe pair: exact PyPhi whole-system Φ at state 0…0 at η_lo = η\*−5e-6 and η_hi = η\*+5e-6 (a width-1e-5 bracket centred on the prediction; this replaces a bisection from a
0.01 grid, which needs ≥ 10 positive-Φ calls that cost 15–120 s each here. It is stricter than the bisection criterion, which accepts any prediction inside a width-1e-5 bracket,
and it requires the onset within 5e-6 of the prediction). If the pair does not straddle, a fallback walk by 0.01 steps and bisection to 1e-5 locates the true bracket; it is reported as a miss.

- **R1 (per rule, "inside"):** Φ(η_lo) ≥ −1e-9 and Φ(η_hi) < −1e-9 (tolerance 1e-9).
- **R2 (formula, per rule):** Φ(η_hi) is negative and |Φ(η_hi) − p1(η_hi)·log2(p1(η_hi)/f)| < 1e-9.
- **R3 (state switch, per rule):** PyPhi's specified effect state is 0…0 at η_lo and 10…0 at η_hi.
- **R4 (no earlier negative, per rule):** Φ(η\*−0.02) ≥ −1e-9 (one coarse check that the sign change is not preceded by an earlier negative from another mechanism).
- **Overall verdict (over tables that were run; need at least 10, else INCONCLUSIVE):** SUPPORTED if R1 holds for every run table; PARTIAL if R1 holds for ≥ 90 % but not all;
  REFUTED if < 90 %. R2, R3, R4 are reported as counts out of the run tables and scored SUPPORTED only if all pass.
- Separate tallies are reported for the 42 non-dummy tables and the dummy-voter tables.

## Predictions

**H1 (overall, R1).** Every run table is inside: SUPPORTED. **H2 (R2).** SUPPORTED. **H3 (R3).** SUPPORTED. **H4 (R4).** SUPPORTED for all run tables except possibly those
with η\* > 0.47 (see below). **H5.** Dummy-voter tables (#43–52) match the already-bisected tables with the same p1 and f, i.e. their onsets equal the published brackets
(e.g. #44 = 1of2's 0.409062, #52 = 1of5-like f = 15/16 with 0.320830 = 1of4's): SUPPORTED if R1 holds for them.

## Tables where the switch 0…0 → 10…0 might not be the binding event (noted in advance)

1. **Onset close to 0.5 (η\* > 0.47; 17 of the 42 non-dummy tables, f ≤ 21/32 mostly).** Φ before the onset is a tiny positive (≈ 1e-3 in the probes above), the specified-state
   gap is small, and a different cut or state tie could make Φ cross zero slightly earlier or later than the specified-state switch. Most likely place for a miss.
2. **Dummy-voter tables (#43–52).** A voter the table ignores has no edge into S; the connectivity matrix has fewer edges than a full-dependence rule, so the S-alone cut may not be
   the unique minimal cut (cuts of the dummy alone could tie). The equation does not know n or dummies.
3. **Tables whose yes-count profile has t = 1 at a single voter-pattern of low weight (e.g. (1,1,1,1,3)-type, f near 1/2):** here the first negative could be an earlier cause-side or one-party cut; R4 and the partition field of each result report it.
4. **Tables with f very near 1/2 (17/32):** Φ(0…0) nearly self-dual; p1\* ≈ 0.5; no earlier switch expected but Φ is smallest here.

PyPhi `1.2.1.dev1470+gb78d0e342` (pin b78d0e342), `/workspace/obgs-venv`, stub graphillion (disclosed in FINDINGS.md).
