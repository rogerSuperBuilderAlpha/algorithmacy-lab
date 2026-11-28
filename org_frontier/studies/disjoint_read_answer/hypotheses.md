# Disjoint read and answer sets: a platform with five parties, out of sample

Fixed before this study's computation.

## Gap

`who_hears_back` (Nov 23) found that one platform with four parties binds exactly the closed loop: the parties
it both reads and answers, with top φ 2.0 for a loop of one or two parties, 3.0 for three and 4.0 for four. Its
Limits section says the read set and the answered set were nested prefixes (A1..Ar, A1..At), so disjoint or
partly overlapping sets were not tested, and the biggest platform was four parties. This study tests that law
out of sample: five parties (six nodes), read and answered sets that overlap in different places.

## Model

Platform P and five parties A1..A5 (n = 6). P' = AND (or OR) of the parties in its read set R. Each party in
the answered set T copies P; the others keep their own state (A' = A). Forms (AND unless noted):

| form | R | T | loop R ∩ T |
|---|---|---|---|
| F1 | {1,2,3} | {3,4,5} | {3} |
| F2 | {1,2,3,4} | {2,3,4,5} | {2,3,4} |
| F3 | {1,2,3,4,5} | {1,2,3,4,5} | {1,2,3,4,5} |
| F4 | {1,2} | {3,4,5} | none |
| F5 | {1,2,3,4,5} | {1,2,3,4} | {1,2,3,4} |
| F6 | {1,2,3,4} | {1,2,3,4,5} | {1,2,3,4} |
| F7 | {1,2,3} | {1,2,3,4,5} | {1,2,3} |
| F8 | {4,5} | {1,2,3,4,5} | {4,5} |
| F3-OR | {1,2,3,4,5} | {1,2,3,4,5} | {1,2,3,4,5} |

9 forms. Exact IIT 4.0 φ of every reachable subset in every reachable state; whole Φ = largest full-group φ
over states; top = largest subset φ over states; top ties pooled over the states that attain the top value
(within 1e-9).

Controls: conjunctive triad whole Φ 2.0; four-party AND hub (r = t = 4) whole Φ 4.0.

## Outcomes (threshold 1e-6)

- H1: whole Φ > 1e-6 only in F3 and F3-OR, and equals 5.0 in both.
- H2: for forms with loop size m ≥ 3 other than F3 (F2, F5, F6, F7): top φ = m and the pooled top ties are
  exactly one set, P plus the loop parties.
- H3: for loop size 1 or 2 (F1, F8): top φ = 2.0 and every pooled top tie is P plus a non-empty subset of the
  loop; F1's tie set is exactly {P A3}.
- H4: no loop (F4): P is in no pooled top tie and top φ = 1.0.

H1–H4 extrapolate the `who_hears_back` law; they are not derivations. Any that fail will be reported as
refuted.
