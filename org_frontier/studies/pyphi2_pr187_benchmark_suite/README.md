# Reproducible Benchmark Suite: main (bffcf18e) vs PR #187 (404a74b81) vs PR #187 + PW-16

## Headline Speedups (0.00e+00 numerical diff across all comparable workloads)
- **Asymmetric `maximal_complex()`:** PR #187 vs `main` = **`2.87x` (`n=5`), `2.99x` (`n=6`), `4.25x` (`n=7`), `9.15x` (`n=8`, `1.984s → 0.217s`)**.
- **Symmetric `maximal_complex()`:** PR #187 vs `main` = **`7.34x` (`n=6`), `26.38x` (`n=8`, `2.991s → 0.113s`)**.
- **Full `analyze()`:** **`1.83x` (`n=4`), `2.09x` (`n=5`)**; `actual.account()` (`n=4`): **`1.10x`**.
- **Large-`n` `UPPER_BOUND` (PR #187 only):** `0.096s` (`n=14`), `0.102s` (`n=16`), `0.519s` (`n=20`), `0.127s` (`n=24`).
- **PR #187 + `PW-16`:** `0.00e+00` diff across all 15 workloads; `1.54x` faster on `ub_n20` (`0.519s → 0.337s`).

## Reproduce
```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
