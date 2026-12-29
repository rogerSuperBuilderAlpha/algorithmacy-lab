# Study 85 Findings: Exact SIA Scaling Across n=6..10 Audited Ising Hierarchies

- **Evaluations:** 20 (PR #185 n=6..10) & 16 (main n=6..9) | **n=6..9 maxPhiDiff:** `1.041e-17`

## Scaling Table
- n=6: aud=0.0 phi=0.000000, aud=0.8 phi=0.006141 | PR #185 0.7542s/11.664MB vs main 1.517s/27.61MB (2.0x faster)
- n=7: aud=0.0 phi=0.000000, aud=0.8 phi=0.003669 | PR #185 0.1018s/7.666MB vs main 0.3397s/6.221MB (3.3x faster)
- n=8: aud=0.0 phi=0.000000, aud=0.8 phi=0.002143 | PR #185 0.0425s/0.305MB vs main 1.429s/48.037MB (33.6x faster)
- n=9: aud=0.0 phi=0.000000, aud=0.8 phi=0.001231 | PR #185 0.0442s/0.375MB vs main 11.754s/23.874MB (265.9x faster)
- n=10: aud=0.0 phi=0.000000, aud=0.8 phi=0.000699 | PR #185 0.0516s/0.76MB (PR #185 frontier)
