# Three places for noise in a hub: formulas for the people side and the reading side, tested before running

Fixed before this study's computation.

## Gap

`hub_noise_laws` BACKLOG item 3 asks for noise on the people (not on the hub's commit) for the conjunctive and parity hubs,
and says the "any yes" result (same effect φ for both placements) should be tested for hubs. It also leaves open whether the factor
g(p) = (1 − p)(1 + log2(1 − p)) is the φ of a single copied bit. This study gives noise three places in the same hub:

- **commit noise** (existing): the hub's own output is flipped with probability p (`noisy_hub_tpm`);
- **people noise**: each person's copy of the hub is flipped with probability q;
- **reading noise**: the hub misreads each person's state with probability r, then applies its rule to what it read.

A hub of n nodes is node 0 (the hub) plus m = n − 1 people who copy it. Conjunctive: hub = all people on. Parity: hub = XOR of
the people. State analysed: all ones (as in `hub_noise_laws`). Exact IIT 4.0 φ, PyPhi pin `b78d0e342`, `new_big_phi.sia` on the whole
system; system φ is what PyPhi reports; all values raw, including negatives.

## Where the formulas come from (disclosed)

1. Parity, people noise: read off four PyPhi cells computed just before this file was written (parity hub, n = 3 and 4, q = 0.1 and 0.2;
   a probe, not kept as results): effect φ = (1 − q)^m and cause φ = 2^(2−n) · a/(a + q^m) with a = (1 − q)^m matched all four to six digits.
   Both are tested here on cells never computed (n = 2, 5, 6, 7 and other rates).
2. Conjunctive, people noise: not fitted here. The hub with m people and "all on" is the "all yes" model of `noise_formula` with n = m,
   whose H5 (supported) says its numbers at 1…1 equal "any yes" at 0…0. So the prediction is `noise_formula`'s people-side formulas with n = m.
3. Parity, reading noise: derived, not fitted. XOR of m inputs each flipped independently with probability r is flipped overall with
   probability p_eff = (1 − (1 − 2r)^m)/2, and, given the people's states, the hub's output is a bit with that flip chance and nothing else.
   So the table is the commit-noise table with p = p_eff, and the `hub_noise_laws` formula applies with p_eff.
4. Conjunctive, reading noise: `noise_formula`'s coordinator-side numbers (cause φ = F(m, r) for every r tested; effect φ = F(m, r) for r ≤ 0.2).

## Formulas

Let m = n − 1 people, a = (1 − x)^m for the rate x of the placement under test, F(m, x) = m · a · (1 + log2(1 − x)).

- **P (parity, people noise).** effect φ = a; cause φ = 2^(2−n) · a / (a + x^m); system φ = cause φ.
- **R (parity, reading noise).** p_eff = (1 − (1 − 2r)^m)/2; effect φ = g(p_eff); cause φ = system φ = 2^(2−n) · g(p_eff).
- **C (conjunctive, people noise).** effect φ = F(m, q); cause φ = [a/(a + q^m)] · m · (1 + log2(1 − q)); system φ = F(m, q).

## Predictions (tolerance 1e-6 absolute unless stated)

Grid: rates {0.01, 0.05, 0.10, 0.20, 0.30, 0.45}; n = 2..6 for every family, plus n = 7 at rates 0.05 and 0.20 for parity (people and
reading) and at 0.05 for conjunctive (people). Parity reading starts at n = 3 (at n = 2 the rule is a copy and reading noise is a commit
noise with p_eff = r, so it is included as a control, n = 2).

- **H1 (the table identity).** For every parity reading-noise cell, the transition table built by averaging over the misread patterns equals
  the commit-noise table with p = p_eff, to 1e-12.
- **H2 (parity, reading).** Formula R holds for effect φ, cause φ and system φ in every parity reading cell (all grid cells, n = 2..6, and n = 7 at 0.05).
- **H3 (parity, people, effect).** Effect φ equals (1 − q)^m in every parity people-noise cell.
- **H4 (parity, people, cause).** Cause φ equals 2^(2−n) · a/(a + q^m) and equals system φ in every parity people-noise cell.
- **H5 (conjunctive, people).** Formula C holds (effect, cause, system) in every conjunctive people-noise cell.
- **H6 (conjunctive, reading equals people).** For rates {0.05, 0.10, 0.20} and n = 3..6 (12 cells) conjunctive system φ with reading noise equals
  conjunctive system φ with people noise (both F(m, x)) to 1e-6.
- **H7 (ordering, parity).** For rates {0.05, 0.10, 0.20} and n = 3..6 (12 cells), parity system φ is largest with people noise, middle with
  commit noise and smallest with reading noise, at the same rate. (Computed by PyPhi for all three; the ordering follows from P, R and the
  `hub_noise_laws` formula, so it checks them jointly.)
- **H8 (parity, adding a person).** Under people noise, φ(n + 1)/φ(n) lies strictly between 0.5 and 0.61 for n = 2..6 at every grid rate
  (so adding a person always lowers parity φ, a little less than by half), and the ratio is exactly the formula ratio to 1e-9.
- **H9 (conjunctive, adding a person under people noise).** F(m + 1)/F(m) = (m + 1)(1 − q)/m, so one more person raises system φ exactly when
  q < 1/(m + 1) = 1/n: thresholds 0.5, 0.3333, 0.25, 0.2 for n = 2, 3, 4, 5. Predicted signs of φ(n + 1) − φ(n): n = 2 → 3 up at q = 0.45;
  n = 3 → 4 up at 0.30 and down at 0.36; n = 4 → 5 up at 0.24 and down at 0.26; n = 5 → 6 up at 0.19 and down at 0.21 (7 checks).

## Scoring rules

A hypothesis is SUPPORTED only if every cell it names matches. Misses are reported with the cell. Anything noticed after scoring is
labelled post-hoc. Quick CI subset: parity, n = 3, 4; conjunctive, n = 3; one rate each.
