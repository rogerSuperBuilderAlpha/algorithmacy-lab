# FINDINGS: Exact Φ-Structure Anatomy of Oracy, Literacy, and Algorithmacy

## Part A: stationary Φ-structure anatomy (ε = 0.05)

| triad | E_π[Φ] | Φ share: distinctions / self-rel / relations ≥2 (%) | order k=1/2/3 share of Σφ_d (%) | S-anchored share of Σφ_d (%) | E\|D\| | E\|R\| (≥2) | degree 2/3/≥4 share of Σφ_r (%) |
|---|---|---|---|---|---|---|---|
| oracy_ring | 3.299 | 80.0 / 0.0 / 20.0 | 100.0 / 0 / 0 | 33.3 | 3.00 | 1.50 | 100 / 0 / 0 |
| literacy_moderator | 4.586 | 39.0 / 26.5 / 34.4 | 79.9 / 16.9 / 3.2 | 69.0 | 3.34 | 5.71 | 53.4 / 25.4 / 21.1 |
| AND | 4.123 | 43.0 / 40.7 / 16.3 | 76.0 / 24.0 / 0 | 34.4 | 3.16 | 1.66 | 84.0 / 16.0 / 0 |
| OR | 4.053 | 42.8 / 40.5 / 16.6 | 75.5 / 24.5 / 0 | 35.1 | 3.06 | 1.66 | 84.0 / 16.0 / 0 |
| MAJ | 13.602 | 15.0 / 13.4 / 71.7 | 58.0 / 42.0 / 0 | 47.2 | 5.22 | 38.72 | 33.5 / 35.8 / 30.7 |
| XOR | 2.323 | 53.2 / 46.8 / 0.0 | 35.6 / 64.4 / 0 | 35.6 | 1.91 | 0.00 | – |
| W_AND_NOT_C | 1.233 | 60.7 / 39.3 / 0.0 | 100.0 / 0 / 0 | 50.1 | 2.00 | 0.00 | – |
| NAND | 3.415 | 71.4 / 0.0 / 28.6 | 67.0 / 33.0 / 0 | 35.7 | 3.38 | 2.33 | 79.1 / 20.9 / 0 |

Takeaways:
1. **Oracy is purely first-order.** All distinctions are single-node, there are no self-relations, and its few relations are pairwise (degree 2).
2. **Literacy is the most mediator-anchored structure.** 69.0% of Σφ_d comes from mechanisms containing S. It is also the only Part A triad with third-order distinctions (3.2% of Σφ_d) and substantial high-degree relations (21.1% of Σφ_r at degree ≥ 4).
3. **MAJ is relation-dominated.** 71.7% of Φ comes from relations of degree ≥ 2, with E|R| = 38.7 and a nearly flat degree spectrum (33.5 / 35.8 / 30.7%).
4. **XOR and W_AND_NOT_C have no relations of degree ≥ 2.** Their Φ is entirely distinctions plus self-relations. XOR is the only mediated gate whose Σφ_d is mostly second-order (64.4%).
5. **Mediated gates carry large self-relation budgets.** AND, OR, XOR and W_AND_NOT_C put 39–47% of Φ in self-relations, while oracy and NAND have none.

## Part B: literacy → algorithmacy dial

| gate | α | E_π[Φ] | relations+self share of Φ (%) | order k=2 / k=3 share of Σφ_d (%) | S-anchored share of Σφ_d (%) | degree ≥ 4 share of Σφ_r (%) | E\|R\| |
|---|---|---|---|---|---|---|---|
| (literacy) | 0.00 | 4.586 | 61.0 | 16.9 / 3.2 | 69.0 | 21.1 | 5.71 |
| AND | 0.25 | 6.318 | 78.8 | 23.6 / 6.8 | 64.5 | 32.9 | 30.81 |
| AND | 0.50 | 6.730 | 82.5 | 36.6 / 6.3 | 58.4 | 35.3 | 30.95 |
| AND | 0.75 | 4.794 | 73.3 | 35.0 / 3.3 | 49.5 | 17.7 | 13.81 |
| AND | 1.00 | 4.123 | 57.0 | 24.0 / 0 | 34.4 | 0 | 1.66 |
| XOR | 0.25 | 5.661 | 75.1 | 20.5 / 13.9 | 62.1 | 21.8 | 22.29 |
| XOR | 0.50 | 4.840 | 73.9 | 31.9 / 24.0 | 51.9 | 26.7 | 25.58 |
| XOR | 0.75 | 2.640 | 57.0 | 49.5 / 12.4 | 41.7 | 11.8 | 12.22 |
| XOR | 1.00 | 2.323 | 46.8 | 64.4 / 0 | 35.6 | – | 0.00 |
| W_AND_NOT_C | 0.25 | 3.219 | 65.3 | 15.5 / 4.4 | 61.9 | 14.7 | 11.16 |
| W_AND_NOT_C | 0.50 | 1.520 | 58.1 | 24.3 / 4.3 | 66.6 | 3.9 | 3.93 |
| W_AND_NOT_C | 0.75 | 1.316 | 47.8 | 19.6 / 1.2 | 60.2 | 0 | 0.93 |
| W_AND_NOT_C | 1.00 | 1.233 | 39.3 | 0 / 0 | 50.1 | – | 0.00 |

Takeaways:
1. **The middle of the dial is the most relational.** For AND and XOR, the share of Φ in relations plus self-relations peaks at α = 0.25–0.5 (AND 82.5% at α = 0.5). E|R| jumps from 5.7 to about 31 (AND) and about 26 (XOR).
2. **Third-order distinctions are a transition phenomenon.** They peak mid-dial (XOR 24.0% of Σφ_d at α = 0.5; AND 6.8% at α = 0.25) and vanish at α = 1 for every gate.
3. **XOR ends with a second-order anatomy.** At α = 1, 64.4% of Σφ_d is second-order, while AND ends at 24.0% and W_AND_NOT_C at 0%.
4. **Mediator anchoring falls along the dial** from 69.0% (literacy) to 34–50% at α = 1.

## PyPhi 2.0 audit
- 0 errors across 23 systems and 184 states. No state was flagged `big_phi_is_lower_bound`.
- `big_phi == Σφ_d + Σφ_r(degree ≥ 2)` fails (max gap 4.106), because `big_phi` adds self-relations. `big_phi == Σφ_d + Σφ_self + Σφ_r(≥2)` holds with max error 0.0.
- `relations.materialize()` agrees with `num_relations()`, `sum_phi()` and `degree_spectrum()` in all 64 Part A states, and every relation has at least one face. No new PyPhi 2.0 bug was found.
