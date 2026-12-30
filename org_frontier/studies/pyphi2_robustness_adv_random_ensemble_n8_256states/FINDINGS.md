# Study 139 Findings: Exhaustive 256-State Coverage Across 4 Random Eight-Unit Ising Graphs

- **Evaluations:** 2,048 | **maxDiff:** `4.879e-19` | **PR #185:** `9.395s/11.124MB` vs main `336.999s/77.657MB` (**35.87x faster, 6.98x less RAM**)

## Results (PR #185)
- One-way (2 graphs x 256 states): 0/512 positive under both 2023 and 2026.
- Reciprocal (2 graphs x 256 states): pos=[4/256 (1.56%), 2/256 (0.78%)], mean=3.0/256 (1.17%) under both 2023 and 2026.
