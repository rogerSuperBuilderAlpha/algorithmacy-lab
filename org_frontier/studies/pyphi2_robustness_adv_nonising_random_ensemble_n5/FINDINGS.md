# Study 135 Findings: Non-Ising Random Boolean Ensemble Across 30 Five-Unit Graphs

- **Evaluations:** 1,920 | **maxDiff:** `5.551e-17` | **PR #185:** `12.532s/4.72MB` vs main `43.72s/24.31MB` (**3.49x faster**)

## Results (PR #185)
- IIT_4_0_2026 | xor      | oneway: whole_pos=0/160, users{2,3,4}_pos=2/5 | recip: mean_pos=32.0/32 (100.0%), mean_phi=0.86081
- IIT_4_0_2026 | majority | oneway: whole_pos=0/160, users{2,3,4}_pos=0/5 | recip: mean_pos=1.0/32 (3.1%), mean_phi=0.01345
- IIT_4_0_2026 | mixed    | oneway: whole_pos=0/160, users{2,3,4}_pos=3/5 | recip: mean_pos=9.0/32 (28.1%), mean_phi=0.07886
- IIT_4_0_2023 | xor      | oneway: whole_pos=0/160, users{2,3,4}_pos=2/5 | recip: mean_pos=32.0/32 (100.0%), mean_phi=0.86081
- IIT_4_0_2023 | majority | oneway: whole_pos=0/160, users{2,3,4}_pos=0/5 | recip: mean_pos=1.0/32 (3.1%), mean_phi=0.01345
- IIT_4_0_2023 | mixed    | oneway: whole_pos=0/160, users{2,3,4}_pos=3/5 | recip: mean_pos=9.0/32 (28.1%), mean_phi=0.08508
