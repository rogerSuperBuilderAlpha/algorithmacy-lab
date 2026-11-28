# Hypotheses: even_renamings (written before any analysis in run.py)

Question from numbering_anatomy's backlog: the number of the 24 renamings of the four parties under which a no-symmetry
class binds by default was even in 128 of 128 classes (0, 4, 8, 10, 12, 14 or 24). Why?

This study is analysis only: it reuses the real PyPhi results of `numbering_anatomy` (per-state tied cause states and
Φ of each tie choice) and its validated renaming model (1,152 of 1,152 stored tables reproduced); no new PyPhi run.
For each class let B be the set of renamings (elements of the symmetric group S4, 24 of them) under which it binds by
default. Right stabiliser R = {g : B∘g = B}, left stabiliser L = {g : g∘B = B}, with composition (p∘g)[m] = p[g[m]]
and (g∘p)[m] = g[p[m]]. If B is a union of cosets of a subgroup of order 2 its size is even.

Disclosure of earlier peeks: I know the counts |B| (0 in 38 classes, 4 in 6, 8 in 8, 10 in 6, 12 in 4, 14 in 2, 24 in 64) and
nothing about which renamings form B. "Sensitive" classes are the 26 with 0 < |B| < 24.

H1. Among the 26 sensitive classes, at least 20 have a nontrivial right stabiliser (|R| >= 2).
H2. Among the 26 sensitive classes, at least 20 have a nontrivial left stabiliser (|L| >= 2).
H3. All 26 sensitive classes have max(|R|, |L|) >= 2.
H4. In the 8 sensitive classes with |B| of 10 or 14, max(|R|, |L|) equals 2 in 8 of 8 (forced by Lagrange if H3 holds).
H5. In the 18 sensitive classes with |B| of 4, 8 or 12, at least 9 have max(|R|, |L|) >= 4.
H6. The three-way split is confirmed: 38 classes with B empty, 64 with B all of S4 and 26 sensitive.

Scoring rule: a prediction either holds or is reported refuted; ranges are inclusive. Anything beyond these six is post hoc.
