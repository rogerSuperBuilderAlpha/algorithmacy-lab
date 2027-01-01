# Study 121 (Adversarial Robustness H): Mechanism of Antagonistic (+w, -w) vs Mutual-Inhibition (-w, -w) Feedback (n=2, 3, 4)

## Research Question
Why did Study 118's antagonistic Ising network (positive forward, negative return) produce 0/64 positive states? Does antagonistic (+w, -w) feedback produce phi_s = 0 even at n=2, or is it specific to Ising vs Boolean NOT-feedback?

## Pre-Registered Hypotheses
1. H1: On n=2 Ising with symmetric weights w[0,1]=+0.8, w[1,0]=-0.8 (antagonistic), phi_s > 0 on all 4 states, proving antagonistic feedback is NOT inherently zero-phi at n=2; the Study 118 collapse came from cancelling mixed-sign inputs onto the hub unit u1 (w[0,1]=+0.65 vs sum w[u,1]=-2.20).
2. H2: On n=2, 3, 4 Boolean NOT-oscillator (u0 = NOT u1, u1 = u0) and mutual-inhibition (-w, -w) Ising, phi_s is strictly positive across all or most states under both IIT_4_0_2023 and IIT_4_0_2026.
3. H3: PR #185 matches main (bffcf18e) within 1e-12 across all evaluations.
