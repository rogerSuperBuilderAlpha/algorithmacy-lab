# competency_ces_relations (FS-33) — findings

**Headline.** The platform triad's structure does not collapse at any noise level below 0.5. Under S+I+K AND, all
6 distinctions, all 39 relations and the full-triad distinction {A, P, C} are present at every one of the 17 noise
levels from η = 0.01 to η = 0.49999, and in a separate exploratory run at four levels out to η = 0.499999999.
They disappear only at η = 0.5 exactly, where PyPhi returns Φ = 0, no distinctions and no relations. Near 0.5 every
measured quantity shrinks in proportion to δ = 1 − 2η. Whole-system Φ falls slightly faster than the structure
until the two converge: Φ_structure ÷ Φ rises from 12.135 at η = 0.01 to 25.488 at η = 0.4 and levels off at 31.55.
Inside the structure, one piece loses the most: the {A, P, C} distinction and the 15 relations tied for smallest φ,
all of which join it. Seven of ten pre-registered predictions held and three failed (H6, H7, H8).

Pre-registered in `hypotheses.md` (commit 8b4130e5, the first commit on the branch, pushed before `study.py` existed).
All numbers come from `python -m org_frontier.studies.competency_ces_relations.study --compute --jobs 2`
(`results/results.json`, `results/compute_log.txt`) and, for the last table, `--extreme` (`results/extreme.json`).
Model identical to `competency_ces_noise` (PR #1447): nodes A (arbiter), P (worker), C (client); S, I, K and the AND / XOR
arbiter as defined there. Exact IIT 4.0, PyPhi `new_big_phi` (`1.2.1.dev1470+gb78d0e342`). 8 form-gate cells × 18 noise
levels = 144 form-levels, each read at its Φ-maximizing state (ties: first state in little-endian order).
Controls: C1 (reproduces #1447 at η = 0.4 and 0.01), C2 (η = 0.5 is empty in all 8 cells), C3 (I+K is the same under AND and
XOR at all 18 levels), C4 (each relation list sums to its reported count and Σφ_r): all PASS.

**Terms.** Σφ_d = sum of distinction φ. Σφ_r = sum of relation φ. **Φ_structure = Σφ_d + Σφ_r** (our own sum, not a separate
PyPhi quantity). A relation's **degree** is the number of distinctions it joins; degree 1 is a self-relation (a distinction
with itself), and the 39 relations include the 6 self-relations. Distinctions are named by mechanism: A, P, C, AP, PC, APC.

## 1. Where does the structure collapse?

**Nowhere below η = 0.5.** S+I+K AND, state 111 at every level:

| η | state | Φ | distinctions | Σφ_d | relations | Σφ_r | Φ_structure | Φ_structure ÷ Φ |
|---|---|---|---|---|---|---|---|---|
| 0.01 | 111 | 1.898808 | 6 | 5.825776 | 39 | 17.216396 | 23.042172 | 12.135 |
| 0.1 | 111 | 1.155438 | 6 | 4.350888 | 39 | 12.769433 | 17.120321 | 14.817 |
| 0.2 | 111 | 0.610634 | 6 | 2.871335 | 39 | 8.482389 | 11.353724 | 18.593 |
| 0.3 | 111 | 0.276923 | 6 | 1.624526 | 39 | 4.360898 | 5.985424 | 21.614 |
| 0.35 | 111 | 0.168339 | 6 | 1.093821 | 39 | 2.854317 | 3.948138 | 23.454 |
| 0.4 | 111 | 0.089648 | 6 | 0.646282 | 39 | 1.638687 | 2.284969 | 25.488 |
| 0.42 | 111 | 0.065249 | 6 | 0.492253 | 39 | 1.232691 | 1.724943 | 26.436 |
| 0.44 | 111 | 0.044390 | 6 | 0.351411 | 39 | 0.868882 | 1.220292 | 27.490 |
| 0.45 | 111 | 0.035189 | 6 | 0.285689 | 39 | 0.701880 | 0.987569 | 28.065 |
| 0.46 | 111 | 0.026757 | 6 | 0.222964 | 39 | 0.544294 | 0.767258 | 28.675 |
| 0.47 | 111 | 0.019057 | 6 | 0.163136 | 39 | 0.395721 | 0.558856 | 29.325 |
| 0.48 | 111 | 0.012054 | 6 | 0.106100 | 39 | 0.255753 | 0.361853 | 30.019 |
| 0.49 | 111 | 0.005713 | 6 | 0.051755 | 39 | 0.123983 | 0.175738 | 30.761 |
| 0.495 | 111 | 0.002780 | 6 | 0.025560 | 39 | 0.061043 | 0.086604 | 31.151 |
| 0.499 | 111 | 0.000544 | 6 | 0.005062 | 39 | 0.012059 | 0.017121 | 31.474 |
| 0.4999 | 111 | 0.000054 | 6 | 0.000505 | 39 | 0.001203 | 0.001708 | 31.547 |
| 0.49999 | 111 | 0.000005 | 6 | 0.000050 | 39 | 0.000120 | 0.000171 | 31.555 |
| 0.5 | 000 | 0.000000 | 0 | 0.000000 | 0 | 0.000000 | 0.000000 | – |

The last row is the independent-noise limit (C2): the state label 000 there is only the tie-break for a system with no Φ.

Pushing closer to 0.5 (exploratory, not pre-registered; `--extreme`), S+I+K AND:

| η | δ | Φ | distinctions | Σφ_d | relations | Σφ_r | {A,P,C} |
|---|---|---|---|---|---|---|---|
| 0.499999 | 2e-6 | 5.410e-7 | 6 | 5.049e-6 | 39 | 1.202e-5 | yes |
| 0.4999999 | 2e-7 | 5.410e-8 | 6 | 5.410e-7 | 39 | 1.425e-6 | yes |
| 0.49999999 | 2e-8 | 5.410e-9 | 6 | 5.410e-8 | 39 | 1.425e-7 | yes |
| 0.499999999 | 2e-9 | 5.410e-10 | 6 | 5.410e-9 | 39 | 1.425e-8 | yes |

Every one of the 6 distinctions, 39 relations and {A, P, C} survives at δ = 2 × 10⁻⁹, where Φ is 5.410 × 10⁻¹⁰. S+I AND (4 distinctions,
8 relations) and S+I+K XOR (2 distinctions, 1 relation) also keep their counts at all four levels. No finite threshold η* < 0.5 shows up in
this model at any level we tried. The structure is not fading to zero at a fixed point; it shrinks toward zero with δ and reaches it only when
η is exactly 0.5.

**How fast each quantity decays.** Divide each quantity by δ = 1 − 2η. Every one levels off, so every one decays in proportion to δ:

| η | δ = 1 − 2η | Φ ÷ δ | Σφ_d ÷ δ | Σφ_r ÷ δ | Φ_structure ÷ δ | Σφ_r ÷ Σφ_d |
|---|---|---|---|---|---|---|
| 0.01 | 0.980 | 1.9376 | 5.9447 | 17.5678 | 23.5124 | 2.9552 |
| 0.2 | 0.600 | 1.0177 | 4.7856 | 14.1373 | 18.9229 | 2.9542 |
| 0.4 | 0.200 | 0.4482 | 3.2314 | 8.1934 | 11.4248 | 2.5356 |
| 0.45 | 0.100 | 0.3519 | 2.8569 | 7.0188 | 9.8757 | 2.4568 |
| 0.49 | 0.0200 | 0.2857 | 2.5878 | 6.1991 | 8.7869 | 2.3956 |
| 0.499 | 0.00200 | 0.2720 | 2.5309 | 6.0297 | 8.5607 | 2.3824 |
| 0.4999 | 0.000200 | 0.2707 | 2.5253 | 6.0131 | 8.5384 | 2.3811 |
| 0.49999 | 0.0000200 | 0.2705 | 2.5248 | 6.0114 | 8.5362 | 2.3810 |

Between η = 0.49 and 0.499 the log-log slope d ln(quantity) ÷ d ln δ is 1.0213 for Φ, 1.0096 for Σφ_d, 1.0120 for Σφ_r and 1.0113 for
Φ_structure: all four are linear in δ. Their constants differ, so they do not decay at the same rate on the way there. From η = 0.01 to 0.4
Φ falls 21.2× (1.898808 → 0.089648) while Φ_structure falls 10.1× (23.042172 → 2.284969). From η = 0.4 to 0.499 Φ falls 164.8× and
Φ_structure 133.5×. The ratio Φ_structure ÷ Φ rises at every step of the grid from 0.3 to 0.499, and flattens at 31.5 (31.547 at 0.4999, 31.555
at 0.49999). **Φ decays faster than the structure at moderate noise; at the limit the two decay at the same rate.** The same holds for Σφ_r ÷ Σφ_d,
which falls from 2.955 to 2.381: relations shrink slightly faster than distinctions. We did not derive why the decay is linear in δ.

**Other forms.** The other seven cells keep their counts at every η < 0.5 and go empty at 0.5:

- S+I AND: 4 distinctions and 8 relations at all 17 levels. Φ equals Φ of S+I+K AND to six decimals at every level (the #1447 tie).
- S+I+K XOR: 2 distinctions (A, PC) and 1 relation at all 17 levels.
- S AND: 2 distinctions, 1 relation. S XOR: 1 distinction, 1 relation. S+I XOR: 2 distinctions, 2 relations. All have Φ = 0 below 0.5 except S+I XOR (Φ > 0).
- I+K (gate-irrelevant): 3 distinctions at every level, but **4 relations from η = 0.01 to 0.3 and 3 relations from η = 0.35 on**. This is the only relation count that changes with noise. At η = 0.3, A's effect purview is {P, C} and the relations A+P (overlap P) and C+P (overlap A) exist; at η = 0.35 A's effect purview is {C} and A+P is gone.

Selected levels for the two comparison forms:

**S+I, AND**

| η | state | Φ | distinctions | Σφ_d | relations | Σφ_r | Φ_structure | Φ_structure ÷ Φ |
|---|---|---|---|---|---|---|---|---|
| 0.01 | 111 | 1.898808 | 4 | 4.808167 | 8 | 6.751029 | 11.559196 | 6.088 |
| 0.1 | 111 | 1.155438 | 4 | 3.352154 | 8 | 4.826085 | 8.178239 | 7.078 |
| 0.2 | 111 | 0.610634 | 4 | 2.150201 | 8 | 3.179347 | 5.329548 | 8.728 |
| 0.3 | 111 | 0.276923 | 4 | 1.240294 | 8 | 1.884151 | 3.124445 | 11.283 |
| 0.4 | 111 | 0.089648 | 4 | 0.539371 | 8 | 0.843378 | 1.382749 | 15.424 |
| 0.45 | 111 | 0.035189 | 4 | 0.251553 | 8 | 0.399554 | 0.651107 | 18.503 |
| 0.49 | 111 | 0.005713 | 4 | 0.047558 | 8 | 0.076557 | 0.124115 | 21.725 |
| 0.499 | 111 | 0.000544 | 4 | 0.004695 | 8 | 0.007582 | 0.012278 | 22.570 |
| 0.49999 | 111 | 0.000005 | 4 | 0.000047 | 8 | 0.000076 | 0.000123 | 22.666 |
| 0.5 | 000 | 0.000000 | 0 | 0.000000 | 0 | 0.000000 | 0.000000 | – |

**S+I+K, XOR**

| η | state | Φ | distinctions | Σφ_d | relations | Σφ_r | Φ_structure | Φ_structure ÷ Φ |
|---|---|---|---|---|---|---|---|---|
| 0.01 | 011 | 0.956230 | 2 | 1.463271 | 1 | 0.121956 | 1.585227 | 1.658 |
| 0.1 | 011 | 0.618190 | 2 | 1.128205 | 1 | 0.095400 | 1.223604 | 1.979 |
| 0.2 | 011 | 0.347173 | 2 | 0.764372 | 1 | 0.067807 | 0.832179 | 2.397 |
| 0.3 | 011 | 0.166501 | 2 | 0.440194 | 1 | 0.042475 | 0.482669 | 2.899 |
| 0.4 | 011 | 0.056815 | 2 | 0.181837 | 1 | 0.026303 | 0.208140 | 3.663 |
| 0.45 | 011 | 0.022877 | 2 | 0.081368 | 1 | 0.012604 | 0.093973 | 4.108 |
| 0.49 | 011 | 0.003790 | 2 | 0.014790 | 1 | 0.002428 | 0.017218 | 4.543 |
| 0.499 | 011 | 0.000362 | 2 | 0.001446 | 1 | 0.000241 | 0.001687 | 4.654 |
| 0.49999 | 011 | 0.000004 | 2 | 0.000014 | 1 | 0.000002 | 0.000017 | 4.667 |
| 0.5 | 000 | 0.000000 | 0 | 0.000000 | 0 | 0.000000 | 0.000000 | – |

Under XOR, adding K still raises Φ at every level up to 0.45, but the gain collapses much faster than Φ: +0.091899 at η = 0.2, +0.002185 at 0.4, +0.000226 at 0.45,
+1.5 × 10⁻⁶ at 0.49 and +1.5 × 10⁻⁹ at 0.499 (that last gain is below the 1e-6 test tolerance).

## 2. Anatomy of the 39 relations (S+I+K AND)

**Same distinctions, same relata, every level.** The 6 distinctions are A, P, C, AP, PC, APC at all 17 levels. The 39 relations join exactly the same 39 sets of
distinctions at every level. By degree there are 6 self-relations, 13 of degree 2, 13 of degree 3, 6 of degree 4 and 1 of degree 5 (A, P, AP, PC, APC); no relation
joins all six. Count and Σφ_r by degree:

| η | degree 1 (self) | degree 2 | degree 3 | degree 4 | degree 5 | degree 6 |
|---|---|---|---|---|---|---|
| 0.01 | 6 · 4.607371 | 13 · 6.063713 | 13 · 4.605222 | 6 · 1.697233 | 1 · 0.242858 | 0 · 0 |
| 0.2 | 6 · 2.224891 | 13 · 2.996362 | 13 · 2.272293 | 6 · 0.860199 | 1 · 0.128643 | 0 · 0 |
| 0.4 | 6 · 0.465100 | 13 · 0.593933 | 13 · 0.406379 | 6 · 0.150730 | 1 · 0.022546 | 0 · 0 |
| 0.499 | 6 · 0.003675 | 13 · 0.004402 | 13 · 0.002895 | 6 · 0.000966 | 1 · 0.000121 | 0 · 0 |

(Each cell is count · Σφ_r.) Degree-2 relations carry the largest share of Σφ_r (35.2% at η = 0.01 and 36.5% at 0.499); the single degree-5 relation carries 1.4% and 1.0%.
PyPhi also splits each relation into faces; at η = 0.4 the 39 relations have 1, 79, 151, 114 and 9 faces at degrees 1 to 5 (the per-relation face counts are in `results.json`).

**Distinction φ.**

| η | AP | A | PC | C = P | APC | order |
|---|---|---|---|---|---|---|
| 0.01 | 1.937362 | 0.975645 | 0.975448 | 0.485715 | 0.965889 | AP > A > PC > APC > C=P |
| 0.2 | 0.887195 | 0.542458 | 0.493143 | 0.257287 | 0.433966 | AP > A > PC > APC > C=P |
| 0.3 | 0.473424 | 0.339799 | 0.270294 | 0.160964 | 0.219081 | AP > A > PC > APC > C=P |
| 0.35 | 0.314718 | 0.234374 | 0.178683 | 0.117233 | 0.131581 | AP > A > PC > APC > C=P |
| 0.4 | 0.185370 | 0.138346 | 0.102927 | 0.076002 | 0.067637 | AP > A > PC > C=P > APC |
| 0.45 | 0.081769 | 0.061225 | 0.043555 | 0.037000 | 0.025140 | AP > A > PC > C=P > APC |
| 0.499 | 0.001446 | 0.001085 | 0.000724 | 0.000722 | 0.000363 | AP > A > PC > C=P > APC |

C and P tie at every level. AP is the top distinction at every level. APC moves from fourth to last between η = 0.35 and η = 0.4.

**What {A, P} and {A, P, C} do.**

- {A, P} (mechanism AP) is the largest distinction at every level (1.937362 at η = 0.01; 0.001446 at 0.499). It is joined in 16 of the 39 relations at every level, and those
  relations carry 42.3% of Σφ_r at η = 0.01 and 42.5% at 0.499: its share is steady.
- {A, P, C} (mechanism APC) is the only distinction that needs all three parties. It is joined in 20 of the 39 relations at every level. The relations that join it carry 50.6% of Σφ_r at
  η = 0.01, 34.4% at 0.4 and 25.0% at 0.49999. Its share halves because it loses φ faster than the other distinctions.
- 28 of the 39 relations join AP or APC (at every level); 11 join neither.
- Its cause purview changes once: {A, P} at η = 0.01, 0.1 and 0.2, {A, P, C} at η = 0.3 and above (the grid does not locate the switch inside (0.2, 0.3]). This is the only change among the six distinctions' purviews anywhere in the sweep, and it changes the overlap of exactly one relation: {A, APC} overlaps on P up to η = 0.2 and on {P, C} from η = 0.3.

**Which pieces lose the most φ.** Nothing drops out; some pieces shrink faster. Compare each φ at η = 0.499 with its value at η = 0.01, divided by δ's own shrink (0.002 ÷ 0.98 = 0.00204); 1.0 would be exactly proportional.

| distinction | A | C = P | AP | PC | APC |
|---|---|---|---|---|---|
| φ(0.499) ÷ φ(0.01) ÷ 0.00204 | 0.545 | 0.728 | 0.366 | 0.364 | **0.184** |

Among relations the same ordering shows up. The 15 relations tied for the smallest φ at every level from η = 0.3 to 0.499 all join APC (at η ≤ 0.2, before the purview change, 17 tie and not all join APC).
Relations that join APC keep 0.123 to 0.246 of the proportional value. The 11 best-kept relations keep 0.728; all of them include P and none includes APC. At η = 0.4 the 15 tied relations are: AP+APC (overlap P), C+APC (A), A+AP+APC (P), A+P+APC (P),
A+PC+APC (P), AP+PC+APC (P), C+P+APC (A), C+PC+APC (A), P+AP+APC (P), A+AP+PC+APC (P), A+P+AP+APC (P), A+P+PC+APC (P), C+P+PC+APC (A), P+AP+PC+APC (P), A+P+AP+PC+APC (P), each with φ = 0.022546.

**Comparison with S+I AND and S+I+K XOR.**

- **S+I AND** has 4 distinctions (A, P, C, PC) and 8 relations: 4 self-relations, 3 of degree 2 and 1 of degree 3. All of its non-self relations overlap on A. At η = 0.4, 6 of its 8 relations also appear in S+I+K AND with the same distinctions and overlap; 2 do not (A's self-relation, overlapping on {P, C}, and P+PC). Adding K adds 33 relations, 2 new distinctions (AP and APC) and 11 of the 39 relations join neither of them.
- **S+I+K XOR** has 2 distinctions (A and PC) and 1 relation, A+PC overlapping on P, at every level. Σφ_r falls from 0.121956 (η = 0.01) to 0.026303 (0.4) to 0.000241 (0.499). Where S+I XOR has two self-relations, S+I+K XOR has the one pair relation. The two distinctions' φ values converge: PC ÷ A = 1.9996 at η = 0.01, 1.304 at 0.4 and 1.003 at 0.499.

The full list of 39 relations at η = 0.4 with their φ at η = 0.01, 0.4 and 0.499:

| degree | distinctions joined | purview overlap | φ_r at η = 0.01 | φ_r at η = 0.4 | φ_r at η = 0.499 |
|---|---|---|---|---|---|
| 1 | A | C | 0.487823 | 0.069173 | 0.000542 |
| 1 | AP | P | 1.937362 | 0.185370 | 0.001446 |
| 1 | APC | AP | 0.965889 | 0.045092 | 0.000242 |
| 1 | C | A | 0.485715 | 0.076002 | 0.000722 |
| 1 | P | A | 0.242858 | 0.038001 | 0.000361 |
| 1 | PC | A | 0.487724 | 0.051463 | 0.000362 |
| 2 | A, AP | P | 0.487823 | 0.069173 | 0.000542 |
| 2 | A, APC | PC | 0.482944 (overlap P) | 0.045092 | 0.000242 |
| 2 | A, P | P | 0.242858 | 0.038001 | 0.000361 |
| 2 | A, PC | P | 0.487724 | 0.051463 | 0.000362 |
| 2 | AP, APC | P | 0.482944 | 0.022546 | 0.000121 |
| 2 | AP, PC | P | 0.487724 | 0.051463 | 0.000362 |
| 2 | C, APC | A | 0.482944 | 0.022546 | 0.000121 |
| 2 | C, P | A | 0.242858 | 0.038001 | 0.000361 |
| 2 | C, PC | A | 0.485715 | 0.051463 | 0.000362 |
| 2 | P, AP | P | 0.242858 | 0.038001 | 0.000361 |
| 2 | P, APC | AP | 0.485715 | 0.045092 | 0.000242 |
| 2 | P, PC | AP | 0.485715 | 0.076002 | 0.000722 |
| 2 | PC, APC | AP | 0.965889 | 0.045092 | 0.000242 |
| 3 | A, AP, APC | P | 0.482944 | 0.022546 | 0.000121 |
| 3 | A, AP, PC | P | 0.487724 | 0.051463 | 0.000362 |
| 3 | A, P, AP | P | 0.242858 | 0.038001 | 0.000361 |
| 3 | A, P, APC | P | 0.242858 | 0.022546 | 0.000121 |
| 3 | A, P, PC | P | 0.242858 | 0.038001 | 0.000361 |
| 3 | A, PC, APC | P | 0.482944 | 0.022546 | 0.000121 |
| 3 | AP, PC, APC | P | 0.482944 | 0.022546 | 0.000121 |
| 3 | C, P, APC | A | 0.242858 | 0.022546 | 0.000121 |
| 3 | C, P, PC | A | 0.242858 | 0.038001 | 0.000361 |
| 3 | C, PC, APC | A | 0.482944 | 0.022546 | 0.000121 |
| 3 | P, AP, APC | P | 0.242858 | 0.022546 | 0.000121 |
| 3 | P, AP, PC | P | 0.242858 | 0.038001 | 0.000361 |
| 3 | P, PC, APC | AP | 0.485715 | 0.045092 | 0.000242 |
| 4 | A, AP, PC, APC | P | 0.482944 | 0.022546 | 0.000121 |
| 4 | A, P, AP, APC | P | 0.242858 | 0.022546 | 0.000121 |
| 4 | A, P, AP, PC | P | 0.242858 | 0.038001 | 0.000361 |
| 4 | A, P, PC, APC | P | 0.242858 | 0.022546 | 0.000121 |
| 4 | C, P, PC, APC | A | 0.242858 | 0.022546 | 0.000121 |
| 4 | P, AP, PC, APC | P | 0.242858 | 0.022546 | 0.000121 |
| 5 | A, P, AP, PC, APC | P | 0.242858 | 0.022546 | 0.000121 |

## Verdicts

| H | prediction | verdict |
|---|---|---|
| H1 | S+I+K AND keeps Φ > 0, 6 distinctions, 39 relations and {A, P, C} at every η ≤ 0.499 and loses all at η = 0.5 | **SUPPORTED** (16/16 levels; 0.5 is empty; also true at 0.4999, 0.49999 and to 0.499999999) |
| H2 | {A, P, C} appears in no cell but S+I+K AND at any η < 0.5 | **SUPPORTED** (0 of 119 other form-levels) |
| H3 | S+I AND 4 d / 8 r, S+I+K XOR 2 d / 1 r, S+I+K AND 39 r constant; I+K goes 4 → 3 relations between 0.1 and 0.4, then constant to 0.499 | **SUPPORTED** (I+K: 4 through η = 0.3, 3 from 0.35) |
| H4 | Φ_structure ÷ Φ rises strictly at every step of the grid from 0.3 to 0.499 | **SUPPORTED** (21.614 → 31.474, 11 of 11 steps up) |
| H5 | log-log slopes of Φ, Σφ_d, Σφ_r between 0.49 and 0.499 in [0.9, 2.1], and the slope of Φ above that of Σφ_d | **SUPPORTED** (1.0213, 1.0096, 1.0120; Φ above Σφ_d by only 0.0117) |
| H6 | the 39 relations are the same at every η ≤ 0.499, with their purview overlaps | **REFUTED** (same 39 sets of distinctions at every level, but {A, APC} overlaps on P at η ≤ 0.2 and on {P, C} at η ≥ 0.3) |
| H7 | APC is joined in ≥ 20 relations and AP or APC in ≥ 31, at every level | **REFUTED** (APC in 20 ✓; AP or APC in 28, three short; AP alone in 16) |
| H8 | the ranking of the 6 distinctions by φ is the same from η = 0.3 to 0.499, and the single smallest-φ relation is the same from 0.4 to 0.499 | **REFUTED** (APC falls from fourth to last between 0.35 and 0.4; 15 relations tie for smallest φ, so no single one exists) |
| H9 | under XOR the Φ gain from K is positive up to 0.45 and never grows from 0.2 on | **SUPPORTED** (+0.091899 at 0.2 down to +0.000226 at 0.45) |
| H10 | best states 111 (S+I AND, S+I+K AND), 000 (S+I XOR), 011 (S+I+K XOR) at every η ≤ 0.499 | **SUPPORTED** (16/16 levels, all four forms) |

## What it says

1. **There is no collapse threshold in this model.** Structure and Φ are both positive for every noise level below 0.5. The phrase "the structure survives to 0.499" is true, and the stronger statement holds too: it survives to within 2 × 10⁻⁹ of 0.5. Only η = 0.5 itself, where every node is a coin flip, removes it.
2. **A score that says "almost no system" can hide a complete structure.** At η = 0.499, Φ is 0.000544 but the platform still has 6 distinctions and 39 relations. Φ_structure is 31 times Φ.
3. **Φ and the structure differ in rate only at moderate noise.** In the last stretch both are proportional to 1 − 2η. The structure keeps more of its value from low to moderate noise (10.1× against 21.2× from η = 0.01 to 0.4).
4. **The full-triad distinction is the part that gives way first**, in a relative sense: it is the smallest distinction from η = 0.4 up, every relation tied for smallest φ joins it, and its share of the relation total halves. It never disappears.
5. **Noise changes the structure's shape twice, not its size class.** Between η = 0.2 and 0.3 the {A, P, C} distinction widens its cause purview from {A, P} to {A, P, C} and one relation's overlap moves with it. Between 0.35 and 0.4 the order of the distinctions' φ changes. For I+K, one relation is lost between 0.3 and 0.35.

## Limits

- **Node names.** This study uses the names and model of #1447: A is the arbiter (the node that applies the AND or XOR rule to P and C), P is the worker and C is the client. The task brief for this study labeled A as agent/worker and P as platform; the model and the mechanism labels (A, P, C, AP, PC, APC) are the same either way, only the English glosses differ.
- Three binary nodes, the same η on every node, two arbiter rules, one state per form (the best-Φ state), Φ = 0 forms read at (0, 0, 0).
- K alone with OR or XOR arbiters (`K_OR`, `K_XOR`) was not run: K alone has no arbiter, and the model has no OR rule.
- **PyPhi and graphillion.** The pinned venv has a stub `graphillion`, which cannot list which sets of distinctions overlap. `study.py` replaces that one step with a pure-Python enumeration when it detects the stub (CI, with real graphillion, runs PyPhi unmodified). Control C1 checks that the replacement gives the same 39 relations and the same Σφ_r (1.638687) that #1447 reported, and it does.
- **Floating point.** Near 0.5 the numbers rely on double precision. Φ and every φ stay above zero down to δ = 2 × 10⁻⁹ in this model, so a numerical collapse, if any, lies beyond that.
- The predictions overlapped what #1447 already showed for η ≤ 0.4 (disclosed in `hypotheses.md`). Before the full run a `--quick` check ran S+I+K AND at η = 0.45 and 0.499 (39 relations at both); H1 was fixed before that.
- The claim that the decay is linear in δ is an observation at these constants; we did not derive it.
- Relations come from PyPhi `compute_relations` (it prints a deprecation warning). Distinctions are congruence-filtered when the system has a defined state.
- The grid does not locate the APC purview switch inside (0.2, 0.3], the I+K relation loss inside (0.3, 0.35], or the APC rank change inside (0.35, 0.4].
- These are results about exact Φ on small Boolean models. They say nothing directly about real platforms, workers or clients; that gap is not closed by computing more.
