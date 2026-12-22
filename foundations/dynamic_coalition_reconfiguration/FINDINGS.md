# Findings: Dynamic Coalitions and Minority Voice Under Algorithmic Mediation (W1, W2, W3, S)

PyPhi 2.0 main 929093f0, IIT_4_0_2026, eps = 0.05, exact minimal cm, 60 systems. Max stationary residual 1.8e-15. No exceptions, warnings or NaNs. At c = 0 the four architectures coincide (verified).

## Answers

1. COALITION_2V1: the 2v1 coalition never forms a complex that includes the minority W3 as part of the full organization once c > 0 (full 4-node mass is 0 except AND/OR c = 0.3 at 1.4%). What it expels depends on the gate:
- AND/OR (identical by symmetry): the coalition expels both. {W1, W2} alone is a complex on 98.2% (c = 0.3) and 99.3% (c = 0.7) of pi; S belongs to a complex on only 7.4% / 5.0%, W3 on 7.0% / 4.3%.
- PASSIVE: S is kept, W3 is pushed out of the main complex. S is in a complex on 100% of pi; {W1, W2, S} on 57.8% / 57.3%; W3 appears only in the side pair {W1, W2} + {W3, S} (29.9% / 42.7%).
- MAJ: similar to PASSIVE: {W1, W2, S} on 59.5% / 63.2%, S in a complex 80.7% / 91.7%, W3 in a complex 21.2% / 28.5%.
- XOR: protects the minority best for inclusion. c = 0.3: full 4-node complex on 70.8%, W3 in a complex 75.5%. c = 0.7: full 35.7% and {W1, W2} + {W3, S} 55.3%, so W3 is in a complex on 91.0% (paired with S), S on 100%.
So the coalition expels the minority W3 from the main complex under every gate, and expels S as well only under AND/OR. Under XOR, W3 survives as a partner of S.

2. Which gate preserves the minority:
- Inclusion in a complex (mean over the 8 systems with c > 0 per gate): XOR 69.2%, PASSIVE 33.9%, MAJ 31.9%, AND = OR 24.3%. XOR is clearly best.
- Causal share alpha_W3 (same average): MAJ 19.5%, PASSIVE 19.0%, AND = OR 18.6%, XOR 17.7%.
- The two measures disagree: XOR keeps W3 inside a complex but gives it the lowest causal share; MAJ gives the highest causal share but rarely keeps W3 in a complex under asymmetric architectures.
- Within COALITION_2V1 (c > 0): alpha_W3 MAJ 18.3%, PASSIVE 17.9%, AND/OR 16.3%, XOR 15.0%; W3-in-complex XOR 83.3%, PASSIVE 36.3%, MAJ 24.8%, AND/OR 5.6%.
- Within the three asymmetric architectures: alpha_W3 MAJ 17.9%, PASSIVE 17.4%, AND/OR 16.6%, XOR 16.0%; W3-in-complex XOR 61.8%, PASSIVE 15.9%, MAJ 14.6%, AND/OR 3.0%.
- GATEKEEPER_FEED at c = 0.7 excludes W3 from every complex for all gates (W3-in-complex 0.0% for PASSIVE, AND, OR, XOR; 5.1% for MAJ), and the outsider-excluded complex {W1, W2, S} dominates for XOR (86.9%), MAJ (58.8%) and PASSIVE (52.1%).
- HIERARCHICAL_LEADER: only XOR keeps the full complex (69.1% at c = 0.3, 76.8% at c = 0.7); other gates leave mostly {W1, S} dyads or no complex.
- EQUAL_STAR (symmetric peers): as c rises, alpha_W3 rises for all gates and alpha_S falls (e.g. PASSIVE alpha_S 42.0% -> 24.0%); at c = 0.7 AND/OR and MAJ form the human-only complex {W1, W2, W3} (61.2%, 65.4%), expelling S instead of any human.

## PyPhi 2.0 audit

No exceptions, warnings, NaNs or non-finite values. Minimal cm and cm = ones give identical phi_s and Phi in all 60 systems. No new bug; no reproducer.

## Full table

| Architecture | Gate | c | P(W1=W2) | P(W3=W1) | E[phi_s] | E[Phi] | full4 % | {W1,W2,W3} % | {W1,W2} % | {W1,W2,S} % | other % | empty % | W3 in complex % | S in complex % | aW1 | aW2 | aW3 | aS | top complexes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EQUAL_STAR | PASSIVE | 0.0 | 0.905 | 0.905 | 0.05049 | 28.160 | 85.8 | 0.0 | 0.0 | 0.0 | 14.2 | 0.0 | 90.5 | 100.0 | 0.194 | 0.194 | 0.194 | 0.420 | W1W2W3S 85.8%; W2S 4.8%; W1S 4.8% |
| EQUAL_STAR | PASSIVE | 0.3 | 0.793 | 0.793 | 0.07852 | 103.268 | 54.2 | 0.0 | 5.7 | 0.0 | 25.4 | 14.7 | 76.0 | 85.3 | 0.227 | 0.227 | 0.227 | 0.318 | W1W2W3S 54.2%; none 14.7%; W1W2 + W3S 5.7% |
| EQUAL_STAR | PASSIVE | 0.7 | 0.741 | 0.741 | 0.13257 | 297.264 | 53.5 | 7.7 | 12.9 | 0.0 | 25.9 | 0.0 | 100.0 | 92.3 | 0.253 | 0.253 | 0.253 | 0.240 | W1W2W3S 53.5%; W1S + W2W3 12.9%; W1W3 + W2S 12.9% |
| EQUAL_STAR | AND | 0.0 | 0.905 | 0.905 | 0.01222 | 10.193 | 4.1 | 0.0 | 0.0 | 0.0 | 3.5 | 92.3 | 5.3 | 7.7 | 0.189 | 0.189 | 0.189 | 0.432 | none 92.3%; W1W2W3S 4.1%; W3S 1.2% |
| EQUAL_STAR | AND | 0.3 | 0.835 | 0.835 | 0.03492 | 109.784 | 70.8 | 0.0 | 5.9 | 0.0 | 16.7 | 6.5 | 84.7 | 76.7 | 0.230 | 0.230 | 0.230 | 0.311 | W1W2W3S 70.8%; none 6.5%; W2W3 5.6% |
| EQUAL_STAR | AND | 0.7 | 0.767 | 0.767 | 0.04049 | 165.053 | 3.8 | 61.2 | 11.6 | 0.0 | 23.3 | 0.0 | 91.9 | 14.3 | 0.262 | 0.262 | 0.262 | 0.213 | W1W2W3 61.2%; W2W3 8.1%; W1W2 8.1% |
| EQUAL_STAR | OR | 0.0 | 0.905 | 0.905 | 0.01222 | 10.193 | 4.1 | 0.0 | 0.0 | 0.0 | 3.5 | 92.3 | 5.3 | 7.7 | 0.189 | 0.189 | 0.189 | 0.432 | none 92.3%; W1W2W3S 4.1%; W1S 1.2% |
| EQUAL_STAR | OR | 0.3 | 0.835 | 0.835 | 0.03492 | 109.784 | 70.8 | 0.0 | 5.9 | 0.0 | 16.7 | 6.5 | 84.7 | 76.7 | 0.230 | 0.230 | 0.230 | 0.311 | W1W2W3S 70.8%; none 6.5%; W2W3 5.6% |
| EQUAL_STAR | OR | 0.7 | 0.767 | 0.767 | 0.04049 | 165.053 | 3.8 | 61.2 | 11.6 | 0.0 | 23.3 | 0.0 | 91.9 | 14.3 | 0.262 | 0.262 | 0.262 | 0.213 | W1W2W3 61.2%; W1W2 8.1%; W2W3 8.1% |
| EQUAL_STAR | XOR | 0.0 | 0.905 | 0.905 | 0.18856 | 1.936 | 85.8 | 0.0 | 0.0 | 0.0 | 0.0 | 14.2 | 85.8 | 85.8 | 0.171 | 0.171 | 0.171 | 0.487 | W1W2W3S 85.8%; none 14.2% |
| EQUAL_STAR | XOR | 0.3 | 0.770 | 0.770 | 0.14551 | 108.950 | 65.5 | 0.0 | 0.0 | 6.0 | 28.6 | 0.0 | 83.0 | 100.0 | 0.215 | 0.215 | 0.215 | 0.356 | W1W2W3S 65.5%; W2W3S 6.0%; W1W3S 6.0% |
| EQUAL_STAR | XOR | 0.7 | 0.689 | 0.689 | 0.11874 | 225.479 | 40.1 | 13.3 | 15.5 | 0.0 | 31.1 | 0.0 | 100.0 | 86.7 | 0.243 | 0.243 | 0.243 | 0.270 | W1W2W3S 40.1%; W1S + W2W3 15.5%; W1W3 + W2S 15.5% |
| EQUAL_STAR | MAJ | 0.0 | 0.905 | 0.905 | 0.00000 | 23.348 | 0.0 | 0.0 | 0.0 | 4.8 | 9.5 | 85.8 | 9.5 | 14.2 | 0.200 | 0.200 | 0.200 | 0.399 | none 85.8%; W1W2S 4.8%; W1W3S 4.8% |
| EQUAL_STAR | MAJ | 0.3 | 0.810 | 0.810 | 0.03767 | 101.192 | 60.0 | 0.0 | 5.7 | 3.8 | 19.0 | 11.5 | 79.0 | 71.4 | 0.231 | 0.231 | 0.231 | 0.307 | W1W2W3S 60.0%; none 11.5%; W2W3 5.7% |
| EQUAL_STAR | MAJ | 0.7 | 0.770 | 0.770 | 0.10403 | 400.619 | 0.0 | 65.4 | 11.5 | 0.0 | 23.0 | 0.0 | 88.5 | 0.0 | 0.254 | 0.254 | 0.254 | 0.239 | W1W2W3 65.4%; W2W3 11.5%; W1W3 11.5% |
| COALITION_2V1 | PASSIVE | 0.0 | 0.905 | 0.905 | 0.05049 | 28.160 | 85.8 | 0.0 | 0.0 | 0.0 | 14.2 | 0.0 | 90.5 | 100.0 | 0.194 | 0.194 | 0.194 | 0.420 | W1W2W3S 85.8%; W2S 4.8%; W1S 4.8% |
| COALITION_2V1 | PASSIVE | 0.3 | 0.783 | 0.829 | 0.03842 | 93.319 | 0.0 | 0.0 | 29.9 | 57.8 | 12.3 | 0.0 | 29.9 | 100.0 | 0.227 | 0.227 | 0.180 | 0.367 | W1W2S 57.8%; W1W2 + W3S 29.9%; W2S 6.2% |
| COALITION_2V1 | PASSIVE | 0.7 | 0.689 | 0.751 | 0.04933 | 36.535 | 0.0 | 0.0 | 42.7 | 57.3 | 0.0 | 0.0 | 42.7 | 100.0 | 0.264 | 0.264 | 0.178 | 0.294 | W1W2S 57.3%; W1W2 + W3S 42.7% |
| COALITION_2V1 | AND | 0.0 | 0.905 | 0.905 | 0.01222 | 10.193 | 4.1 | 0.0 | 0.0 | 0.0 | 3.5 | 92.3 | 5.3 | 7.7 | 0.189 | 0.189 | 0.189 | 0.432 | none 92.3%; W1W2W3S 4.1%; W3S 1.2% |
| COALITION_2V1 | AND | 0.3 | 0.826 | 0.858 | 0.00401 | 5.412 | 1.4 | 0.0 | 98.2 | 0.0 | 0.4 | 0.0 | 7.0 | 7.4 | 0.230 | 0.230 | 0.163 | 0.377 | W1W2 92.6%; W1W2 + W3S 5.6%; W1W2W3S 1.4% |
| COALITION_2V1 | AND | 0.7 | 0.725 | 0.787 | 0.00148 | 4.743 | 0.0 | 0.0 | 99.3 | 0.7 | 0.0 | 0.0 | 4.3 | 5.0 | 0.276 | 0.276 | 0.163 | 0.284 | W1W2 95.0%; W1W2 + W3S 4.3%; W1W2S 0.7% |
| COALITION_2V1 | OR | 0.0 | 0.905 | 0.905 | 0.01222 | 10.193 | 4.1 | 0.0 | 0.0 | 0.0 | 3.5 | 92.3 | 5.3 | 7.7 | 0.189 | 0.189 | 0.189 | 0.432 | none 92.3%; W1W2W3S 4.1%; W1S 1.2% |
| COALITION_2V1 | OR | 0.3 | 0.826 | 0.858 | 0.00401 | 5.412 | 1.4 | 0.0 | 98.2 | 0.0 | 0.4 | 0.0 | 7.0 | 7.4 | 0.230 | 0.230 | 0.163 | 0.377 | W1W2 92.6%; W1W2 + W3S 5.6%; W1W2W3S 1.4% |
| COALITION_2V1 | OR | 0.7 | 0.725 | 0.787 | 0.00148 | 4.743 | 0.0 | 0.0 | 99.3 | 0.7 | 0.0 | 0.0 | 4.3 | 5.0 | 0.276 | 0.276 | 0.163 | 0.284 | W1W2 95.0%; W1W2 + W3S 4.3%; W1W2S 0.7% |
| COALITION_2V1 | XOR | 0.0 | 0.905 | 0.905 | 0.18856 | 1.936 | 85.8 | 0.0 | 0.0 | 0.0 | 0.0 | 14.2 | 85.8 | 85.8 | 0.171 | 0.171 | 0.171 | 0.487 | W1W2W3S 85.8%; none 14.2% |
| COALITION_2V1 | XOR | 0.3 | 0.772 | 0.822 | 0.18257 | 5.432 | 70.8 | 0.0 | 4.7 | 1.7 | 22.8 | 0.0 | 75.5 | 100.0 | 0.214 | 0.214 | 0.157 | 0.414 | W1W2W3S 70.8%; W2S 11.4%; W1S 11.4% |
| COALITION_2V1 | XOR | 0.7 | 0.634 | 0.695 | 0.08241 | 7.646 | 35.7 | 0.0 | 55.3 | 9.0 | 0.0 | 0.0 | 91.0 | 100.0 | 0.256 | 0.256 | 0.142 | 0.346 | W1W2 + W3S 55.3%; W1W2W3S 35.7%; W1W2S 9.0% |
| COALITION_2V1 | MAJ | 0.0 | 0.905 | 0.905 | 0.00000 | 23.348 | 0.0 | 0.0 | 0.0 | 4.8 | 9.5 | 85.8 | 9.5 | 14.2 | 0.200 | 0.200 | 0.200 | 0.399 | none 85.8%; W1W2S 4.8%; W1W3S 4.8% |
| COALITION_2V1 | MAJ | 0.3 | 0.788 | 0.832 | 0.00000 | 25.595 | 0.0 | 0.0 | 40.5 | 59.5 | 0.0 | 0.0 | 21.2 | 80.7 | 0.229 | 0.229 | 0.187 | 0.354 | W1W2S 59.5%; W1W2 + W3S 21.2%; W1W2 19.3% |
| COALITION_2V1 | MAJ | 0.7 | 0.715 | 0.777 | 0.00000 | 43.981 | 0.0 | 0.0 | 36.8 | 63.2 | 0.0 | 0.0 | 28.5 | 91.7 | 0.264 | 0.264 | 0.179 | 0.292 | W1W2S 63.2%; W1W2 + W3S 28.5%; W1W2 8.3% |
| HIERARCHICAL_LEADER | PASSIVE | 0.0 | 0.905 | 0.905 | 0.05049 | 28.160 | 85.8 | 0.0 | 0.0 | 0.0 | 14.2 | 0.0 | 90.5 | 100.0 | 0.194 | 0.194 | 0.194 | 0.420 | W1W2W3S 85.8%; W2S 4.8%; W1S 4.8% |
| HIERARCHICAL_LEADER | PASSIVE | 0.3 | 0.818 | 0.818 | 0.03731 | 38.526 | 0.0 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 4.7 | 100.0 | 0.257 | 0.188 | 0.188 | 0.367 | W1S 90.6%; W3S 4.7%; W2S 4.7% |
| HIERARCHICAL_LEADER | PASSIVE | 0.7 | 0.717 | 0.717 | 0.09902 | 46.238 | 17.9 | 0.0 | 0.0 | 0.0 | 82.1 | 0.0 | 17.9 | 100.0 | 0.341 | 0.184 | 0.184 | 0.291 | W1S 82.1%; W1W2W3S 17.9% |
| HIERARCHICAL_LEADER | AND | 0.0 | 0.905 | 0.905 | 0.01222 | 10.193 | 4.1 | 0.0 | 0.0 | 0.0 | 3.5 | 92.3 | 5.3 | 7.7 | 0.189 | 0.189 | 0.189 | 0.432 | none 92.3%; W1W2W3S 4.1%; W3S 1.2% |
| HIERARCHICAL_LEADER | AND | 0.3 | 0.858 | 0.858 | 0.00349 | 3.464 | 1.2 | 0.0 | 0.0 | 0.0 | 9.4 | 89.4 | 3.2 | 10.6 | 0.267 | 0.177 | 0.177 | 0.378 | none 89.4%; W1S 5.4%; W3S 2.0% |
| HIERARCHICAL_LEADER | AND | 0.7 | 0.818 | 0.818 | 0.00128 | 2.812 | 0.5 | 0.0 | 0.0 | 0.0 | 8.7 | 90.8 | 1.9 | 9.2 | 0.373 | 0.173 | 0.173 | 0.282 | none 90.8%; W1S 5.7%; W3S 1.5% |
| HIERARCHICAL_LEADER | OR | 0.0 | 0.905 | 0.905 | 0.01222 | 10.193 | 4.1 | 0.0 | 0.0 | 0.0 | 3.5 | 92.3 | 5.3 | 7.7 | 0.189 | 0.189 | 0.189 | 0.432 | none 92.3%; W1W2W3S 4.1%; W1S 1.2% |
| HIERARCHICAL_LEADER | OR | 0.3 | 0.858 | 0.858 | 0.00349 | 3.464 | 1.2 | 0.0 | 0.0 | 0.0 | 9.4 | 89.4 | 3.2 | 10.6 | 0.267 | 0.177 | 0.177 | 0.378 | none 89.4%; W1S 5.4%; W3S 2.0% |
| HIERARCHICAL_LEADER | OR | 0.7 | 0.818 | 0.818 | 0.00128 | 2.812 | 0.5 | 0.0 | 0.0 | 0.0 | 8.7 | 90.8 | 1.9 | 9.2 | 0.373 | 0.173 | 0.173 | 0.282 | none 90.8%; W1S 5.7%; W2S 1.5% |
| HIERARCHICAL_LEADER | XOR | 0.0 | 0.905 | 0.905 | 0.18856 | 1.936 | 85.8 | 0.0 | 0.0 | 0.0 | 0.0 | 14.2 | 85.8 | 85.8 | 0.171 | 0.171 | 0.171 | 0.487 | W1W2W3S 85.8%; none 14.2% |
| HIERARCHICAL_LEADER | XOR | 0.3 | 0.807 | 0.807 | 0.17573 | 2.139 | 69.1 | 0.0 | 0.0 | 0.0 | 30.9 | 0.0 | 76.8 | 100.0 | 0.236 | 0.174 | 0.174 | 0.416 | W1W2W3S 69.1%; W1S 23.2%; W2W3S 7.7% |
| HIERARCHICAL_LEADER | XOR | 0.7 | 0.676 | 0.676 | 0.29870 | 2.515 | 76.8 | 0.0 | 0.0 | 0.0 | 23.2 | 0.0 | 76.8 | 100.0 | 0.296 | 0.179 | 0.179 | 0.346 | W1W2W3S 76.8%; W1S 23.2% |
| HIERARCHICAL_LEADER | MAJ | 0.0 | 0.905 | 0.905 | 0.00000 | 23.348 | 0.0 | 0.0 | 0.0 | 4.8 | 9.5 | 85.8 | 9.5 | 14.2 | 0.200 | 0.200 | 0.200 | 0.399 | none 85.8%; W1W2S 4.8%; W1W3S 4.8% |
| HIERARCHICAL_LEADER | MAJ | 0.3 | 0.824 | 0.824 | 0.00000 | 20.074 | 0.0 | 0.0 | 0.0 | 0.0 | 28.0 | 72.0 | 17.6 | 28.0 | 0.263 | 0.192 | 0.192 | 0.354 | none 72.0%; W3S 10.4%; W2S 10.4% |
| HIERARCHICAL_LEADER | MAJ | 0.7 | 0.745 | 0.745 | 0.01598 | 19.509 | 5.4 | 0.0 | 0.0 | 0.0 | 19.1 | 75.5 | 10.7 | 24.5 | 0.326 | 0.192 | 0.192 | 0.289 | none 75.5%; W1S 8.4%; W1W2W3S 5.4% |
| GATEKEEPER_FEED | PASSIVE | 0.0 | 0.905 | 0.905 | 0.05049 | 28.160 | 85.8 | 0.0 | 0.0 | 0.0 | 14.2 | 0.0 | 90.5 | 100.0 | 0.194 | 0.194 | 0.194 | 0.420 | W1W2W3S 85.8%; W2S 4.8%; W1S 4.8% |
| GATEKEEPER_FEED | PASSIVE | 0.3 | 0.817 | 0.817 | 0.02505 | 38.366 | 0.0 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 0.0 | 100.0 | 0.263 | 0.193 | 0.170 | 0.375 | W1S 75.4%; W2S 24.6% |
| GATEKEEPER_FEED | PASSIVE | 0.7 | 0.720 | 0.720 | 0.01954 | 18.964 | 0.0 | 0.0 | 0.0 | 52.1 | 47.9 | 0.0 | 0.0 | 100.0 | 0.356 | 0.197 | 0.142 | 0.305 | W1W2S 52.1%; W1S 47.9% |
| GATEKEEPER_FEED | AND | 0.0 | 0.905 | 0.905 | 0.01222 | 10.193 | 4.1 | 0.0 | 0.0 | 0.0 | 3.5 | 92.3 | 5.3 | 7.7 | 0.189 | 0.189 | 0.189 | 0.432 | none 92.3%; W1W2W3S 4.1%; W3S 1.2% |
| GATEKEEPER_FEED | AND | 0.3 | 0.854 | 0.854 | 0.00473 | 3.125 | 1.6 | 0.0 | 0.0 | 0.0 | 21.0 | 77.4 | 1.8 | 22.6 | 0.268 | 0.183 | 0.167 | 0.382 | none 77.4%; W2S 11.0%; W1S 9.8% |
| GATEKEEPER_FEED | AND | 0.7 | 0.808 | 0.808 | 0.00131 | 2.864 | 0.0 | 0.0 | 0.0 | 4.1 | 19.2 | 76.6 | 0.0 | 23.4 | 0.372 | 0.185 | 0.150 | 0.293 | none 76.6%; W1S 10.9%; W2S 8.3% |
| GATEKEEPER_FEED | OR | 0.0 | 0.905 | 0.905 | 0.01222 | 10.193 | 4.1 | 0.0 | 0.0 | 0.0 | 3.5 | 92.3 | 5.3 | 7.7 | 0.189 | 0.189 | 0.189 | 0.432 | none 92.3%; W1W2W3S 4.1%; W1S 1.2% |
| GATEKEEPER_FEED | OR | 0.3 | 0.854 | 0.854 | 0.00473 | 3.125 | 1.6 | 0.0 | 0.0 | 0.0 | 21.0 | 77.4 | 1.8 | 22.6 | 0.268 | 0.183 | 0.167 | 0.382 | none 77.4%; W2S 11.0%; W1S 9.8% |
| GATEKEEPER_FEED | OR | 0.7 | 0.808 | 0.808 | 0.00131 | 2.864 | 0.0 | 0.0 | 0.0 | 4.1 | 19.2 | 76.6 | 0.0 | 23.4 | 0.372 | 0.185 | 0.150 | 0.293 | none 76.6%; W1S 10.9%; W2S 8.3% |
| GATEKEEPER_FEED | XOR | 0.0 | 0.905 | 0.905 | 0.18856 | 1.936 | 85.8 | 0.0 | 0.0 | 0.0 | 0.0 | 14.2 | 85.8 | 85.8 | 0.171 | 0.171 | 0.171 | 0.487 | W1W2W3S 85.8%; none 14.2% |
| GATEKEEPER_FEED | XOR | 0.3 | 0.804 | 0.804 | 0.14848 | 2.447 | 44.4 | 0.0 | 0.0 | 17.6 | 38.0 | 0.0 | 50.4 | 100.0 | 0.246 | 0.182 | 0.160 | 0.412 | W1W2W3S 44.4%; W1S 31.9%; W1W2S 17.6% |
| GATEKEEPER_FEED | XOR | 0.7 | 0.657 | 0.657 | 0.04428 | 3.008 | 0.0 | 0.0 | 0.0 | 86.9 | 13.1 | 0.0 | 0.0 | 100.0 | 0.320 | 0.192 | 0.149 | 0.339 | W1W2S 86.9%; W1S 13.1% |
| GATEKEEPER_FEED | MAJ | 0.0 | 0.905 | 0.905 | 0.00000 | 23.348 | 0.0 | 0.0 | 0.0 | 4.8 | 9.5 | 85.8 | 9.5 | 14.2 | 0.200 | 0.200 | 0.200 | 0.399 | none 85.8%; W1W2S 4.8%; W1W3S 4.8% |
| GATEKEEPER_FEED | MAJ | 0.3 | 0.821 | 0.821 | 0.00000 | 16.822 | 0.0 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 4.4 | 100.0 | 0.267 | 0.195 | 0.174 | 0.364 | W1S 77.6%; W2S 17.9%; W3S 4.4% |
| GATEKEEPER_FEED | MAJ | 0.7 | 0.729 | 0.729 | 0.01905 | 10.893 | 5.1 | 0.0 | 0.0 | 58.8 | 36.1 | 0.0 | 5.1 | 100.0 | 0.350 | 0.199 | 0.147 | 0.304 | W1W2S 58.8%; W1S 31.2%; W1W2W3S 5.1% |
