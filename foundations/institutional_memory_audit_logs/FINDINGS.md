# FINDINGS: Institutional Memory and Audit Logs alongside Algorithmic Mediation

PyPhi 2.0 `main` `929093f0`, `IIT_4_0_2026`, $\epsilon = 0.05$. All 60 systems × 16 states were computed exactly (complexes, sia, full CES, and actual causation), with 0 errors. Stationary residuals are below $10^{-12}$.

## Answer to the core question
**Partly.**
- **The consensus ledger does not uniquely break algorithmic causal dominance.** As humans consult memory more ($\gamma \uparrow$), the algorithm's causal share $\alpha_S$ falls for *every* memory type, including the diary and the audit log. At $\gamma = 1$, the ledger's $\alpha_S$ (0.082–0.181) is close to the diary's (0.081–0.167). The ledger's distinctive effect is on complexes: it rarely absorbs $M$ ($P(M \in \text{MC}) \le 0.345$), and at $\gamma = 1$ it mostly dissolves the organization (no complex in 65.5–83.6% of the mass) rather than cleanly expelling $S$ from a surviving complex.
- **The algorithmic audit log does reinforce algorithmic dominance, in relative terms.** At every gate and every $\gamma$, its $\alpha_S$ is higher than both the diary's and the ledger's. For example, at $\gamma = 0$ XOR gives $\alpha_S = 0.486$ with the audit log, against 0.386 (diary) and 0.403 (ledger). At $\gamma = 1$, XOR gives 0.248 with the audit log, against 0.165 and 0.154. In absolute terms $\alpha_S$ still falls with $\gamma$.
- **The audit log never lets a surviving complex exclude $S$.** In every audit-log system, the mass where a complex exists but leaves $S$ out is 0.000. At high $\gamma$, $M$ joins $S$ instead: XOR forms `WSCM` (90.5% at $\gamma = 1$), and `W_AND_NOT_C` forms `WSM`/`SCM` (91%).
- **The human diary is the memory that expels $S$.** At $\gamma = 1$ the main complex is `WM` in 100% of the mass for all four gates, so $P(S \notin \text{MC}) = 1$ and $P(M \in \text{MC}) = 1$.

## Headline numbers at γ = 1 (humans follow memory only)

| gate | memory | α_S | α_M | P(M∈MC) | P(S∉MC) | P(S∉MC ∧ complex exists) | P(no complex) | dominant partition |
|---|---|---|---|---|---|---|---|---|
| AND | human_diary | 0.117 | 0.353 | 1.000 | 1.000 | 1.000 | 0.000 | WM |
| AND | consensus_ledger | 0.099 | 0.357 | 0.164 | 1.000 | 0.164 | 0.836 | none |
| AND | algo_audit_log | 0.219 | 0.368 | 0.206 | 0.794 | 0.000 | 0.794 | none |
| XOR | human_diary | 0.165 | 0.386 | 1.000 | 1.000 | 1.000 | 0.000 | WM |
| XOR | consensus_ledger | 0.154 | 0.353 | 0.164 | 1.000 | 0.164 | 0.836 | none |
| XOR | algo_audit_log | 0.248 | 0.371 | 0.905 | 0.095 | 0.000 | 0.095 | WSCM |
| MAJ | human_diary | 0.167 | 0.325 | 1.000 | 1.000 | 1.000 | 0.000 | WM |
| MAJ | consensus_ledger | 0.181 | 0.296 | 0.164 | 1.000 | 0.164 | 0.836 | none |
| MAJ | algo_audit_log | 0.284 | 0.327 | 0.282 | 0.718 | 0.000 | 0.718 | none |
| W_AND_NOT_C | human_diary | 0.081 | 0.427 | 1.000 | 1.000 | 1.000 | 0.000 | WM |
| W_AND_NOT_C | consensus_ledger | 0.082 | 0.392 | 0.345 | 1.000 | 0.345 | 0.655 | none |
| W_AND_NOT_C | algo_audit_log | 0.208 | 0.425 | 0.911 | 0.089 | 0.000 | 0.089 | WSM |

## Other findings
1. **At $\gamma = 0$, $M$ is a read-only sink** (humans ignore it), so $P(M \in \text{MC}) = 0$ in all 12 systems. The memory type still changes the dynamics through its own update: XOR at $\gamma = 0$ has `WSC` in 90.5% of the mass for all three memory types, but with the audit log the remaining 9.5% has no complex, whereas diary and ledger split it into `WS`/`SC` dyads.
2. **Memory fuses most readily with the diary.** $P(M \in \text{MC})$ reaches 0.87–1.00 for the diary at $\gamma \ge 0.5$, but stays $\le 0.35$ for the ledger. With the audit log it is high only for XOR (0.905) and `W_AND_NOT_C` (0.911) at $\gamma = 1$.
3. **AND with the consensus ledger is symmetric under $S \leftrightarrow M$ and $\gamma \leftrightarrow 1-\gamma$.** Both $S$ and $M$ compute $W \wedge C$, so this is an exact automorphism. The size distributions, $\mathbb{E}_\pi[\Phi]$ and the complexes match after relabeling, and $\alpha_S(\gamma) = \alpha_M(1-\gamma)$: 0.357/0.099 at $\gamma = 0$ vs 0.099/0.357 at $\gamma = 1$. This serves as a consistency check on PyPhi's tie handling here, and it passed.
4. **Full-CES $\Phi$ peaks for MAJ with the audit log:** $\mathbb{E}_\pi[\Phi] = 118.83$ at $\gamma = 0.5$, against 12.7 at $\gamma = 0$. This is another relational explosion, while the largest-complex $\varphi_s$ stays below 0.07.

## Full table (all 60 systems)

| gate | memory | γ | size 4/3/2/1/none (%) | P(M∈MC) | P(S∉MC) | P(S∉MC ∧ complex) | none | E_π[φ largest] | E_π[φ_s full] | E_π[Φ] | α_W | α_S | α_C | α_M | dominant partition |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AND | human_diary | 0.00 | 0.0/6.9/27.6/0.0/65.5 | 0.000 | 0.655 | 0.000 | 0.655 | 0.0510 | 0.0000 | 4.396 | 0.327 | 0.341 | 0.202 | 0.130 | none |
| AND | human_diary | 0.25 | 0.0/3.8/86.2/0.0/10.0 | 0.609 | 0.708 | 0.609 | 0.100 | 0.1241 | 0.0079 | 4.790 | 0.311 | 0.292 | 0.192 | 0.205 | WM |
| AND | human_diary | 0.50 | 5.8/23.0/71.2/0.0/0.0 | 0.980 | 0.703 | 0.703 | 0.000 | 0.1837 | 0.0137 | 5.227 | 0.300 | 0.247 | 0.186 | 0.268 | WM |
| AND | human_diary | 0.75 | 0.0/11.5/88.5/0.0/0.0 | 0.874 | 0.874 | 0.874 | 0.000 | 0.1875 | 0.0118 | 5.508 | 0.309 | 0.176 | 0.197 | 0.318 | WM |
| AND | human_diary | 1.00 | 0.0/0.0/100.0/0.0/0.0 | 1.000 | 1.000 | 1.000 | 0.000 | 0.1480 | 0.0000 | 4.867 | 0.323 | 0.117 | 0.207 | 0.353 | WM |
| AND | consensus_ledger | 0.00 | 0.0/6.9/9.5/0.0/83.6 | 0.000 | 0.836 | 0.000 | 0.836 | 0.0284 | 0.0000 | 4.480 | 0.272 | 0.357 | 0.272 | 0.099 | none |
| AND | consensus_ledger | 0.25 | 0.0/3.6/12.4/0.0/84.0 | 0.000 | 0.840 | 0.000 | 0.840 | 0.0264 | 0.0060 | 5.104 | 0.257 | 0.308 | 0.257 | 0.178 | none |
| AND | consensus_ledger | 0.50 | 2.0/13.5/1.3/0.0/83.2 | 0.154 | 0.846 | 0.013 | 0.832 | 0.0361 | 0.0060 | 5.186 | 0.245 | 0.255 | 0.245 | 0.255 | none |
| AND | consensus_ledger | 0.75 | 0.0/3.6/12.4/0.0/84.0 | 0.160 | 1.000 | 0.160 | 0.840 | 0.0264 | 0.0060 | 5.104 | 0.257 | 0.178 | 0.257 | 0.308 | none |
| AND | consensus_ledger | 1.00 | 0.0/6.9/9.5/0.0/83.6 | 0.164 | 1.000 | 0.164 | 0.836 | 0.0284 | 0.0000 | 4.480 | 0.272 | 0.099 | 0.272 | 0.357 | none |
| AND | algo_audit_log | 0.00 | 0.0/6.9/9.5/0.0/83.6 | 0.000 | 0.836 | 0.000 | 0.836 | 0.0287 | 0.0000 | 3.930 | 0.205 | 0.457 | 0.205 | 0.133 | none |
| AND | algo_audit_log | 0.25 | 0.0/3.8/16.6/0.0/79.6 | 0.000 | 0.796 | 0.000 | 0.796 | 0.0342 | 0.0063 | 3.017 | 0.193 | 0.406 | 0.193 | 0.208 | none |
| AND | algo_audit_log | 0.50 | 2.5/1.0/18.6/0.0/77.9 | 0.025 | 0.779 | 0.000 | 0.779 | 0.0403 | 0.0073 | 2.914 | 0.185 | 0.346 | 0.185 | 0.284 | none |
| AND | algo_audit_log | 0.75 | 4.3/18.0/0.0/0.0/77.6 | 0.224 | 0.776 | 0.000 | 0.776 | 0.0402 | 0.0117 | 3.417 | 0.194 | 0.265 | 0.194 | 0.347 | none |
| AND | algo_audit_log | 1.00 | 11.1/9.5/0.0/0.0/79.4 | 0.206 | 0.794 | 0.000 | 0.794 | 0.0481 | 0.0322 | 4.280 | 0.206 | 0.219 | 0.206 | 0.368 | none |
| XOR | human_diary | 0.00 | 0.0/90.5/9.5/0.0/0.0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.2150 | 0.0000 | 3.492 | 0.280 | 0.386 | 0.169 | 0.165 | WSC |
| XOR | human_diary | 0.25 | 0.0/56.2/43.8/0.0/0.0 | 0.033 | 0.033 | 0.033 | 0.000 | 0.2957 | 0.1105 | 4.174 | 0.272 | 0.345 | 0.165 | 0.218 | WSC |
| XOR | human_diary | 0.50 | 49.0/15.4/35.6/0.0/0.0 | 1.000 | 0.356 | 0.356 | 0.000 | 0.2455 | 0.1107 | 4.915 | 0.267 | 0.292 | 0.159 | 0.281 | WSCM |
| XOR | human_diary | 0.75 | 0.0/0.0/100.0/0.0/0.0 | 0.935 | 0.935 | 0.935 | 0.000 | 0.2280 | 0.0482 | 4.701 | 0.273 | 0.214 | 0.165 | 0.347 | SC + WM |
| XOR | human_diary | 1.00 | 0.0/0.0/100.0/0.0/0.0 | 1.000 | 1.000 | 1.000 | 0.000 | 0.1480 | 0.0000 | 4.190 | 0.280 | 0.165 | 0.169 | 0.386 | WM |
| XOR | consensus_ledger | 0.00 | 0.0/90.5/9.5/0.0/0.0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.2134 | 0.0000 | 4.017 | 0.242 | 0.403 | 0.242 | 0.112 | WSC |
| XOR | consensus_ledger | 0.25 | 0.0/78.8/21.2/0.0/0.0 | 0.002 | 0.002 | 0.002 | 0.000 | 0.2687 | 0.0881 | 4.775 | 0.239 | 0.360 | 0.239 | 0.163 | WSC |
| XOR | consensus_ledger | 0.50 | 0.0/74.3/25.7/0.0/0.0 | 0.123 | 0.123 | 0.123 | 0.000 | 0.2153 | 0.0935 | 4.655 | 0.233 | 0.284 | 0.233 | 0.250 | WSC |
| XOR | consensus_ledger | 0.75 | 0.0/55.1/19.5/0.0/25.4 | 0.080 | 0.334 | 0.080 | 0.254 | 0.1008 | 0.0496 | 5.374 | 0.236 | 0.220 | 0.236 | 0.308 | WSC |
| XOR | consensus_ledger | 1.00 | 0.0/6.9/9.5/0.0/83.6 | 0.164 | 1.000 | 0.164 | 0.836 | 0.0222 | 0.0000 | 5.371 | 0.246 | 0.154 | 0.246 | 0.353 | none |
| XOR | algo_audit_log | 0.00 | 0.0/90.5/0.0/0.0/9.5 | 0.000 | 0.095 | 0.000 | 0.095 | 0.2009 | 0.0000 | 2.191 | 0.192 | 0.486 | 0.192 | 0.131 | WSC |
| XOR | algo_audit_log | 0.25 | 0.0/79.4/0.0/0.0/20.6 | 0.000 | 0.206 | 0.000 | 0.206 | 0.2299 | 0.0538 | 2.113 | 0.187 | 0.442 | 0.187 | 0.185 | WSC |
| XOR | algo_audit_log | 0.50 | 40.8/33.4/0.0/0.0/25.8 | 0.408 | 0.258 | 0.000 | 0.258 | 0.1944 | 0.1209 | 2.279 | 0.181 | 0.377 | 0.181 | 0.262 | WSCM |
| XOR | algo_audit_log | 0.75 | 79.4/0.0/0.0/0.0/20.6 | 0.794 | 0.206 | 0.000 | 0.206 | 0.2885 | 0.2885 | 2.517 | 0.187 | 0.296 | 0.187 | 0.331 | WSCM |
| XOR | algo_audit_log | 1.00 | 90.5/0.0/0.0/0.0/9.5 | 0.905 | 0.095 | 0.000 | 0.095 | 0.2679 | 0.2679 | 2.703 | 0.190 | 0.248 | 0.190 | 0.371 | WSCM |
| MAJ | human_diary | 0.00 | 0.0/25.0/4.8/4.8/65.5 | 0.000 | 0.655 | 0.000 | 0.655 | 0.0660 | 0.0000 | 14.005 | 0.298 | 0.394 | 0.201 | 0.106 | none |
| MAJ | human_diary | 0.25 | 0.0/16.9/72.9/1.1/9.2 | 0.619 | 0.711 | 0.619 | 0.092 | 0.1308 | 0.0331 | 29.871 | 0.281 | 0.356 | 0.194 | 0.169 | WM |
| MAJ | human_diary | 0.50 | 0.0/25.0/75.0/0.0/0.0 | 0.750 | 0.750 | 0.750 | 0.000 | 0.1871 | 0.0425 | 28.705 | 0.276 | 0.312 | 0.190 | 0.223 | WM |
| MAJ | human_diary | 0.75 | 0.0/0.0/100.0/0.0/0.0 | 1.000 | 1.000 | 1.000 | 0.000 | 0.1802 | 0.0228 | 21.035 | 0.288 | 0.245 | 0.195 | 0.272 | WM |
| MAJ | human_diary | 1.00 | 0.0/0.0/100.0/0.0/0.0 | 1.000 | 1.000 | 1.000 | 0.000 | 0.1480 | 0.0000 | 5.675 | 0.308 | 0.167 | 0.201 | 0.325 | WM |
| MAJ | consensus_ledger | 0.00 | 0.0/25.0/5.6/3.9/65.5 | 0.000 | 0.655 | 0.000 | 0.655 | 0.0626 | 0.0000 | 13.366 | 0.260 | 0.378 | 0.260 | 0.102 | none |
| MAJ | consensus_ledger | 0.25 | 0.0/39.2/14.1/0.0/46.7 | 0.238 | 0.705 | 0.238 | 0.467 | 0.1117 | 0.0513 | 28.400 | 0.245 | 0.352 | 0.245 | 0.158 | none |
| MAJ | consensus_ledger | 0.50 | 16.5/22.1/6.4/0.0/54.9 | 0.308 | 0.604 | 0.055 | 0.549 | 0.1049 | 0.0594 | 28.980 | 0.237 | 0.316 | 0.237 | 0.210 | none |
| MAJ | consensus_ledger | 0.75 | 10.7/16.0/13.4/0.0/59.9 | 0.290 | 0.782 | 0.183 | 0.599 | 0.0586 | 0.0311 | 22.285 | 0.245 | 0.261 | 0.245 | 0.249 | none |
| MAJ | consensus_ledger | 1.00 | 0.0/6.9/9.5/0.0/83.6 | 0.164 | 1.000 | 0.164 | 0.836 | 0.0260 | 0.0000 | 6.358 | 0.261 | 0.181 | 0.261 | 0.296 | none |
| MAJ | algo_audit_log | 0.00 | 0.0/25.0/6.7/2.8/65.5 | 0.000 | 0.655 | 0.000 | 0.655 | 0.0672 | 0.0000 | 12.725 | 0.199 | 0.486 | 0.199 | 0.115 | none |
| MAJ | algo_audit_log | 0.25 | 0.0/10.4/10.5/4.5/74.7 | 0.000 | 0.747 | 0.000 | 0.747 | 0.0560 | 0.0000 | 78.776 | 0.192 | 0.443 | 0.192 | 0.173 | none |
| MAJ | algo_audit_log | 0.50 | 0.0/10.9/11.9/5.0/72.1 | 0.000 | 0.721 | 0.000 | 0.721 | 0.0587 | 0.0000 | 118.831 | 0.188 | 0.399 | 0.188 | 0.226 | none |
| MAJ | algo_audit_log | 0.75 | 10.0/12.7/11.3/0.0/66.0 | 0.154 | 0.660 | 0.000 | 0.660 | 0.0665 | 0.0243 | 70.408 | 0.191 | 0.341 | 0.191 | 0.277 | none |
| MAJ | algo_audit_log | 1.00 | 18.7/9.5/0.0/0.0/71.8 | 0.282 | 0.718 | 0.000 | 0.718 | 0.0718 | 0.0554 | 5.794 | 0.195 | 0.284 | 0.195 | 0.327 | none |
| W_AND_NOT_C | human_diary | 0.00 | 0.0/0.0/95.2/0.0/4.8 | 0.000 | 0.048 | 0.000 | 0.048 | 0.1200 | 0.0000 | 1.721 | 0.344 | 0.351 | 0.159 | 0.146 | WS |
| W_AND_NOT_C | human_diary | 0.25 | 0.8/0.0/97.9/0.0/1.3 | 0.145 | 0.150 | 0.137 | 0.013 | 0.1485 | 0.0011 | 2.776 | 0.324 | 0.298 | 0.158 | 0.220 | WS |
| W_AND_NOT_C | human_diary | 0.50 | 1.2/62.3/36.5/0.0/0.0 | 1.000 | 0.365 | 0.365 | 0.000 | 0.1959 | 0.0027 | 3.248 | 0.312 | 0.248 | 0.154 | 0.286 | WSM |
| W_AND_NOT_C | human_diary | 0.75 | 0.0/0.0/100.0/0.0/0.0 | 0.996 | 0.996 | 0.996 | 0.000 | 0.2026 | 0.0018 | 3.697 | 0.319 | 0.151 | 0.164 | 0.366 | WM |
| W_AND_NOT_C | human_diary | 1.00 | 0.0/0.0/100.0/0.0/0.0 | 1.000 | 1.000 | 1.000 | 0.000 | 0.1480 | 0.0000 | 3.047 | 0.315 | 0.081 | 0.176 | 0.427 | WM |
| W_AND_NOT_C | consensus_ledger | 0.00 | 0.0/0.0/95.2/0.0/4.8 | 0.000 | 0.048 | 0.000 | 0.048 | 0.1193 | 0.0000 | 1.840 | 0.286 | 0.384 | 0.235 | 0.095 | WS |
| W_AND_NOT_C | consensus_ledger | 0.25 | 0.0/0.1/98.1/0.0/1.8 | 0.125 | 0.143 | 0.125 | 0.018 | 0.1562 | 0.0000 | 2.986 | 0.272 | 0.329 | 0.227 | 0.171 | WS |
| W_AND_NOT_C | consensus_ledger | 0.50 | 0.0/0.7/99.3/0.0/0.0 | 0.161 | 0.161 | 0.161 | 0.000 | 0.1576 | 0.0000 | 3.011 | 0.263 | 0.259 | 0.219 | 0.260 | WS |
| W_AND_NOT_C | consensus_ledger | 0.75 | 0.0/0.1/83.0/0.0/17.0 | 0.177 | 0.346 | 0.177 | 0.170 | 0.0853 | 0.0000 | 3.223 | 0.272 | 0.172 | 0.227 | 0.329 | WS |
| W_AND_NOT_C | consensus_ledger | 1.00 | 0.0/6.9/27.6/0.0/65.5 | 0.345 | 1.000 | 0.345 | 0.655 | 0.0512 | 0.0000 | 3.482 | 0.280 | 0.082 | 0.247 | 0.392 | none |
| W_AND_NOT_C | algo_audit_log | 0.00 | 0.0/0.0/95.2/0.0/4.8 | 0.000 | 0.048 | 0.000 | 0.048 | 0.1393 | 0.0000 | 1.183 | 0.207 | 0.481 | 0.163 | 0.149 | WS |
| W_AND_NOT_C | algo_audit_log | 0.25 | 0.0/0.0/91.5/0.0/8.5 | 0.000 | 0.085 | 0.000 | 0.085 | 0.1399 | 0.0000 | 1.516 | 0.199 | 0.422 | 0.163 | 0.216 | WS |
| W_AND_NOT_C | algo_audit_log | 0.50 | 0.0/1.4/88.5/0.0/10.1 | 0.014 | 0.101 | 0.000 | 0.101 | 0.1166 | 0.0000 | 1.511 | 0.191 | 0.357 | 0.159 | 0.293 | WS |
| W_AND_NOT_C | algo_audit_log | 0.75 | 0.0/91.5/0.0/0.0/8.5 | 0.915 | 0.085 | 0.000 | 0.085 | 0.1330 | 0.0000 | 1.963 | 0.198 | 0.274 | 0.164 | 0.364 | WSM |
| W_AND_NOT_C | algo_audit_log | 1.00 | 0.0/91.1/0.0/0.0/8.9 | 0.911 | 0.089 | 0.000 | 0.089 | 0.1335 | 0.0000 | 1.952 | 0.204 | 0.208 | 0.163 | 0.425 | WSM |

Causal shares are stationary-weighted over all 16 states, each paired with its most likely successor.

## PyPhi 2.0 audit
- `Substrate.complexes`, `System.sia()`, `analyze(compute="full")` and `actual.account` ran on all 960 states with no crashes or errors.
- `effectively_tied` complexes occur often, mostly dyads with $\varphi = 0.148001$ (for example `WS` vs `SC` under XOR at $\gamma = 0$). In several states two disjoint complexes tie for the largest $\varphi_s$ (for example `WM` and `SC`), and membership was averaged over them. The one exact symmetry available (AND ledger, $S \leftrightarrow M$) held, so no tie-equivariance bug is claimed.
- No new PyPhi 2.0 bug was found, so no reproducer was written.
