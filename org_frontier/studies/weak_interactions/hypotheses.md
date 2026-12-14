# weak_interactions: when is an interaction pointing toward the effect state too weak to make Φ negative?

Registered 2026-12-14, before any PyPhi run for this study. Pinned PyPhi b78d0e342, run with `/workspace/obgs-venv/bin/python`, `--jobs 2`, stub graphillion (the real graphillion is not installed).

## The setup (same model as #1517–#1544)

A hub S reads n voters through a table t with input noise η. The voters copy S, flipped with probability q < ½. S's own output flips with probability p < ½. The state is 0…0. Write f for the share of ones in t (f < ½, no dummy voter), u = ½ − η, and σ for the effect state of S (σ ∈ {0, 1}); s = +1 if σ = 1 and s = −1 if σ = 0.

For an interaction on a voter set S (|S| ≥ 2), Δ_S is the Walsh coefficient used in #1538–#1544 and "points toward σ" when sΔ_S > 0. A set K "moves the reading toward σ" when G_K > 0, where G_K = s (T_K(0) − T(0)) is the change in the probability that S reads 1 when the voters in K are cut, signed so that positive means toward σ.

## The question

#1540 and #1544 found points where an interaction points toward σ and Φ is still positive (two-voter NOR at σ = 1; K4 and ANDOR in #1540). What exactly makes such an interaction too weak?

## The answer to be tested

**Vertex identity.** Let ψ(θ_1…θ_n) = P(t(y) = 1) when the y_i are independent with P(y_i = 1) = θ_i. ψ is multilinear. Cutting K and averaging x_K over its uniform values makes the y_i for i ∈ K fair coins (θ_i = ½) and leaves the others at η, and a multilinear function averages to its value at the mean. Hence
G_K = s (1 − 2p) (ψ(½ on K, η elsewhere) − ψ(η, …, η)).

**Criterion (exact).** Φ < 0 iff some G_K > 0 (#1538 H3/H6: the negative classes are the sets K with G_K > 0). So Φ > 0 iff the all-η corner of the box [η, ½]^n is the maximum of ψ (σ = 1) or the minimum of ψ (σ = 0) over that box. Equivalently: for every voter set K, the sum Σ_{∅≠S⊆K} u^{|S|} sΔ_S is ≤ 0. An interaction pointing toward σ is "too weak" exactly when, in every set K that contains it, the singles and other terms pointing away from σ outweigh it in this u-weighted sum; the weight u^{|S|} < 2^{-|S|} is why larger sets count for less. The condition does not depend on p or q once σ is known.

**Two voters.** With a = sΔ_0, b = sΔ_1, c = sΔ_01 > 0: Φ > 0 iff a ≤ 0, b ≤ 0 and u c ≤ −(a + b).

**Two-voter NOR (σ = 1).** G_{j}/(1 − 2p) = −(1 − η) u, G_{01}/(1 − 2p) = −u (1 + u): all negative at every η, so Φ > 0 at every (p, q, η) with σ = 1, although the pair interaction Δ_01 points toward σ. The pair interaction uses only u/(2(1 − η)) = u/(1 + 2u) < ¼ of the room (the push of the two singles), tending to ¼ as η → 0. With σ = 0 the signs flip and Φ < 0.

**NOR on n voters (σ = 1).** For |K| = k: G_K/(1 − 2p) = (1 − η)^(n−k) (2^(−k) − (1 − η)^k) < 0 for every K.

**Unate tables (every voter has a fixed direction).** ∂ψ/∂θ_i = E[t(y with y_i = 1) − t(y with y_i = 0)] has a fixed sign for each voter and is nonzero because the voter is not a dummy.
- Increasing tables (all voters up): ψ(η…η) < ψ(½…½) = f, so P1 = p + (1 − 2p) ψ(η…η) < F = p + (1 − 2p) f. For x < F the effect-state score h(x) = h0(x, F) + c(2x − 1) is negative (both terms are), so σ = 0 is forced. The corner is the box minimum, so Φ > 0 at every (p, q, η).
- Decreasing tables (all voters down): ψ(η…η) > f. If σ = 1 the corner is the box maximum and Φ > 0; if σ = 0, Φ < 0. σ = 1 iff ρ_t(η) = (τ0 − f)/(½ − f) exceeds ρθ(p, q) (the threshold proved in #1544, ρθ < 0.409384); ρ_t ≥ 1 gives σ = 1 trivially.
- Mixed unate tables (some voters up, some down): taking K = the up voters (σ = 1) or the down voters (σ = 0) moves ψ strictly toward σ, so Φ < 0 for either σ at every (p, q, η).
- Non-unate tables: no shortcut; the corner test (the criterion above) decides, and the answer depends on η.

**Single-minterm tables** t = 1[y = a]: G_K/(1 − 2p) · s = Π_{i∉K} w_i (2^(−k) − Π_{i∈K} w_i) with w_i = 1 − η if a_i = 0 and η if a_i = 1. Φ > 0 iff (a = 0…0 and σ = 1, i.e. NOR) or (a = 1…1 and σ = 0, i.e. AND).

This explains #1540's "at least 4 of 5" (K4) and ANDOR: both are increasing tables, so σ = 0 and Φ > 0 for every (p, q, η), although they have interactions pointing toward σ = 0 (not "all-away").

## What is tested

932 points, all with exact PyPhi (sia and every SET_UNI/BI partition), all with new (p, q, η) cells:
- n = 2: NOR2 (3 (p, q) cells × 8 η = 24 points).
- n = 3: the 26 non-dummy f < ½ classes of #1538's list (all 80 labelled tables are relabellings of these), 3 cells × 8 η = 624.
- n = 4 (8 tables, 4 cells × 7 η = 224): NOR4, AND4, K3of4, x0∧(x1∨x2∨x3), at most 1 of 4, the single minterm 1000, UNAN4 (all-0 or all-1), exactly 1 of 4.
- n = 5 (5 tables, 3 cells × 4 η = 60): K4of5 (at least 4 of 5), ANDOR5 (x0 x3 x4 (x1 ∨ x2)), NOR5, the single minterm 10101, at most 1 of 5.
The (p, q) cells are (0.05, 0.3), (0.2, 0.12), (0.02, 0.46) for all n, plus (0.33, 0.36) for n = 4; η values are listed in the table.

Predicted by the exact criterion (table below): 524 positive and 408 negative points. By category: increasing 156 points (all positive, all σ = 0); decreasing 152 points (134 positive with σ = 1, 18 negative with σ = 0); mixed 184 points (all negative); non-unate 440 points (234 positive, 206 negative). 866 points have some interaction toward σ; 394 of them are predicted negative, and 472 are "weak" (an interaction toward σ, and no voter set moves the reading toward σ), all predicted positive.

## Hypotheses

- **H1.** The study code reproduces the prediction table below (rule, category, σ, interaction, sets that move the reading, weak flag, predicted sign, and Φ_sa to 2e-6 relative) at all 932 points.
- **H2.** The vertex identity: G_K computed directly equals s(1 − 2p)(ψ(½ on K, η elsewhere) − ψ(η…η)) to 1e-40 for every K at every point.
- **H3.** The criterion: (a) PyPhi's all-cuts minimum Φ is negative (< −1e-9) iff some G_K > 0, at every point; (b) every class (K, ∅) has φ_e < −1e-9 iff G_K > 1e-9.
- **H4.** Formula checks (exact rationals or floats, no PyPhi): the single-minterm theorem for n = 2…5 (all a, both σ, η = k/100); the NOR_n identity (n = 2…5, every K); the two-voter NOR ratio is < ¼ (largest on the grid η = j/1000: 0.249750); and over every labelled non-dummy f < ½ table with n = 3 (80 tables) and n = 4 (65,536 labellings scanned, 49 + 49 + 686 + 25,204 non-dummy f < ½ tables) and η = k/100: increasing tables have τ0 < f and no set moves the reading for σ = 0 (every η) while some set does for σ = 1; the mirror for decreasing; mixed tables have a moving set for both σ.
- **H5.** PyPhi on unate tables: increasing ⇒ Φ > 0 and σ = 0; decreasing ⇒ (Φ > 0 and σ = 1) or (Φ < 0 and σ = 0); mixed ⇒ Φ < 0. At 156 + 152 + 184 = 492 points.
- **H6.** Weak points (an interaction toward σ and no moving set) have Φ > 1e-9 and interaction points with a moving set have Φ < −1e-9: all 472 weak points and all 394 other interaction points.
- **H7.** The effect state is (σ, 0…0) at every point, and no cause-side value is below −1e-12.
- Report only: how often sia equals the true all-cuts minimum.

## Disclosure and limits

- The formula checks, the unate and minterm proofs, the exhaustive scans, and the choice of tables and points were done before this file was registered; no PyPhi was run for this study before this commit. No timing run is planned.
- The 26 three-voter classes overlap #1538 and K4/ANDOR overlap #1540, but all (p, q, η) cells here are new; NOR2 overlaps #1544's two-voter scan with new points.
- Out of scope (other studies own them): reliability vectors ε, dummy tables, six voters, κ, the fifth-voter threshold, and σ-reachability of #1538's 770 four-voter-only points. Here σ is predicted only with the ρ_t versus ρθ rule from #1544.
- Φ could be exactly 0 at some predicted-positive points (cause-side zero cuts, as UNAN in #1540); if so that is reported as a deviation, since "positive" requires an all-cuts minimum above 1e-9.
- The decreasing and increasing theorems are proved for every non-dummy f < ½ table; the PyPhi points are a sample of them. Non-unate tables are tested only on the points listed.

## Prediction table

| rule | category | p | q | eta | sigma | some interaction toward sigma | voter sets that move the reading toward sigma | weak (interaction, no set moves) | predicted sign | Phi_sa | sign |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R3_10000000 | decreasing | 0.05 | 0.3 | 0.04 | 1 | yes | - | yes | pos | 1.322708e-04 | + |
| R3_10000000 | decreasing | 0.05 | 0.3 | 0.1 | 1 | yes | - | yes | pos | 7.199786e-04 | + |
| R3_10000000 | decreasing | 0.05 | 0.3 | 0.16 | 1 | yes | - | yes | pos | 1.570208e-03 | + |
| R3_10000000 | decreasing | 0.05 | 0.3 | 0.22 | 1 | yes | - | yes | pos | 2.450584e-03 | + |
| R3_10000000 | decreasing | 0.05 | 0.3 | 0.28 | 1 | yes | - | yes | pos | 3.124801e-03 | + |
| R3_10000000 | decreasing | 0.05 | 0.3 | 0.34 | 1 | yes | - | yes | pos | 3.353474e-03 | + |
| R3_10000000 | decreasing | 0.05 | 0.3 | 0.4 | 0 | yes | 0 1 2 01 02 12 012 | no | neg | -3.847818e-02 | - |
| R3_10000000 | decreasing | 0.05 | 0.3 | 0.46 | 0 | yes | 0 1 2 01 02 12 012 | no | neg | -1.420298e-02 | - |
| R3_10000000 | decreasing | 0.2 | 0.12 | 0.04 | 1 | yes | - | yes | pos | 1.095962e-04 | + |
| R3_10000000 | decreasing | 0.2 | 0.12 | 0.1 | 1 | yes | - | yes | pos | 5.963630e-04 | + |
| R3_10000000 | decreasing | 0.2 | 0.12 | 0.16 | 1 | yes | - | yes | pos | 1.299998e-03 | + |
| R3_10000000 | decreasing | 0.2 | 0.12 | 0.22 | 1 | yes | - | yes | pos | 2.027850e-03 | + |
| R3_10000000 | decreasing | 0.2 | 0.12 | 0.28 | 1 | yes | - | yes | pos | 2.584690e-03 | + |
| R3_10000000 | decreasing | 0.2 | 0.12 | 0.34 | 1 | yes | - | yes | pos | 2.773308e-03 | + |
| R3_10000000 | decreasing | 0.2 | 0.12 | 0.4 | 0 | yes | 0 1 2 01 02 12 012 | no | neg | -5.160625e-02 | - |
| R3_10000000 | decreasing | 0.2 | 0.12 | 0.46 | 0 | yes | 0 1 2 01 02 12 012 | no | neg | -1.889072e-02 | - |
| R3_10000000 | decreasing | 0.02 | 0.46 | 0.04 | 1 | yes | - | yes | pos | 9.159539e-05 | + |
| R3_10000000 | decreasing | 0.02 | 0.46 | 0.1 | 1 | yes | - | yes | pos | 4.986000e-04 | + |
| R3_10000000 | decreasing | 0.02 | 0.46 | 0.16 | 1 | yes | - | yes | pos | 1.087486e-03 | + |
| R3_10000000 | decreasing | 0.02 | 0.46 | 0.22 | 1 | yes | - | yes | pos | 1.697353e-03 | + |
| R3_10000000 | decreasing | 0.02 | 0.46 | 0.28 | 1 | yes | - | yes | pos | 2.164486e-03 | + |
| R3_10000000 | decreasing | 0.02 | 0.46 | 0.34 | 1 | yes | - | yes | pos | 2.322958e-03 | + |
| R3_10000000 | decreasing | 0.02 | 0.46 | 0.4 | 1 | yes | - | yes | pos | 2.007316e-03 | + |
| R3_10000000 | decreasing | 0.02 | 0.46 | 0.46 | 0 | yes | 0 1 2 01 02 12 012 | no | neg | -6.950069e-03 | - |
| R3_01000000 | mixed | 0.05 | 0.3 | 0.04 | 0 | yes | 1 2 12 | no | neg | -1.180912e-02 | - |
| R3_01000000 | mixed | 0.05 | 0.3 | 0.1 | 0 | yes | 1 2 12 | no | neg | -2.424992e-02 | - |
| R3_01000000 | mixed | 0.05 | 0.3 | 0.16 | 0 | yes | 1 2 12 | no | neg | -3.127088e-02 | - |
| R3_01000000 | mixed | 0.05 | 0.3 | 0.22 | 0 | yes | 1 2 12 012 | no | neg | -3.369426e-02 | - |
| R3_01000000 | mixed | 0.05 | 0.3 | 0.28 | 0 | yes | 1 2 12 012 | no | neg | -3.215987e-02 | - |
| R3_01000000 | mixed | 0.05 | 0.3 | 0.34 | 0 | yes | 1 2 12 012 | no | neg | -2.716988e-02 | - |
| R3_01000000 | mixed | 0.05 | 0.3 | 0.4 | 0 | yes | 1 2 12 012 | no | neg | -1.913759e-02 | - |
| R3_01000000 | mixed | 0.05 | 0.3 | 0.46 | 0 | yes | 1 2 12 012 | no | neg | -8.435118e-03 | - |
| R3_01000000 | mixed | 0.2 | 0.12 | 0.04 | 0 | yes | 1 2 12 | no | neg | -1.568496e-02 | - |
| R3_01000000 | mixed | 0.2 | 0.12 | 0.1 | 0 | yes | 1 2 12 | no | neg | -3.231677e-02 | - |
| R3_01000000 | mixed | 0.2 | 0.12 | 0.16 | 0 | yes | 1 2 12 | no | neg | -4.176564e-02 | - |
| R3_01000000 | mixed | 0.2 | 0.12 | 0.22 | 0 | yes | 1 2 12 012 | no | neg | -4.504707e-02 | - |
| R3_01000000 | mixed | 0.2 | 0.12 | 0.28 | 0 | yes | 1 2 12 012 | no | neg | -4.298616e-02 | - |
| R3_01000000 | mixed | 0.2 | 0.12 | 0.34 | 0 | yes | 1 2 12 012 | no | neg | -3.626752e-02 | - |
| R3_01000000 | mixed | 0.2 | 0.12 | 0.4 | 0 | yes | 1 2 12 012 | no | neg | -2.548673e-02 | - |
| R3_01000000 | mixed | 0.2 | 0.12 | 0.46 | 0 | yes | 1 2 12 012 | no | neg | -1.119909e-02 | - |
| R3_01000000 | mixed | 0.02 | 0.46 | 0.04 | 0 | yes | 1 2 12 | no | neg | -5.780103e-03 | - |
| R3_01000000 | mixed | 0.02 | 0.46 | 0.1 | 0 | yes | 1 2 12 | no | neg | -1.186278e-02 | - |
| R3_01000000 | mixed | 0.02 | 0.46 | 0.16 | 0 | yes | 1 2 12 | no | neg | -1.529161e-02 | - |
| R3_01000000 | mixed | 0.02 | 0.46 | 0.22 | 0 | yes | 1 2 12 012 | no | neg | -1.647379e-02 | - |
| R3_01000000 | mixed | 0.02 | 0.46 | 0.28 | 0 | yes | 1 2 12 012 | no | neg | -1.572410e-02 | - |
| R3_01000000 | mixed | 0.02 | 0.46 | 0.34 | 0 | yes | 1 2 12 012 | no | neg | -1.328729e-02 | - |
| R3_01000000 | mixed | 0.02 | 0.46 | 0.4 | 0 | yes | 1 2 12 012 | no | neg | -9.362770e-03 | - |
| R3_01000000 | mixed | 0.02 | 0.46 | 0.46 | 0 | yes | 1 2 12 012 | no | neg | -4.128892e-03 | - |
| R3_01100000 | non-unate | 0.05 | 0.3 | 0.04 | 0 | yes | 2 | no | neg | -1.545723e-02 | - |
| R3_01100000 | non-unate | 0.05 | 0.3 | 0.1 | 0 | yes | 2 | no | neg | -3.083949e-02 | - |
| R3_01100000 | non-unate | 0.05 | 0.3 | 0.16 | 0 | yes | 2 | no | neg | -3.861291e-02 | - |
| R3_01100000 | non-unate | 0.05 | 0.3 | 0.22 | 0 | yes | 2 02 12 012 | no | neg | -4.038183e-02 | - |
| R3_01100000 | non-unate | 0.05 | 0.3 | 0.28 | 0 | yes | 2 02 12 012 | no | neg | -3.737844e-02 | - |
| R3_01100000 | non-unate | 0.05 | 0.3 | 0.34 | 0 | yes | 2 02 12 012 | no | neg | -3.055733e-02 | - |
| R3_01100000 | non-unate | 0.05 | 0.3 | 0.4 | 0 | yes | 2 02 12 012 | no | neg | -2.073547e-02 | - |
| R3_01100000 | non-unate | 0.05 | 0.3 | 0.46 | 0 | yes | 2 02 12 012 | no | neg | -8.740343e-03 | - |
| R3_01100000 | non-unate | 0.2 | 0.12 | 0.04 | 0 | yes | 2 | no | neg | -2.055287e-02 | - |
| R3_01100000 | non-unate | 0.2 | 0.12 | 0.1 | 0 | yes | 2 | no | neg | -4.121814e-02 | - |
| R3_01100000 | non-unate | 0.2 | 0.12 | 0.16 | 0 | yes | 2 | no | neg | -5.180250e-02 | - |
| R3_01100000 | non-unate | 0.2 | 0.12 | 0.22 | 0 | yes | 2 02 12 012 | no | neg | -5.427449e-02 | - |
| R3_01100000 | non-unate | 0.2 | 0.12 | 0.28 | 0 | yes | 2 02 12 012 | no | neg | -5.021953e-02 | - |
| R3_01100000 | non-unate | 0.2 | 0.12 | 0.34 | 0 | yes | 2 02 12 012 | no | neg | -4.095703e-02 | - |
| R3_01100000 | non-unate | 0.2 | 0.12 | 0.4 | 0 | yes | 2 02 12 012 | no | neg | -2.768405e-02 | - |
| R3_01100000 | non-unate | 0.2 | 0.12 | 0.46 | 0 | yes | 2 02 12 012 | no | neg | -1.161435e-02 | - |
| R3_01100000 | non-unate | 0.02 | 0.46 | 0.04 | 0 | yes | 2 | no | neg | -7.564312e-03 | - |
| R3_01100000 | non-unate | 0.02 | 0.46 | 0.1 | 0 | yes | 2 | no | neg | -1.507859e-02 | - |
| R3_01100000 | non-unate | 0.02 | 0.46 | 0.16 | 0 | yes | 2 | no | neg | -1.886656e-02 | - |
| R3_01100000 | non-unate | 0.02 | 0.46 | 0.22 | 0 | yes | 2 02 12 012 | no | neg | -1.972400e-02 | - |
| R3_01100000 | non-unate | 0.02 | 0.46 | 0.28 | 0 | yes | 2 02 12 012 | no | neg | -1.825777e-02 | - |
| R3_01100000 | non-unate | 0.02 | 0.46 | 0.34 | 1 | yes | 0 1 01 | no | neg | -7.002657e-03 | - |
| R3_01100000 | non-unate | 0.02 | 0.46 | 0.4 | 0 | yes | 2 02 12 012 | no | neg | -1.013955e-02 | - |
| R3_01100000 | non-unate | 0.02 | 0.46 | 0.46 | 0 | yes | 2 02 12 012 | no | neg | -4.277567e-03 | - |
| R3_11100000 | decreasing | 0.05 | 0.3 | 0.04 | 1 | yes | - | yes | pos | 6.684775e-03 | + |
| R3_11100000 | decreasing | 0.05 | 0.3 | 0.1 | 1 | yes | - | yes | pos | 1.414183e-02 | + |
| R3_11100000 | decreasing | 0.05 | 0.3 | 0.16 | 1 | yes | - | yes | pos | 1.858694e-02 | + |
| R3_11100000 | decreasing | 0.05 | 0.3 | 0.22 | 1 | yes | - | yes | pos | 2.020206e-02 | + |
| R3_11100000 | decreasing | 0.05 | 0.3 | 0.28 | 1 | yes | - | yes | pos | 1.925806e-02 | + |
| R3_11100000 | decreasing | 0.05 | 0.3 | 0.34 | 1 | yes | - | yes | pos | 1.609688e-02 | + |
| R3_11100000 | decreasing | 0.05 | 0.3 | 0.4 | 1 | yes | - | yes | pos | 1.111730e-02 | + |
| R3_11100000 | decreasing | 0.05 | 0.3 | 0.46 | 1 | yes | - | yes | pos | 4.763459e-03 | + |
| R3_11100000 | decreasing | 0.2 | 0.12 | 0.04 | 1 | yes | - | yes | pos | 5.094031e-03 | + |
| R3_11100000 | decreasing | 0.2 | 0.12 | 0.1 | 1 | yes | - | yes | pos | 1.074179e-02 | + |
| R3_11100000 | decreasing | 0.2 | 0.12 | 0.16 | 1 | yes | - | yes | pos | 1.408573e-02 | + |
| R3_11100000 | decreasing | 0.2 | 0.12 | 0.22 | 1 | yes | - | yes | pos | 1.528844e-02 | + |
| R3_11100000 | decreasing | 0.2 | 0.12 | 0.28 | 1 | yes | - | yes | pos | 1.456783e-02 | + |
| R3_11100000 | decreasing | 0.2 | 0.12 | 0.34 | 1 | yes | - | yes | pos | 1.218473e-02 | + |
| R3_11100000 | decreasing | 0.2 | 0.12 | 0.4 | 1 | yes | - | yes | pos | 8.432263e-03 | + |
| R3_11100000 | decreasing | 0.2 | 0.12 | 0.46 | 0 | yes | 0 1 2 01 02 12 012 | no | neg | -2.912224e-02 | - |
| R3_11100000 | decreasing | 0.02 | 0.46 | 0.04 | 1 | yes | - | yes | pos | 4.697997e-03 | + |
| R3_11100000 | decreasing | 0.02 | 0.46 | 0.1 | 1 | yes | - | yes | pos | 9.944078e-03 | + |
| R3_11100000 | decreasing | 0.02 | 0.46 | 0.16 | 1 | yes | - | yes | pos | 1.307486e-02 | + |
| R3_11100000 | decreasing | 0.02 | 0.46 | 0.22 | 1 | yes | - | yes | pos | 1.421456e-02 | + |
| R3_11100000 | decreasing | 0.02 | 0.46 | 0.28 | 1 | yes | - | yes | pos | 1.355164e-02 | + |
| R3_11100000 | decreasing | 0.02 | 0.46 | 0.34 | 1 | yes | - | yes | pos | 1.132617e-02 | + |
| R3_11100000 | decreasing | 0.02 | 0.46 | 0.4 | 1 | yes | - | yes | pos | 7.819898e-03 | + |
| R3_11100000 | decreasing | 0.02 | 0.46 | 0.46 | 1 | yes | - | yes | pos | 3.348467e-03 | + |
| R3_00010000 | mixed | 0.05 | 0.3 | 0.04 | 0 | yes | 2 | no | neg | -3.276705e-04 | - |
| R3_00010000 | mixed | 0.05 | 0.3 | 0.1 | 0 | yes | 2 | no | neg | -1.778044e-03 | - |
| R3_00010000 | mixed | 0.05 | 0.3 | 0.16 | 0 | yes | 2 | no | neg | -3.860189e-03 | - |
| R3_00010000 | mixed | 0.05 | 0.3 | 0.22 | 0 | yes | 2 | no | neg | -5.995690e-03 | - |
| R3_00010000 | mixed | 0.05 | 0.3 | 0.28 | 0 | yes | 2 | no | neg | -7.616017e-03 | - |
| R3_00010000 | mixed | 0.05 | 0.3 | 0.34 | 0 | yes | 2 | no | neg | -8.160551e-03 | - |
| R3_00010000 | mixed | 0.05 | 0.3 | 0.4 | 0 | yes | 2 | no | neg | -7.067003e-03 | - |
| R3_00010000 | mixed | 0.05 | 0.3 | 0.46 | 0 | yes | 2 | no | neg | -3.752680e-03 | - |
| R3_00010000 | mixed | 0.2 | 0.12 | 0.04 | 0 | yes | 2 | no | neg | -4.340419e-04 | - |
| R3_00010000 | mixed | 0.2 | 0.12 | 0.1 | 0 | yes | 2 | no | neg | -2.356019e-03 | - |
| R3_00010000 | mixed | 0.2 | 0.12 | 0.16 | 0 | yes | 2 | no | neg | -5.117477e-03 | - |
| R3_00010000 | mixed | 0.2 | 0.12 | 0.22 | 0 | yes | 2 | no | neg | -7.952719e-03 | - |
| R3_00010000 | mixed | 0.2 | 0.12 | 0.28 | 0 | yes | 2 | no | neg | -1.010638e-02 | - |
| R3_00010000 | mixed | 0.2 | 0.12 | 0.34 | 0 | yes | 2 | no | neg | -1.083118e-02 | - |
| R3_00010000 | mixed | 0.2 | 0.12 | 0.4 | 0 | yes | 2 | no | neg | -9.377798e-03 | - |
| R3_00010000 | mixed | 0.2 | 0.12 | 0.46 | 0 | yes | 2 | no | neg | -4.975608e-03 | - |
| R3_00010000 | mixed | 0.02 | 0.46 | 0.04 | 0 | yes | 2 | no | neg | -1.604531e-04 | - |
| R3_00010000 | mixed | 0.02 | 0.46 | 0.1 | 0 | yes | 2 | no | neg | -8.706228e-04 | - |
| R3_00010000 | mixed | 0.02 | 0.46 | 0.16 | 0 | yes | 2 | no | neg | -1.889998e-03 | - |
| R3_00010000 | mixed | 0.02 | 0.46 | 0.22 | 0 | yes | 2 | no | neg | -2.935311e-03 | - |
| R3_00010000 | mixed | 0.02 | 0.46 | 0.28 | 0 | yes | 2 | no | neg | -3.728299e-03 | - |
| R3_00010000 | mixed | 0.02 | 0.46 | 0.34 | 0 | yes | 2 | no | neg | -3.994726e-03 | - |
| R3_00010000 | mixed | 0.02 | 0.46 | 0.4 | 0 | yes | 2 | no | neg | -3.459530e-03 | - |
| R3_00010000 | mixed | 0.02 | 0.46 | 0.46 | 0 | yes | 2 | no | neg | -1.837313e-03 | - |
| R3_10010000 | non-unate | 0.05 | 0.3 | 0.04 | 1 | yes | - | yes | pos | 3.541631e-03 | + |
| R3_10010000 | non-unate | 0.05 | 0.3 | 0.1 | 1 | yes | - | yes | pos | 6.745534e-03 | + |
| R3_10010000 | non-unate | 0.05 | 0.3 | 0.16 | 1 | yes | - | yes | pos | 7.820705e-03 | + |
| R3_10010000 | non-unate | 0.05 | 0.3 | 0.22 | 1 | yes | - | yes | pos | 7.287992e-03 | + |
| R3_10010000 | non-unate | 0.05 | 0.3 | 0.28 | 1 | yes | - | yes | pos | 5.707350e-03 | + |
| R3_10010000 | non-unate | 0.05 | 0.3 | 0.34 | 1 | yes | - | yes | pos | 3.647965e-03 | + |
| R3_10010000 | non-unate | 0.05 | 0.3 | 0.4 | 0 | yes | 0 1 2 01 02 12 012 | no | neg | -2.652136e-02 | - |
| R3_10010000 | non-unate | 0.05 | 0.3 | 0.46 | 0 | yes | 0 1 2 01 02 12 012 | no | neg | -9.545087e-03 | - |
| R3_10010000 | non-unate | 0.2 | 0.12 | 0.04 | 1 | yes | - | yes | pos | 2.828826e-03 | + |
| R3_10010000 | non-unate | 0.2 | 0.12 | 0.1 | 1 | yes | - | yes | pos | 5.379102e-03 | + |
| R3_10010000 | non-unate | 0.2 | 0.12 | 0.16 | 1 | yes | - | yes | pos | 6.232057e-03 | + |
| R3_10010000 | non-unate | 0.2 | 0.12 | 0.22 | 1 | yes | - | yes | pos | 5.807856e-03 | + |
| R3_10010000 | non-unate | 0.2 | 0.12 | 0.28 | 1 | yes | - | yes | pos | 4.551177e-03 | + |
| R3_10010000 | non-unate | 0.2 | 0.12 | 0.34 | 1 | yes | - | yes | pos | 2.912010e-03 | + |
| R3_10010000 | non-unate | 0.2 | 0.12 | 0.4 | 0 | yes | 0 1 2 01 02 12 012 | no | neg | -3.550629e-02 | - |
| R3_10010000 | non-unate | 0.2 | 0.12 | 0.46 | 0 | yes | 0 1 2 01 02 12 012 | no | neg | -1.268781e-02 | - |
| R3_10010000 | non-unate | 0.02 | 0.46 | 0.04 | 1 | yes | - | yes | pos | 2.468019e-03 | + |
| R3_10010000 | non-unate | 0.02 | 0.46 | 0.1 | 1 | yes | - | yes | pos | 4.701960e-03 | + |
| R3_10010000 | non-unate | 0.02 | 0.46 | 0.16 | 1 | yes | - | yes | pos | 5.452066e-03 | + |
| R3_10010000 | non-unate | 0.02 | 0.46 | 0.22 | 1 | yes | - | yes | pos | 5.080679e-03 | + |
| R3_10010000 | non-unate | 0.02 | 0.46 | 0.28 | 1 | yes | - | yes | pos | 3.978357e-03 | + |
| R3_10010000 | non-unate | 0.02 | 0.46 | 0.34 | 1 | yes | - | yes | pos | 2.542409e-03 | + |
| R3_10010000 | non-unate | 0.02 | 0.46 | 0.4 | 1 | yes | - | yes | pos | 1.162252e-03 | + |
| R3_10010000 | non-unate | 0.02 | 0.46 | 0.46 | 0 | yes | 0 1 2 01 02 12 012 | no | neg | -4.671144e-03 | - |
| R3_11010000 | mixed | 0.05 | 0.3 | 0.04 | 1 | yes | 0 | no | neg | -7.796688e-03 | - |
| R3_11010000 | mixed | 0.05 | 0.3 | 0.1 | 1 | yes | 0 | no | neg | -1.571176e-02 | - |
| R3_11010000 | mixed | 0.05 | 0.3 | 0.16 | 1 | yes | 0 | no | neg | -1.977922e-02 | - |
| R3_11010000 | mixed | 0.05 | 0.3 | 0.22 | 1 | yes | 0 | no | neg | -2.069786e-02 | - |
| R3_11010000 | mixed | 0.05 | 0.3 | 0.28 | 1 | yes | 0 | no | neg | -1.908872e-02 | - |
| R3_11010000 | mixed | 0.05 | 0.3 | 0.34 | 1 | yes | 0 | no | neg | -1.550471e-02 | - |
| R3_11010000 | mixed | 0.05 | 0.3 | 0.4 | 1 | yes | 0 | no | neg | -1.044548e-02 | - |
| R3_11010000 | mixed | 0.05 | 0.3 | 0.46 | 0 | yes | 1 2 01 02 12 012 | no | neg | -1.342908e-02 | - |
| R3_11010000 | mixed | 0.2 | 0.12 | 0.04 | 1 | yes | 0 | no | neg | -1.034732e-02 | - |
| R3_11010000 | mixed | 0.2 | 0.12 | 0.1 | 1 | yes | 0 | no | neg | -2.091121e-02 | - |
| R3_11010000 | mixed | 0.2 | 0.12 | 0.16 | 1 | yes | 0 | no | neg | -2.639116e-02 | - |
| R3_11010000 | mixed | 0.2 | 0.12 | 0.22 | 1 | yes | 0 | no | neg | -2.766997e-02 | - |
| R3_11010000 | mixed | 0.2 | 0.12 | 0.28 | 1 | yes | 0 | no | neg | -2.554419e-02 | - |
| R3_11010000 | mixed | 0.2 | 0.12 | 0.34 | 1 | yes | 0 | no | neg | -2.074206e-02 | - |
| R3_11010000 | mixed | 0.2 | 0.12 | 0.4 | 1 | yes | 0 | no | neg | -1.394648e-02 | - |
| R3_11010000 | mixed | 0.2 | 0.12 | 0.46 | 0 | yes | 1 2 01 02 12 012 | no | neg | -1.791010e-02 | - |
| R3_11010000 | mixed | 0.02 | 0.46 | 0.04 | 1 | yes | 0 | no | neg | -3.816665e-03 | - |
| R3_11010000 | mixed | 0.02 | 0.46 | 0.1 | 1 | yes | 0 | no | neg | -7.687471e-03 | - |
| R3_11010000 | mixed | 0.02 | 0.46 | 0.16 | 1 | yes | 0 | no | neg | -9.673068e-03 | - |
| R3_11010000 | mixed | 0.02 | 0.46 | 0.22 | 1 | yes | 0 | no | neg | -1.011835e-02 | - |
| R3_11010000 | mixed | 0.02 | 0.46 | 0.28 | 1 | yes | 0 | no | neg | -9.329377e-03 | - |
| R3_11010000 | mixed | 0.02 | 0.46 | 0.34 | 1 | yes | 0 | no | neg | -7.577572e-03 | - |
| R3_11010000 | mixed | 0.02 | 0.46 | 0.4 | 1 | yes | 0 | no | neg | -5.106594e-03 | - |
| R3_11010000 | mixed | 0.02 | 0.46 | 0.46 | 1 | yes | 0 | no | neg | -2.142055e-03 | - |
| R3_01110000 | mixed | 0.05 | 0.3 | 0.04 | 0 | yes | 2 | no | neg | -1.577307e-02 | - |
| R3_01110000 | mixed | 0.05 | 0.3 | 0.1 | 0 | yes | 2 | no | neg | -3.247156e-02 | - |
| R3_01110000 | mixed | 0.05 | 0.3 | 0.16 | 0 | yes | 2 | no | neg | -4.202703e-02 | - |
| R3_01110000 | mixed | 0.05 | 0.3 | 0.22 | 0 | yes | 2 02 12 | no | neg | -4.557738e-02 | - |
| R3_01110000 | mixed | 0.05 | 0.3 | 0.28 | 0 | yes | 2 02 12 | no | neg | -4.397628e-02 | - |
| R3_01110000 | mixed | 0.05 | 0.3 | 0.34 | 0 | yes | 2 02 12 | no | neg | -3.777255e-02 | - |
| R3_01110000 | mixed | 0.05 | 0.3 | 0.4 | 0 | yes | 2 02 12 012 | no | neg | -2.722541e-02 | - |
| R3_01110000 | mixed | 0.05 | 0.3 | 0.46 | 0 | yes | 2 02 12 012 | no | neg | -1.236129e-02 | - |
| R3_01110000 | mixed | 0.2 | 0.12 | 0.04 | 0 | yes | 2 | no | neg | -2.097471e-02 | - |
| R3_01110000 | mixed | 0.2 | 0.12 | 0.1 | 0 | yes | 2 | no | neg | -4.342715e-02 | - |
| R3_01110000 | mixed | 0.2 | 0.12 | 0.16 | 0 | yes | 2 | no | neg | -5.648141e-02 | - |
| R3_01110000 | mixed | 0.2 | 0.12 | 0.22 | 0 | yes | 2 02 12 | no | neg | -6.145807e-02 | - |
| R3_01110000 | mixed | 0.2 | 0.12 | 0.28 | 0 | yes | 2 02 12 | no | neg | -5.936682e-02 | - |
| R3_01110000 | mixed | 0.2 | 0.12 | 0.34 | 0 | yes | 2 02 12 | no | neg | -5.091304e-02 | - |
| R3_01110000 | mixed | 0.2 | 0.12 | 0.4 | 0 | yes | 2 02 12 012 | no | neg | -3.653507e-02 | - |
| R3_01110000 | mixed | 0.2 | 0.12 | 0.46 | 0 | yes | 2 02 12 012 | no | neg | -1.647099e-02 | - |
| R3_01110000 | mixed | 0.02 | 0.46 | 0.04 | 0 | yes | 2 | no | neg | -7.718762e-03 | - |
| R3_01110000 | mixed | 0.02 | 0.46 | 0.1 | 0 | yes | 2 | no | neg | -1.587480e-02 | - |
| R3_01110000 | mixed | 0.02 | 0.46 | 0.16 | 0 | yes | 2 | no | neg | -2.052825e-02 | - |
| R3_01110000 | mixed | 0.02 | 0.46 | 0.22 | 0 | yes | 2 02 12 | no | neg | -2.224816e-02 | - |
| R3_01110000 | mixed | 0.02 | 0.46 | 0.28 | 0 | yes | 2 02 12 | no | neg | -2.146101e-02 | - |
| R3_01110000 | mixed | 0.02 | 0.46 | 0.34 | 0 | yes | 2 02 12 | no | neg | -1.843783e-02 | - |
| R3_01110000 | mixed | 0.02 | 0.46 | 0.4 | 0 | yes | 2 02 12 012 | no | neg | -1.329985e-02 | - |
| R3_01110000 | mixed | 0.02 | 0.46 | 0.46 | 0 | yes | 2 02 12 012 | no | neg | -6.046436e-03 | - |
| R3_01101000 | non-unate | 0.05 | 0.3 | 0.04 | 0 | yes | - | yes | pos | 8.640452e-03 | + |
| R3_01101000 | non-unate | 0.05 | 0.3 | 0.1 | 0 | yes | - | yes | pos | 1.728185e-02 | + |
| R3_01101000 | non-unate | 0.05 | 0.3 | 0.16 | 0 | yes | - | yes | pos | 1.659587e-02 | + |
| R3_01101000 | non-unate | 0.05 | 0.3 | 0.22 | 0 | yes | 012 | no | neg | -1.158804e-02 | - |
| R3_01101000 | non-unate | 0.05 | 0.3 | 0.28 | 1 | yes | 0 1 2 | no | neg | -1.100555e-02 | - |
| R3_01101000 | non-unate | 0.05 | 0.3 | 0.34 | 1 | yes | - | yes | pos | 9.425929e-04 | + |
| R3_01101000 | non-unate | 0.05 | 0.3 | 0.4 | 1 | yes | - | yes | pos | 5.411188e-03 | + |
| R3_01101000 | non-unate | 0.05 | 0.3 | 0.46 | 0 | yes | 0 1 2 01 02 12 012 | no | neg | -1.195726e-02 | - |
| R3_01101000 | non-unate | 0.2 | 0.12 | 0.04 | 0 | yes | - | yes | pos | 6.578991e-03 | + |
| R3_01101000 | non-unate | 0.2 | 0.12 | 0.1 | 0 | yes | - | yes | pos | 1.310791e-02 | + |
| R3_01101000 | non-unate | 0.2 | 0.12 | 0.16 | 0 | yes | - | yes | pos | 2.182101e-02 | + |
| R3_01101000 | non-unate | 0.2 | 0.12 | 0.22 | 0 | yes | 012 | no | neg | -1.543926e-02 | - |
| R3_01101000 | non-unate | 0.2 | 0.12 | 0.28 | 1 | yes | 0 1 2 | no | neg | -1.470913e-02 | - |
| R3_01101000 | non-unate | 0.2 | 0.12 | 0.34 | 1 | yes | - | yes | pos | 1.247551e-03 | + |
| R3_01101000 | non-unate | 0.2 | 0.12 | 0.4 | 1 | yes | - | yes | pos | 1.704982e-02 | + |
| R3_01101000 | non-unate | 0.2 | 0.12 | 0.46 | 0 | yes | 0 1 2 01 02 12 012 | no | neg | -1.593438e-02 | - |
| R3_01101000 | non-unate | 0.02 | 0.46 | 0.04 | 0 | yes | - | yes | pos | 6.073238e-03 | + |
| R3_01101000 | non-unate | 0.02 | 0.46 | 0.1 | 0 | yes | - | yes | pos | 3.154702e-02 | + |
| R3_01101000 | non-unate | 0.02 | 0.46 | 0.16 | 0 | yes | - | yes | pos | 8.137693e-03 | + |
| R3_01101000 | non-unate | 0.02 | 0.46 | 0.22 | 1 | yes | 0 1 2 01 02 12 | no | neg | -1.491820e-02 | - |
| R3_01101000 | non-unate | 0.02 | 0.46 | 0.28 | 1 | yes | 0 1 2 | no | neg | -5.379120e-03 | - |
| R3_01101000 | non-unate | 0.02 | 0.46 | 0.34 | 1 | yes | - | yes | pos | 4.616457e-04 | + |
| R3_01101000 | non-unate | 0.02 | 0.46 | 0.4 | 1 | yes | - | yes | pos | 2.652328e-03 | + |
| R3_01101000 | non-unate | 0.02 | 0.46 | 0.46 | 1 | yes | - | yes | pos | 1.807632e-03 | + |
| R3_00011000 | non-unate | 0.05 | 0.3 | 0.04 | 0 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_00011000 | non-unate | 0.05 | 0.3 | 0.1 | 0 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_00011000 | non-unate | 0.05 | 0.3 | 0.16 | 0 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_00011000 | non-unate | 0.05 | 0.3 | 0.22 | 0 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_00011000 | non-unate | 0.05 | 0.3 | 0.28 | 0 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_00011000 | non-unate | 0.05 | 0.3 | 0.34 | 0 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_00011000 | non-unate | 0.05 | 0.3 | 0.4 | 0 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_00011000 | non-unate | 0.05 | 0.3 | 0.46 | 0 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_00011000 | non-unate | 0.2 | 0.12 | 0.04 | 0 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_00011000 | non-unate | 0.2 | 0.12 | 0.1 | 0 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_00011000 | non-unate | 0.2 | 0.12 | 0.16 | 0 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_00011000 | non-unate | 0.2 | 0.12 | 0.22 | 0 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_00011000 | non-unate | 0.2 | 0.12 | 0.28 | 0 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_00011000 | non-unate | 0.2 | 0.12 | 0.34 | 0 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_00011000 | non-unate | 0.2 | 0.12 | 0.4 | 0 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_00011000 | non-unate | 0.2 | 0.12 | 0.46 | 0 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_00011000 | non-unate | 0.02 | 0.46 | 0.04 | 0 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_00011000 | non-unate | 0.02 | 0.46 | 0.1 | 0 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_00011000 | non-unate | 0.02 | 0.46 | 0.16 | 0 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_00011000 | non-unate | 0.02 | 0.46 | 0.22 | 0 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_00011000 | non-unate | 0.02 | 0.46 | 0.28 | 0 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_00011000 | non-unate | 0.02 | 0.46 | 0.34 | 0 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_00011000 | non-unate | 0.02 | 0.46 | 0.4 | 0 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_00011000 | non-unate | 0.02 | 0.46 | 0.46 | 0 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_10011000 | non-unate | 0.05 | 0.3 | 0.04 | 1 | yes | - | yes | pos | 1.808624e-04 | + |
| R3_10011000 | non-unate | 0.05 | 0.3 | 0.1 | 1 | yes | - | yes | pos | 9.846353e-04 | + |
| R3_10011000 | non-unate | 0.05 | 0.3 | 0.16 | 1 | yes | - | yes | pos | 2.148332e-03 | + |
| R3_10011000 | non-unate | 0.05 | 0.3 | 0.22 | 1 | yes | - | yes | pos | 3.355123e-03 | + |
| R3_10011000 | non-unate | 0.05 | 0.3 | 0.28 | 1 | yes | - | yes | pos | 4.281472e-03 | + |
| R3_10011000 | non-unate | 0.05 | 0.3 | 0.34 | 1 | yes | - | yes | pos | 4.597411e-03 | + |
| R3_10011000 | non-unate | 0.05 | 0.3 | 0.4 | 1 | yes | - | yes | pos | 3.972810e-03 | + |
| R3_10011000 | non-unate | 0.05 | 0.3 | 0.46 | 0 | yes | 0 1 2 01 02 12 012 | no | neg | -1.342908e-02 | - |
| R3_10011000 | non-unate | 0.2 | 0.12 | 0.04 | 1 | yes | - | yes | pos | 1.381877e-04 | + |
| R3_10011000 | non-unate | 0.2 | 0.12 | 0.1 | 1 | yes | - | yes | pos | 7.520179e-04 | + |
| R3_10011000 | non-unate | 0.2 | 0.12 | 0.16 | 1 | yes | - | yes | pos | 1.639735e-03 | + |
| R3_10011000 | non-unate | 0.2 | 0.12 | 0.22 | 1 | yes | - | yes | pos | 2.558825e-03 | + |
| R3_10011000 | non-unate | 0.2 | 0.12 | 0.28 | 1 | yes | - | yes | pos | 3.262900e-03 | + |
| R3_10011000 | non-unate | 0.2 | 0.12 | 0.34 | 1 | yes | - | yes | pos | 3.502097e-03 | + |
| R3_10011000 | non-unate | 0.2 | 0.12 | 0.4 | 1 | yes | - | yes | pos | 3.026812e-03 | + |
| R3_10011000 | non-unate | 0.2 | 0.12 | 0.46 | 0 | yes | 0 1 2 01 02 12 012 | no | neg | -1.791010e-02 | - |
| R3_10011000 | non-unate | 0.02 | 0.46 | 0.04 | 1 | yes | - | yes | pos | 1.270535e-04 | + |
| R3_10011000 | non-unate | 0.02 | 0.46 | 0.1 | 1 | yes | - | yes | pos | 6.917382e-04 | + |
| R3_10011000 | non-unate | 0.02 | 0.46 | 0.16 | 1 | yes | - | yes | pos | 1.509440e-03 | + |
| R3_10011000 | non-unate | 0.02 | 0.46 | 0.22 | 1 | yes | - | yes | pos | 2.357667e-03 | + |
| R3_10011000 | non-unate | 0.02 | 0.46 | 0.28 | 1 | yes | - | yes | pos | 3.009021e-03 | + |
| R3_10011000 | non-unate | 0.02 | 0.46 | 0.34 | 1 | yes | - | yes | pos | 3.231345e-03 | + |
| R3_10011000 | non-unate | 0.02 | 0.46 | 0.4 | 1 | yes | - | yes | pos | 2.792277e-03 | + |
| R3_10011000 | non-unate | 0.02 | 0.46 | 0.46 | 1 | yes | - | yes | pos | 1.469801e-03 | + |
| R3_01011000 | non-unate | 0.05 | 0.3 | 0.04 | 0 | yes | 1 | no | neg | -7.796802e-03 | - |
| R3_01011000 | non-unate | 0.05 | 0.3 | 0.1 | 0 | yes | 1 | no | neg | -1.571529e-02 | - |
| R3_01011000 | non-unate | 0.05 | 0.3 | 0.16 | 0 | yes | 1 | no | neg | -1.979668e-02 | - |
| R3_01011000 | non-unate | 0.05 | 0.3 | 0.22 | 0 | yes | 1 12 | no | neg | -2.074124e-02 | - |
| R3_01011000 | non-unate | 0.05 | 0.3 | 0.28 | 0 | yes | 1 12 | no | neg | -1.915924e-02 | - |
| R3_01011000 | non-unate | 0.05 | 0.3 | 0.34 | 0 | yes | 1 12 | no | neg | -1.558412e-02 | - |
| R3_01011000 | non-unate | 0.05 | 0.3 | 0.4 | 0 | yes | 1 2 12 012 | no | neg | -1.477139e-02 | - |
| R3_01011000 | non-unate | 0.05 | 0.3 | 0.46 | 0 | yes | 1 2 12 012 | no | neg | -7.709820e-03 | - |
| R3_01011000 | non-unate | 0.2 | 0.12 | 0.04 | 0 | yes | 1 | no | neg | -1.034741e-02 | - |
| R3_01011000 | non-unate | 0.2 | 0.12 | 0.1 | 0 | yes | 1 | no | neg | -2.091395e-02 | - |
| R3_01011000 | non-unate | 0.2 | 0.12 | 0.16 | 0 | yes | 1 | no | neg | -2.640411e-02 | - |
| R3_01011000 | non-unate | 0.2 | 0.12 | 0.22 | 0 | yes | 1 12 | no | neg | -2.770072e-02 | - |
| R3_01011000 | non-unate | 0.2 | 0.12 | 0.28 | 0 | yes | 1 12 | no | neg | -2.559194e-02 | - |
| R3_01011000 | non-unate | 0.2 | 0.12 | 0.34 | 0 | yes | 1 12 | no | neg | -2.079342e-02 | - |
| R3_01011000 | non-unate | 0.2 | 0.12 | 0.4 | 0 | yes | 1 2 12 012 | no | neg | -1.970558e-02 | - |
| R3_01011000 | non-unate | 0.2 | 0.12 | 0.46 | 0 | yes | 1 2 12 012 | no | neg | -1.025014e-02 | - |
| R3_01011000 | non-unate | 0.02 | 0.46 | 0.04 | 0 | yes | 1 | no | neg | -3.816725e-03 | - |
| R3_01011000 | non-unate | 0.02 | 0.46 | 0.1 | 0 | yes | 1 | no | neg | -7.689344e-03 | - |
| R3_01011000 | non-unate | 0.02 | 0.46 | 0.16 | 0 | yes | 1 | no | neg | -9.682388e-03 | - |
| R3_01011000 | non-unate | 0.02 | 0.46 | 0.22 | 0 | yes | 1 12 | no | neg | -1.014169e-02 | - |
| R3_01011000 | non-unate | 0.02 | 0.46 | 0.28 | 0 | yes | 1 12 | no | neg | -9.367629e-03 | - |
| R3_01011000 | non-unate | 0.02 | 0.46 | 0.34 | 0 | yes | 1 12 | no | neg | -7.621019e-03 | - |
| R3_01011000 | non-unate | 0.02 | 0.46 | 0.4 | 0 | yes | 1 2 12 012 | no | neg | -7.223748e-03 | - |
| R3_01011000 | non-unate | 0.02 | 0.46 | 0.46 | 0 | yes | 1 2 12 012 | no | neg | -3.772759e-03 | - |
| R3_00010100 | non-unate | 0.05 | 0.3 | 0.04 | 0 | yes | - | yes | pos | 3.541631e-03 | + |
| R3_00010100 | non-unate | 0.05 | 0.3 | 0.1 | 0 | yes | - | yes | pos | 6.745534e-03 | + |
| R3_00010100 | non-unate | 0.05 | 0.3 | 0.16 | 0 | yes | - | yes | pos | 7.820705e-03 | + |
| R3_00010100 | non-unate | 0.05 | 0.3 | 0.22 | 0 | yes | - | yes | pos | 7.287992e-03 | + |
| R3_00010100 | non-unate | 0.05 | 0.3 | 0.28 | 0 | yes | - | yes | pos | 5.707350e-03 | + |
| R3_00010100 | non-unate | 0.05 | 0.3 | 0.34 | 0 | yes | - | yes | pos | 3.647965e-03 | + |
| R3_00010100 | non-unate | 0.05 | 0.3 | 0.4 | 0 | yes | - | yes | pos | 1.667980e-03 | + |
| R3_00010100 | non-unate | 0.05 | 0.3 | 0.46 | 0 | yes | - | yes | pos | 3.057567e-04 | + |
| R3_00010100 | non-unate | 0.2 | 0.12 | 0.04 | 0 | yes | - | yes | pos | 2.828826e-03 | + |
| R3_00010100 | non-unate | 0.2 | 0.12 | 0.1 | 0 | yes | - | yes | pos | 5.379102e-03 | + |
| R3_00010100 | non-unate | 0.2 | 0.12 | 0.16 | 0 | yes | - | yes | pos | 6.232057e-03 | + |
| R3_00010100 | non-unate | 0.2 | 0.12 | 0.22 | 0 | yes | - | yes | pos | 5.807856e-03 | + |
| R3_00010100 | non-unate | 0.2 | 0.12 | 0.28 | 0 | yes | - | yes | pos | 4.551177e-03 | + |
| R3_00010100 | non-unate | 0.2 | 0.12 | 0.34 | 0 | yes | - | yes | pos | 2.912010e-03 | + |
| R3_00010100 | non-unate | 0.2 | 0.12 | 0.4 | 0 | yes | - | yes | pos | 1.333028e-03 | + |
| R3_00010100 | non-unate | 0.2 | 0.12 | 0.46 | 0 | yes | - | yes | pos | 2.445794e-04 | + |
| R3_00010100 | non-unate | 0.02 | 0.46 | 0.04 | 0 | yes | - | yes | pos | 2.468019e-03 | + |
| R3_00010100 | non-unate | 0.02 | 0.46 | 0.1 | 0 | yes | - | yes | pos | 4.701960e-03 | + |
| R3_00010100 | non-unate | 0.02 | 0.46 | 0.16 | 0 | yes | - | yes | pos | 5.452066e-03 | + |
| R3_00010100 | non-unate | 0.02 | 0.46 | 0.22 | 0 | yes | - | yes | pos | 5.080679e-03 | + |
| R3_00010100 | non-unate | 0.02 | 0.46 | 0.28 | 0 | yes | - | yes | pos | 3.978357e-03 | + |
| R3_00010100 | non-unate | 0.02 | 0.46 | 0.34 | 0 | yes | - | yes | pos | 2.542409e-03 | + |
| R3_00010100 | non-unate | 0.02 | 0.46 | 0.4 | 0 | yes | - | yes | pos | 1.162252e-03 | + |
| R3_00010100 | non-unate | 0.02 | 0.46 | 0.46 | 0 | yes | - | yes | pos | 2.130186e-04 | + |
| R3_10010100 | non-unate | 0.05 | 0.3 | 0.04 | 1 | yes | - | yes | pos | 8.640452e-03 | + |
| R3_10010100 | non-unate | 0.05 | 0.3 | 0.1 | 1 | yes | - | yes | pos | 1.728185e-02 | + |
| R3_10010100 | non-unate | 0.05 | 0.3 | 0.16 | 1 | yes | - | yes | pos | 2.120982e-02 | + |
| R3_10010100 | non-unate | 0.05 | 0.3 | 0.22 | 1 | yes | - | yes | pos | 2.122041e-02 | + |
| R3_10010100 | non-unate | 0.05 | 0.3 | 0.28 | 1 | yes | - | yes | pos | 1.155978e-02 | + |
| R3_10010100 | non-unate | 0.05 | 0.3 | 0.34 | 1 | yes | 0 | no | neg | -9.386019e-04 | - |
| R3_10010100 | non-unate | 0.05 | 0.3 | 0.4 | 0 | yes | 1 2 01 02 12 012 | no | neg | -2.473882e-02 | - |
| R3_10010100 | non-unate | 0.05 | 0.3 | 0.46 | 0 | yes | 1 2 01 02 12 012 | no | neg | -9.205435e-03 | - |
| R3_10010100 | non-unate | 0.2 | 0.12 | 0.04 | 1 | yes | - | yes | pos | 6.578991e-03 | + |
| R3_10010100 | non-unate | 0.2 | 0.12 | 0.1 | 1 | yes | - | yes | pos | 1.310791e-02 | + |
| R3_10010100 | non-unate | 0.2 | 0.12 | 0.16 | 1 | yes | - | yes | pos | 1.604951e-02 | + |
| R3_10010100 | non-unate | 0.2 | 0.12 | 0.22 | 1 | yes | - | yes | pos | 1.604266e-02 | + |
| R3_10010100 | non-unate | 0.2 | 0.12 | 0.28 | 1 | yes | - | yes | pos | 1.384176e-02 | + |
| R3_10010100 | non-unate | 0.2 | 0.12 | 0.34 | 1 | yes | 0 | no | neg | -1.244158e-03 | - |
| R3_10010100 | non-unate | 0.2 | 0.12 | 0.4 | 0 | yes | 1 2 01 02 12 012 | no | neg | -3.318438e-02 | - |
| R3_10010100 | non-unate | 0.2 | 0.12 | 0.46 | 0 | yes | 1 2 01 02 12 012 | no | neg | -1.224785e-02 | - |
| R3_10010100 | non-unate | 0.02 | 0.46 | 0.04 | 1 | yes | - | yes | pos | 6.073238e-03 | + |
| R3_10010100 | non-unate | 0.02 | 0.46 | 0.1 | 1 | yes | - | yes | pos | 1.215498e-02 | + |
| R3_10010100 | non-unate | 0.02 | 0.46 | 0.16 | 1 | yes | - | yes | pos | 3.305856e-02 | + |
| R3_10010100 | non-unate | 0.02 | 0.46 | 0.22 | 1 | yes | - | yes | pos | 2.874559e-02 | + |
| R3_10010100 | non-unate | 0.02 | 0.46 | 0.28 | 1 | yes | - | yes | pos | 5.670099e-03 | + |
| R3_10010100 | non-unate | 0.02 | 0.46 | 0.34 | 1 | yes | 0 | no | neg | -4.595448e-04 | - |
| R3_10010100 | non-unate | 0.02 | 0.46 | 0.4 | 1 | yes | 0 | no | neg | -2.581081e-03 | - |
| R3_10010100 | non-unate | 0.02 | 0.46 | 0.46 | 0 | yes | 1 2 01 02 12 012 | no | neg | -4.503992e-03 | - |
| R3_01010100 | mixed | 0.05 | 0.3 | 0.04 | 0 | yes | 1 2 12 | no | neg | -4.403591e-03 | - |
| R3_01010100 | mixed | 0.05 | 0.3 | 0.1 | 0 | yes | 1 2 12 | no | neg | -1.055675e-02 | - |
| R3_01010100 | mixed | 0.05 | 0.3 | 0.16 | 0 | yes | 1 2 12 | no | neg | -1.567937e-02 | - |
| R3_01010100 | mixed | 0.05 | 0.3 | 0.22 | 0 | yes | 1 2 12 | no | neg | -1.925236e-02 | - |
| R3_01010100 | mixed | 0.05 | 0.3 | 0.28 | 0 | yes | 1 2 12 | no | neg | -2.077882e-02 | - |
| R3_01010100 | mixed | 0.05 | 0.3 | 0.34 | 0 | yes | 1 2 12 | no | neg | -1.975896e-02 | - |
| R3_01010100 | mixed | 0.05 | 0.3 | 0.4 | 0 | yes | 1 2 12 | no | neg | -1.564478e-02 | - |
| R3_01010100 | mixed | 0.05 | 0.3 | 0.46 | 0 | yes | 1 2 12 | no | neg | -7.768235e-03 | - |
| R3_01010100 | mixed | 0.2 | 0.12 | 0.04 | 0 | yes | 1 2 12 | no | neg | -5.838786e-03 | - |
| R3_01010100 | mixed | 0.2 | 0.12 | 0.1 | 0 | yes | 1 2 12 | no | neg | -1.402157e-02 | - |
| R3_01010100 | mixed | 0.2 | 0.12 | 0.16 | 0 | yes | 1 2 12 | no | neg | -2.086304e-02 | - |
| R3_01010100 | mixed | 0.2 | 0.12 | 0.22 | 0 | yes | 1 2 12 | no | neg | -2.565997e-02 | - |
| R3_01010100 | mixed | 0.2 | 0.12 | 0.28 | 0 | yes | 1 2 12 | no | neg | -2.772823e-02 | - |
| R3_01010100 | mixed | 0.2 | 0.12 | 0.34 | 0 | yes | 1 2 12 | no | neg | -2.637640e-02 | - |
| R3_01010100 | mixed | 0.2 | 0.12 | 0.4 | 0 | yes | 1 2 12 | no | neg | -2.086188e-02 | - |
| R3_01010100 | mixed | 0.2 | 0.12 | 0.46 | 0 | yes | 1 2 12 | no | neg | -1.032621e-02 | - |
| R3_01010100 | mixed | 0.02 | 0.46 | 0.04 | 0 | yes | 1 2 12 | no | neg | -2.155998e-03 | - |
| R3_01010100 | mixed | 0.02 | 0.46 | 0.1 | 0 | yes | 1 2 12 | no | neg | -5.167081e-03 | - |
| R3_01010100 | mixed | 0.02 | 0.46 | 0.16 | 0 | yes | 1 2 12 | no | neg | -7.671990e-03 | - |
| R3_01010100 | mixed | 0.02 | 0.46 | 0.22 | 0 | yes | 1 2 12 | no | neg | -9.417458e-03 | - |
| R3_01010100 | mixed | 0.02 | 0.46 | 0.28 | 0 | yes | 1 2 12 | no | neg | -1.016179e-02 | - |
| R3_01010100 | mixed | 0.02 | 0.46 | 0.34 | 0 | yes | 1 2 12 | no | neg | -9.662228e-03 | - |
| R3_01010100 | mixed | 0.02 | 0.46 | 0.4 | 0 | yes | 1 2 12 | no | neg | -7.651685e-03 | - |
| R3_01010100 | mixed | 0.02 | 0.46 | 0.46 | 0 | yes | 1 2 12 | no | neg | -3.801478e-03 | - |
| R3_00110100 | non-unate | 0.05 | 0.3 | 0.04 | 0 | yes | 2 | no | neg | -3.276662e-04 | - |
| R3_00110100 | non-unate | 0.05 | 0.3 | 0.1 | 0 | yes | 2 | no | neg | -1.777725e-03 | - |
| R3_00110100 | non-unate | 0.05 | 0.3 | 0.16 | 0 | yes | 2 | no | neg | -3.857781e-03 | - |
| R3_00110100 | non-unate | 0.05 | 0.3 | 0.22 | 0 | yes | 2 | no | neg | -5.987698e-03 | - |
| R3_00110100 | non-unate | 0.05 | 0.3 | 0.28 | 0 | yes | 2 | no | neg | -7.599681e-03 | - |
| R3_00110100 | non-unate | 0.05 | 0.3 | 0.34 | 0 | yes | 2 | no | neg | -8.138078e-03 | - |
| R3_00110100 | non-unate | 0.05 | 0.3 | 0.4 | 0 | yes | 2 | no | neg | -7.047691e-03 | - |
| R3_00110100 | non-unate | 0.05 | 0.3 | 0.46 | 0 | yes | 2 | no | neg | -3.746689e-03 | - |
| R3_00110100 | non-unate | 0.2 | 0.12 | 0.04 | 0 | yes | 2 | no | neg | -4.340383e-04 | - |
| R3_00110100 | non-unate | 0.2 | 0.12 | 0.1 | 0 | yes | 2 | no | neg | -2.355760e-03 | - |
| R3_00110100 | non-unate | 0.2 | 0.12 | 0.16 | 0 | yes | 2 | no | neg | -5.115551e-03 | - |
| R3_00110100 | non-unate | 0.2 | 0.12 | 0.22 | 0 | yes | 2 | no | neg | -7.946430e-03 | - |
| R3_00110100 | non-unate | 0.2 | 0.12 | 0.28 | 0 | yes | 2 | no | neg | -1.009375e-02 | - |
| R3_00110100 | non-unate | 0.2 | 0.12 | 0.34 | 0 | yes | 2 | no | neg | -1.081411e-02 | - |
| R3_00110100 | non-unate | 0.2 | 0.12 | 0.4 | 0 | yes | 2 | no | neg | -9.363392e-03 | - |
| R3_00110100 | non-unate | 0.2 | 0.12 | 0.46 | 0 | yes | 2 | no | neg | -4.971218e-03 | - |
| R3_00110100 | non-unate | 0.02 | 0.46 | 0.04 | 0 | yes | 2 | no | neg | -1.604508e-04 | - |
| R3_00110100 | non-unate | 0.02 | 0.46 | 0.1 | 0 | yes | 2 | no | neg | -8.704554e-04 | - |
| R3_00110100 | non-unate | 0.02 | 0.46 | 0.16 | 0 | yes | 2 | no | neg | -1.888730e-03 | - |
| R3_00110100 | non-unate | 0.02 | 0.46 | 0.22 | 0 | yes | 2 | no | neg | -2.931089e-03 | - |
| R3_00110100 | non-unate | 0.02 | 0.46 | 0.28 | 0 | yes | 2 | no | neg | -3.719644e-03 | - |
| R3_00110100 | non-unate | 0.02 | 0.46 | 0.34 | 0 | yes | 2 | no | neg | -3.982781e-03 | - |
| R3_00110100 | non-unate | 0.02 | 0.46 | 0.4 | 0 | yes | 2 | no | neg | -3.449232e-03 | - |
| R3_00110100 | non-unate | 0.02 | 0.46 | 0.46 | 0 | yes | 2 | no | neg | -1.834109e-03 | - |
| R3_00010110 | non-unate | 0.05 | 0.3 | 0.04 | 0 | yes | - | yes | pos | 8.640452e-03 | + |
| R3_00010110 | non-unate | 0.05 | 0.3 | 0.1 | 0 | yes | - | yes | pos | 1.728185e-02 | + |
| R3_00010110 | non-unate | 0.05 | 0.3 | 0.16 | 0 | yes | - | yes | pos | 2.120982e-02 | + |
| R3_00010110 | non-unate | 0.05 | 0.3 | 0.22 | 0 | yes | - | yes | pos | 2.122041e-02 | + |
| R3_00010110 | non-unate | 0.05 | 0.3 | 0.28 | 0 | yes | - | yes | pos | 1.830119e-02 | + |
| R3_00010110 | non-unate | 0.05 | 0.3 | 0.34 | 0 | yes | - | yes | pos | 3.949559e-02 | + |
| R3_00010110 | non-unate | 0.05 | 0.3 | 0.4 | 0 | yes | - | yes | pos | 2.268265e-02 | + |
| R3_00010110 | non-unate | 0.05 | 0.3 | 0.46 | 0 | yes | - | yes | pos | 8.096166e-03 | + |
| R3_00010110 | non-unate | 0.2 | 0.12 | 0.04 | 0 | yes | - | yes | pos | 6.578991e-03 | + |
| R3_00010110 | non-unate | 0.2 | 0.12 | 0.1 | 0 | yes | - | yes | pos | 1.310791e-02 | + |
| R3_00010110 | non-unate | 0.2 | 0.12 | 0.16 | 0 | yes | - | yes | pos | 1.604951e-02 | + |
| R3_00010110 | non-unate | 0.2 | 0.12 | 0.22 | 0 | yes | - | yes | pos | 1.604266e-02 | + |
| R3_00010110 | non-unate | 0.2 | 0.12 | 0.28 | 0 | yes | - | yes | pos | 1.384176e-02 | + |
| R3_00010110 | non-unate | 0.2 | 0.12 | 0.34 | 0 | yes | - | yes | pos | 2.941735e-02 | + |
| R3_00010110 | non-unate | 0.2 | 0.12 | 0.4 | 0 | yes | - | yes | pos | 1.704982e-02 | + |
| R3_00010110 | non-unate | 0.2 | 0.12 | 0.46 | 0 | yes | - | yes | pos | 6.145965e-03 | + |
| R3_00010110 | non-unate | 0.02 | 0.46 | 0.04 | 0 | yes | - | yes | pos | 6.073238e-03 | + |
| R3_00010110 | non-unate | 0.02 | 0.46 | 0.1 | 0 | yes | - | yes | pos | 1.215498e-02 | + |
| R3_00010110 | non-unate | 0.02 | 0.46 | 0.16 | 0 | yes | - | yes | pos | 3.810149e-02 | + |
| R3_00010110 | non-unate | 0.02 | 0.46 | 0.22 | 0 | yes | - | yes | pos | 3.615945e-02 | + |
| R3_00010110 | non-unate | 0.02 | 0.46 | 0.28 | 0 | yes | - | yes | pos | 3.392480e-02 | + |
| R3_00010110 | non-unate | 0.02 | 0.46 | 0.34 | 0 | yes | - | yes | pos | 2.787191e-02 | + |
| R3_00010110 | non-unate | 0.02 | 0.46 | 0.4 | 0 | yes | - | yes | pos | 1.598154e-02 | + |
| R3_00010110 | non-unate | 0.02 | 0.46 | 0.46 | 0 | yes | - | yes | pos | 5.694226e-03 | + |
| R3_00000001 | increasing | 0.05 | 0.3 | 0.04 | 0 | no | - | no | pos | 1.322708e-04 | + |
| R3_00000001 | increasing | 0.05 | 0.3 | 0.1 | 0 | no | - | no | pos | 7.199786e-04 | + |
| R3_00000001 | increasing | 0.05 | 0.3 | 0.16 | 0 | no | - | no | pos | 1.570208e-03 | + |
| R3_00000001 | increasing | 0.05 | 0.3 | 0.22 | 0 | no | - | no | pos | 2.450584e-03 | + |
| R3_00000001 | increasing | 0.05 | 0.3 | 0.28 | 0 | no | - | no | pos | 3.124801e-03 | + |
| R3_00000001 | increasing | 0.05 | 0.3 | 0.34 | 0 | no | - | no | pos | 3.353474e-03 | + |
| R3_00000001 | increasing | 0.05 | 0.3 | 0.4 | 0 | no | - | no | pos | 2.897893e-03 | + |
| R3_00000001 | increasing | 0.05 | 0.3 | 0.46 | 0 | no | - | no | pos | 1.527339e-03 | + |
| R3_00000001 | increasing | 0.2 | 0.12 | 0.04 | 0 | no | - | no | pos | 1.095962e-04 | + |
| R3_00000001 | increasing | 0.2 | 0.12 | 0.1 | 0 | no | - | no | pos | 5.963630e-04 | + |
| R3_00000001 | increasing | 0.2 | 0.12 | 0.16 | 0 | no | - | no | pos | 1.299998e-03 | + |
| R3_00000001 | increasing | 0.2 | 0.12 | 0.22 | 0 | no | - | no | pos | 2.027850e-03 | + |
| R3_00000001 | increasing | 0.2 | 0.12 | 0.28 | 0 | no | - | no | pos | 2.584690e-03 | + |
| R3_00000001 | increasing | 0.2 | 0.12 | 0.34 | 0 | no | - | no | pos | 2.773308e-03 | + |
| R3_00000001 | increasing | 0.2 | 0.12 | 0.4 | 0 | no | - | no | pos | 2.397008e-03 | + |
| R3_00000001 | increasing | 0.2 | 0.12 | 0.46 | 0 | no | - | no | pos | 1.264343e-03 | + |
| R3_00000001 | increasing | 0.02 | 0.46 | 0.04 | 0 | no | - | no | pos | 9.159539e-05 | + |
| R3_00000001 | increasing | 0.02 | 0.46 | 0.1 | 0 | no | - | no | pos | 4.986000e-04 | + |
| R3_00000001 | increasing | 0.02 | 0.46 | 0.16 | 0 | no | - | no | pos | 1.087486e-03 | + |
| R3_00000001 | increasing | 0.02 | 0.46 | 0.22 | 0 | no | - | no | pos | 1.697353e-03 | + |
| R3_00000001 | increasing | 0.02 | 0.46 | 0.28 | 0 | no | - | no | pos | 2.164486e-03 | + |
| R3_00000001 | increasing | 0.02 | 0.46 | 0.34 | 0 | no | - | no | pos | 2.322958e-03 | + |
| R3_00000001 | increasing | 0.02 | 0.46 | 0.4 | 0 | no | - | no | pos | 2.007316e-03 | + |
| R3_00000001 | increasing | 0.02 | 0.46 | 0.46 | 0 | no | - | no | pos | 1.057822e-03 | + |
| R3_10000001 | non-unate | 0.05 | 0.3 | 0.04 | 1 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_10000001 | non-unate | 0.05 | 0.3 | 0.1 | 1 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_10000001 | non-unate | 0.05 | 0.3 | 0.16 | 1 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_10000001 | non-unate | 0.05 | 0.3 | 0.22 | 1 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_10000001 | non-unate | 0.05 | 0.3 | 0.28 | 1 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_10000001 | non-unate | 0.05 | 0.3 | 0.34 | 0 | no | 0 1 2 01 02 12 012 | no | neg | -3.251876e-02 | - |
| R3_10000001 | non-unate | 0.05 | 0.3 | 0.4 | 0 | no | 0 1 2 01 02 12 012 | no | neg | -1.310886e-02 | - |
| R3_10000001 | non-unate | 0.05 | 0.3 | 0.46 | 0 | no | 0 1 2 01 02 12 012 | no | neg | -2.131346e-03 | - |
| R3_10000001 | non-unate | 0.2 | 0.12 | 0.04 | 1 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_10000001 | non-unate | 0.2 | 0.12 | 0.1 | 1 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_10000001 | non-unate | 0.2 | 0.12 | 0.16 | 1 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_10000001 | non-unate | 0.2 | 0.12 | 0.22 | 1 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_10000001 | non-unate | 0.2 | 0.12 | 0.28 | 1 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_10000001 | non-unate | 0.2 | 0.12 | 0.34 | 0 | no | 0 1 2 01 02 12 012 | no | neg | -4.365864e-02 | - |
| R3_10000001 | non-unate | 0.2 | 0.12 | 0.4 | 0 | no | 0 1 2 01 02 12 012 | no | neg | -1.744949e-02 | - |
| R3_10000001 | non-unate | 0.2 | 0.12 | 0.46 | 0 | no | 0 1 2 01 02 12 012 | no | neg | -2.825208e-03 | - |
| R3_10000001 | non-unate | 0.02 | 0.46 | 0.04 | 1 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_10000001 | non-unate | 0.02 | 0.46 | 0.1 | 1 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_10000001 | non-unate | 0.02 | 0.46 | 0.16 | 1 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_10000001 | non-unate | 0.02 | 0.46 | 0.22 | 1 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_10000001 | non-unate | 0.02 | 0.46 | 0.28 | 1 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_10000001 | non-unate | 0.02 | 0.46 | 0.34 | 1 | yes | - | yes | pos | 0.000000e+00 | + |
| R3_10000001 | non-unate | 0.02 | 0.46 | 0.4 | 0 | no | 0 1 2 01 02 12 012 | no | neg | -6.413570e-03 | - |
| R3_10000001 | non-unate | 0.02 | 0.46 | 0.46 | 0 | no | 0 1 2 01 02 12 012 | no | neg | -1.043545e-03 | - |
| R3_01000001 | non-unate | 0.05 | 0.3 | 0.04 | 0 | yes | 1 2 12 | no | neg | -7.477095e-03 | - |
| R3_01000001 | non-unate | 0.05 | 0.3 | 0.1 | 0 | yes | 1 2 12 | no | neg | -1.402231e-02 | - |
| R3_01000001 | non-unate | 0.05 | 0.3 | 0.16 | 0 | yes | 1 2 12 | no | neg | -1.615838e-02 | - |
| R3_01000001 | non-unate | 0.05 | 0.3 | 0.22 | 0 | yes | 1 2 12 | no | neg | -1.507942e-02 | - |
| R3_01000001 | non-unate | 0.05 | 0.3 | 0.28 | 0 | yes | 1 2 12 | no | neg | -1.189057e-02 | - |
| R3_01000001 | non-unate | 0.05 | 0.3 | 0.34 | 0 | yes | 1 2 12 | no | neg | -7.676120e-03 | - |
| R3_01000001 | non-unate | 0.05 | 0.3 | 0.4 | 0 | yes | 1 2 12 | no | neg | -3.546170e-03 | - |
| R3_01000001 | non-unate | 0.05 | 0.3 | 0.46 | 0 | yes | 1 2 12 | no | neg | -6.549851e-04 | - |
| R3_01000001 | non-unate | 0.2 | 0.12 | 0.04 | 0 | yes | 1 2 12 | no | neg | -9.921089e-03 | - |
| R3_01000001 | non-unate | 0.2 | 0.12 | 0.1 | 0 | yes | 1 2 12 | no | neg | -1.863927e-02 | - |
| R3_01000001 | non-unate | 0.2 | 0.12 | 0.16 | 0 | yes | 1 2 12 | no | neg | -2.149611e-02 | - |
| R3_01000001 | non-unate | 0.2 | 0.12 | 0.22 | 0 | yes | 1 2 12 | no | neg | -2.005934e-02 | - |
| R3_01000001 | non-unate | 0.2 | 0.12 | 0.28 | 0 | yes | 1 2 12 | no | neg | -1.580552e-02 | - |
| R3_01000001 | non-unate | 0.2 | 0.12 | 0.34 | 0 | yes | 1 2 12 | no | neg | -1.019165e-02 | - |
| R3_01000001 | non-unate | 0.2 | 0.12 | 0.4 | 0 | yes | 1 2 12 | no | neg | -4.702455e-03 | - |
| R3_01000001 | non-unate | 0.2 | 0.12 | 0.46 | 0 | yes | 1 2 12 | no | neg | -8.677441e-04 | - |
| R3_01000001 | non-unate | 0.02 | 0.46 | 0.04 | 0 | yes | 1 2 12 | no | neg | -3.660355e-03 | - |
| R3_01000001 | non-unate | 0.02 | 0.46 | 0.1 | 0 | yes | 1 2 12 | no | neg | -6.862441e-03 | - |
| R3_01000001 | non-unate | 0.02 | 0.46 | 0.16 | 0 | yes | 1 2 12 | no | neg | -7.906704e-03 | - |
| R3_01000001 | non-unate | 0.02 | 0.46 | 0.22 | 0 | yes | 1 2 12 | no | neg | -7.378788e-03 | - |
| R3_01000001 | non-unate | 0.02 | 0.46 | 0.28 | 0 | yes | 1 2 12 | no | neg | -5.819102e-03 | - |
| R3_01000001 | non-unate | 0.02 | 0.46 | 0.34 | 0 | yes | 1 2 12 | no | neg | -3.757330e-03 | - |
| R3_01000001 | non-unate | 0.02 | 0.46 | 0.4 | 0 | yes | 1 2 12 | no | neg | -1.736155e-03 | - |
| R3_01000001 | non-unate | 0.02 | 0.46 | 0.46 | 0 | yes | 1 2 12 | no | neg | -3.207231e-04 | - |
| R3_11000001 | non-unate | 0.05 | 0.3 | 0.04 | 1 | yes | 0 | no | neg | -3.276616e-04 | - |
| R3_11000001 | non-unate | 0.05 | 0.3 | 0.1 | 1 | yes | 0 | no | neg | -1.777341e-03 | - |
| R3_11000001 | non-unate | 0.05 | 0.3 | 0.16 | 1 | yes | 0 | no | neg | -3.854534e-03 | - |
| R3_11000001 | non-unate | 0.05 | 0.3 | 0.22 | 1 | yes | 0 | no | neg | -5.975695e-03 | - |
| R3_11000001 | non-unate | 0.05 | 0.3 | 0.28 | 1 | yes | 0 | no | neg | -7.572500e-03 | - |
| R3_11000001 | non-unate | 0.05 | 0.3 | 0.34 | 1 | yes | 0 | no | neg | -8.097021e-03 | - |
| R3_11000001 | non-unate | 0.05 | 0.3 | 0.4 | 1 | yes | 0 | no | neg | -7.009466e-03 | - |
| R3_11000001 | non-unate | 0.05 | 0.3 | 0.46 | 0 | no | 1 2 01 02 12 012 | no | neg | -1.047321e-02 | - |
| R3_11000001 | non-unate | 0.2 | 0.12 | 0.04 | 1 | yes | 0 | no | neg | -4.340346e-04 | - |
| R3_11000001 | non-unate | 0.2 | 0.12 | 0.1 | 1 | yes | 0 | no | neg | -2.355461e-03 | - |
| R3_11000001 | non-unate | 0.2 | 0.12 | 0.16 | 1 | yes | 0 | no | neg | -5.113131e-03 | - |
| R3_11000001 | non-unate | 0.2 | 0.12 | 0.22 | 1 | yes | 0 | no | neg | -7.937897e-03 | - |
| R3_11000001 | non-unate | 0.2 | 0.12 | 0.28 | 1 | yes | 0 | no | neg | -1.007536e-02 | - |
| R3_11000001 | non-unate | 0.2 | 0.12 | 0.34 | 1 | yes | 0 | no | neg | -1.078771e-02 | - |
| R3_11000001 | non-unate | 0.2 | 0.12 | 0.4 | 0 | no | 1 2 01 02 12 012 | no | neg | -4.196681e-02 | - |
| R3_11000001 | non-unate | 0.2 | 0.12 | 0.46 | 0 | no | 1 2 01 02 12 012 | no | neg | -1.394373e-02 | - |
| R3_11000001 | non-unate | 0.02 | 0.46 | 0.04 | 1 | yes | 0 | no | neg | -1.604484e-04 | - |
| R3_11000001 | non-unate | 0.02 | 0.46 | 0.1 | 1 | yes | 0 | no | neg | -8.702518e-04 | - |
| R3_11000001 | non-unate | 0.02 | 0.46 | 0.16 | 1 | yes | 0 | no | neg | -1.886998e-03 | - |
| R3_11000001 | non-unate | 0.02 | 0.46 | 0.22 | 1 | yes | 0 | no | neg | -2.924634e-03 | - |
| R3_11000001 | non-unate | 0.02 | 0.46 | 0.28 | 1 | yes | 0 | no | neg | -3.704893e-03 | - |
| R3_11000001 | non-unate | 0.02 | 0.46 | 0.34 | 1 | yes | 0 | no | neg | -3.960284e-03 | - |
| R3_11000001 | non-unate | 0.02 | 0.46 | 0.4 | 1 | yes | 0 | no | neg | -3.428082e-03 | - |
| R3_11000001 | non-unate | 0.02 | 0.46 | 0.46 | 0 | no | 1 2 01 02 12 012 | no | neg | -5.123658e-03 | - |
| R3_01100001 | non-unate | 0.05 | 0.3 | 0.04 | 0 | yes | 2 | no | neg | -1.514069e-02 | - |
| R3_01100001 | non-unate | 0.05 | 0.3 | 0.1 | 0 | yes | 2 | no | neg | -2.918629e-02 | - |
| R3_01100001 | non-unate | 0.05 | 0.3 | 0.16 | 0 | yes | 2 | no | neg | -3.509647e-02 | - |
| R3_01100001 | non-unate | 0.05 | 0.3 | 0.22 | 0 | yes | 2 | no | neg | -3.493771e-02 | - |
| R3_01100001 | non-unate | 0.05 | 0.3 | 0.28 | 0 | yes | 2 | no | neg | -3.038545e-02 | - |
| R3_01100001 | non-unate | 0.05 | 0.3 | 0.34 | 0 | yes | 2 02 12 | no | neg | -2.290517e-02 | - |
| R3_01100001 | non-unate | 0.05 | 0.3 | 0.4 | 0 | yes | 2 02 12 | no | neg | -1.393692e-02 | - |
| R3_01100001 | non-unate | 0.05 | 0.3 | 0.46 | 0 | yes | 2 02 12 | no | neg | -5.039120e-03 | - |
| R3_01100001 | non-unate | 0.2 | 0.12 | 0.04 | 0 | yes | 2 | no | neg | -2.013042e-02 | - |
| R3_01100001 | non-unate | 0.2 | 0.12 | 0.1 | 0 | yes | 2 | no | neg | -3.899070e-02 | - |
| R3_01100001 | non-unate | 0.2 | 0.12 | 0.16 | 0 | yes | 2 | no | neg | -4.703601e-02 | - |
| R3_01100001 | non-unate | 0.2 | 0.12 | 0.22 | 0 | yes | 2 | no | neg | -4.688119e-02 | - |
| R3_01100001 | non-unate | 0.2 | 0.12 | 0.28 | 0 | yes | 2 | no | neg | -4.074194e-02 | - |
| R3_01100001 | non-unate | 0.2 | 0.12 | 0.34 | 0 | yes | 2 02 12 | no | neg | -3.063707e-02 | - |
| R3_01100001 | non-unate | 0.2 | 0.12 | 0.4 | 0 | yes | 2 02 12 | no | neg | -1.857536e-02 | - |
| R3_01100001 | non-unate | 0.2 | 0.12 | 0.46 | 0 | yes | 2 02 12 | no | neg | -6.690152e-03 | - |
| R3_01100001 | non-unate | 0.02 | 0.46 | 0.04 | 0 | yes | 2 | no | neg | -7.409506e-03 | - |
| R3_01100001 | non-unate | 0.02 | 0.46 | 0.1 | 0 | yes | 2 | no | neg | -1.427137e-02 | - |
| R3_01100001 | non-unate | 0.02 | 0.46 | 0.16 | 0 | yes | 2 | no | neg | -1.715139e-02 | - |
| R3_01100001 | non-unate | 0.02 | 0.46 | 0.22 | 0 | yes | 2 | no | neg | -1.706950e-02 | - |
| R3_01100001 | non-unate | 0.02 | 0.46 | 0.28 | 0 | yes | 2 | no | neg | -1.484690e-02 | - |
| R3_01100001 | non-unate | 0.02 | 0.46 | 0.34 | 0 | yes | 2 02 12 | no | neg | -1.119652e-02 | - |
| R3_01100001 | non-unate | 0.02 | 0.46 | 0.4 | 0 | yes | 2 02 12 | no | neg | -6.816934e-03 | - |
| R3_01100001 | non-unate | 0.02 | 0.46 | 0.46 | 0 | yes | 2 02 12 | no | neg | -2.466511e-03 | - |
| R3_10010001 | non-unate | 0.05 | 0.3 | 0.04 | 1 | yes | - | yes | pos | 1.808624e-04 | + |
| R3_10010001 | non-unate | 0.05 | 0.3 | 0.1 | 1 | yes | - | yes | pos | 9.846353e-04 | + |
| R3_10010001 | non-unate | 0.05 | 0.3 | 0.16 | 1 | yes | - | yes | pos | 2.148332e-03 | + |
| R3_10010001 | non-unate | 0.05 | 0.3 | 0.22 | 1 | yes | - | yes | pos | 3.355123e-03 | + |
| R3_10010001 | non-unate | 0.05 | 0.3 | 0.28 | 1 | yes | - | yes | pos | 4.281472e-03 | + |
| R3_10010001 | non-unate | 0.05 | 0.3 | 0.34 | 0 | yes | 0 1 2 02 12 012 | no | neg | -2.949131e-02 | - |
| R3_10010001 | non-unate | 0.05 | 0.3 | 0.4 | 0 | yes | 2 02 12 012 | no | neg | -1.562271e-02 | - |
| R3_10010001 | non-unate | 0.05 | 0.3 | 0.46 | 0 | yes | 2 02 12 | no | neg | -5.151041e-03 | - |
| R3_10010001 | non-unate | 0.2 | 0.12 | 0.04 | 1 | yes | - | yes | pos | 1.381877e-04 | + |
| R3_10010001 | non-unate | 0.2 | 0.12 | 0.1 | 1 | yes | - | yes | pos | 7.520179e-04 | + |
| R3_10010001 | non-unate | 0.2 | 0.12 | 0.16 | 1 | yes | - | yes | pos | 1.639735e-03 | + |
| R3_10010001 | non-unate | 0.2 | 0.12 | 0.22 | 1 | yes | - | yes | pos | 2.558825e-03 | + |
| R3_10010001 | non-unate | 0.2 | 0.12 | 0.28 | 1 | yes | - | yes | pos | 3.262900e-03 | + |
| R3_10010001 | non-unate | 0.2 | 0.12 | 0.34 | 0 | yes | 0 1 2 02 12 012 | no | neg | -3.964593e-02 | - |
| R3_10010001 | non-unate | 0.2 | 0.12 | 0.4 | 0 | yes | 2 02 12 012 | no | neg | -2.084662e-02 | - |
| R3_10010001 | non-unate | 0.2 | 0.12 | 0.46 | 0 | yes | 2 02 12 | no | neg | -6.839239e-03 | - |
| R3_10010001 | non-unate | 0.02 | 0.46 | 0.04 | 1 | yes | - | yes | pos | 1.270535e-04 | + |
| R3_10010001 | non-unate | 0.02 | 0.46 | 0.1 | 1 | yes | - | yes | pos | 6.917382e-04 | + |
| R3_10010001 | non-unate | 0.02 | 0.46 | 0.16 | 1 | yes | - | yes | pos | 1.509440e-03 | + |
| R3_10010001 | non-unate | 0.02 | 0.46 | 0.22 | 1 | yes | - | yes | pos | 2.357667e-03 | + |
| R3_10010001 | non-unate | 0.02 | 0.46 | 0.28 | 1 | yes | - | yes | pos | 4.832695e-03 | + |
| R3_10010001 | non-unate | 0.02 | 0.46 | 0.34 | 1 | yes | 01 | no | neg | -2.560310e-03 | - |
| R3_10010001 | non-unate | 0.02 | 0.46 | 0.4 | 0 | yes | 2 02 12 012 | no | neg | -7.639756e-03 | - |
| R3_10010001 | non-unate | 0.02 | 0.46 | 0.46 | 0 | yes | 2 02 12 | no | neg | -2.521257e-03 | - |
| R3_01010001 | mixed | 0.05 | 0.3 | 0.04 | 0 | yes | 2 12 | no | neg | -7.799307e-03 | - |
| R3_01010001 | mixed | 0.05 | 0.3 | 0.1 | 0 | yes | 2 12 | no | neg | -1.574100e-02 | - |
| R3_01010001 | mixed | 0.05 | 0.3 | 0.16 | 0 | yes | 2 12 | no | neg | -1.986037e-02 | - |
| R3_01010001 | mixed | 0.05 | 0.3 | 0.22 | 0 | yes | 2 12 | no | neg | -2.083073e-02 | - |
| R3_01010001 | mixed | 0.05 | 0.3 | 0.28 | 0 | yes | 2 12 | no | neg | -1.924412e-02 | - |
| R3_01010001 | mixed | 0.05 | 0.3 | 0.34 | 0 | yes | 2 12 | no | neg | -1.563829e-02 | - |
| R3_01010001 | mixed | 0.05 | 0.3 | 0.4 | 0 | yes | 2 12 | no | neg | -1.052152e-02 | - |
| R3_01010001 | mixed | 0.05 | 0.3 | 0.46 | 0 | yes | 2 12 | no | neg | -4.394411e-03 | - |
| R3_01010001 | mixed | 0.2 | 0.12 | 0.04 | 0 | yes | 2 12 | no | neg | -1.034945e-02 | - |
| R3_01010001 | mixed | 0.2 | 0.12 | 0.1 | 0 | yes | 2 12 | no | neg | -2.093431e-02 | - |
| R3_01010001 | mixed | 0.2 | 0.12 | 0.16 | 0 | yes | 2 12 | no | neg | -2.645311e-02 | - |
| R3_01010001 | mixed | 0.2 | 0.12 | 0.22 | 0 | yes | 2 12 | no | neg | -2.776763e-02 | - |
| R3_01010001 | mixed | 0.2 | 0.12 | 0.28 | 0 | yes | 2 12 | no | neg | -2.565370e-02 | - |
| R3_01010001 | mixed | 0.2 | 0.12 | 0.34 | 0 | yes | 2 12 | no | neg | -2.083184e-02 | - |
| R3_01010001 | mixed | 0.2 | 0.12 | 0.4 | 0 | yes | 2 12 | no | neg | -1.399492e-02 | - |
| R3_01010001 | mixed | 0.2 | 0.12 | 0.46 | 0 | yes | 2 12 | no | neg | -5.831897e-03 | - |
| R3_01010001 | mixed | 0.02 | 0.46 | 0.04 | 0 | yes | 2 12 | no | neg | -3.818040e-03 | - |
| R3_01010001 | mixed | 0.02 | 0.46 | 0.1 | 0 | yes | 2 12 | no | neg | -7.702911e-03 | - |
| R3_01010001 | mixed | 0.02 | 0.46 | 0.16 | 0 | yes | 2 12 | no | neg | -9.716160e-03 | - |
| R3_01010001 | mixed | 0.02 | 0.46 | 0.22 | 0 | yes | 2 12 | no | neg | -1.018938e-02 | - |
| R3_01010001 | mixed | 0.02 | 0.46 | 0.28 | 0 | yes | 2 12 | no | neg | -9.413076e-03 | - |
| R3_01010001 | mixed | 0.02 | 0.46 | 0.34 | 0 | yes | 2 12 | no | neg | -7.650157e-03 | - |
| R3_01010001 | mixed | 0.02 | 0.46 | 0.4 | 0 | yes | 2 12 | no | neg | -5.148343e-03 | - |
| R3_01010001 | mixed | 0.02 | 0.46 | 0.46 | 0 | yes | 2 12 | no | neg | -2.151108e-03 | - |
| R3_00011001 | non-unate | 0.05 | 0.3 | 0.04 | 0 | yes | - | yes | pos | 1.808624e-04 | + |
| R3_00011001 | non-unate | 0.05 | 0.3 | 0.1 | 0 | yes | - | yes | pos | 9.846353e-04 | + |
| R3_00011001 | non-unate | 0.05 | 0.3 | 0.16 | 0 | yes | - | yes | pos | 2.148332e-03 | + |
| R3_00011001 | non-unate | 0.05 | 0.3 | 0.22 | 0 | yes | - | yes | pos | 3.355123e-03 | + |
| R3_00011001 | non-unate | 0.05 | 0.3 | 0.28 | 0 | yes | - | yes | pos | 4.281472e-03 | + |
| R3_00011001 | non-unate | 0.05 | 0.3 | 0.34 | 0 | yes | - | yes | pos | 4.597411e-03 | + |
| R3_00011001 | non-unate | 0.05 | 0.3 | 0.4 | 0 | yes | - | yes | pos | 3.972810e-03 | + |
| R3_00011001 | non-unate | 0.05 | 0.3 | 0.46 | 0 | yes | - | yes | pos | 2.091661e-03 | + |
| R3_00011001 | non-unate | 0.2 | 0.12 | 0.04 | 0 | yes | - | yes | pos | 1.381877e-04 | + |
| R3_00011001 | non-unate | 0.2 | 0.12 | 0.1 | 0 | yes | - | yes | pos | 7.520179e-04 | + |
| R3_00011001 | non-unate | 0.2 | 0.12 | 0.16 | 0 | yes | - | yes | pos | 1.639735e-03 | + |
| R3_00011001 | non-unate | 0.2 | 0.12 | 0.22 | 0 | yes | - | yes | pos | 2.558825e-03 | + |
| R3_00011001 | non-unate | 0.2 | 0.12 | 0.28 | 0 | yes | - | yes | pos | 3.262900e-03 | + |
| R3_00011001 | non-unate | 0.2 | 0.12 | 0.34 | 0 | yes | - | yes | pos | 3.502097e-03 | + |
| R3_00011001 | non-unate | 0.2 | 0.12 | 0.4 | 0 | yes | - | yes | pos | 3.026812e-03 | + |
| R3_00011001 | non-unate | 0.2 | 0.12 | 0.46 | 0 | yes | - | yes | pos | 1.595554e-03 | + |
| R3_00011001 | non-unate | 0.02 | 0.46 | 0.04 | 0 | yes | - | yes | pos | 1.270535e-04 | + |
| R3_00011001 | non-unate | 0.02 | 0.46 | 0.1 | 0 | yes | - | yes | pos | 6.917382e-04 | + |
| R3_00011001 | non-unate | 0.02 | 0.46 | 0.16 | 0 | yes | - | yes | pos | 1.509440e-03 | + |
| R3_00011001 | non-unate | 0.02 | 0.46 | 0.22 | 0 | yes | - | yes | pos | 2.357667e-03 | + |
| R3_00011001 | non-unate | 0.02 | 0.46 | 0.28 | 0 | yes | - | yes | pos | 3.009021e-03 | + |
| R3_00011001 | non-unate | 0.02 | 0.46 | 0.34 | 0 | yes | - | yes | pos | 3.231345e-03 | + |
| R3_00011001 | non-unate | 0.02 | 0.46 | 0.4 | 0 | yes | - | yes | pos | 2.792277e-03 | + |
| R3_00011001 | non-unate | 0.02 | 0.46 | 0.46 | 0 | yes | - | yes | pos | 1.469801e-03 | + |
| R3_00010101 | increasing | 0.05 | 0.3 | 0.04 | 0 | yes | - | yes | pos | 6.684775e-03 | + |
| R3_00010101 | increasing | 0.05 | 0.3 | 0.1 | 0 | yes | - | yes | pos | 1.414183e-02 | + |
| R3_00010101 | increasing | 0.05 | 0.3 | 0.16 | 0 | yes | - | yes | pos | 1.858694e-02 | + |
| R3_00010101 | increasing | 0.05 | 0.3 | 0.22 | 0 | yes | - | yes | pos | 2.020206e-02 | + |
| R3_00010101 | increasing | 0.05 | 0.3 | 0.28 | 0 | yes | - | yes | pos | 1.925806e-02 | + |
| R3_00010101 | increasing | 0.05 | 0.3 | 0.34 | 0 | yes | - | yes | pos | 1.609688e-02 | + |
| R3_00010101 | increasing | 0.05 | 0.3 | 0.4 | 0 | yes | - | yes | pos | 1.111730e-02 | + |
| R3_00010101 | increasing | 0.05 | 0.3 | 0.46 | 0 | yes | - | yes | pos | 4.763459e-03 | + |
| R3_00010101 | increasing | 0.2 | 0.12 | 0.04 | 0 | yes | - | yes | pos | 5.094031e-03 | + |
| R3_00010101 | increasing | 0.2 | 0.12 | 0.1 | 0 | yes | - | yes | pos | 1.074179e-02 | + |
| R3_00010101 | increasing | 0.2 | 0.12 | 0.16 | 0 | yes | - | yes | pos | 1.408573e-02 | + |
| R3_00010101 | increasing | 0.2 | 0.12 | 0.22 | 0 | yes | - | yes | pos | 1.528844e-02 | + |
| R3_00010101 | increasing | 0.2 | 0.12 | 0.28 | 0 | yes | - | yes | pos | 1.456783e-02 | + |
| R3_00010101 | increasing | 0.2 | 0.12 | 0.34 | 0 | yes | - | yes | pos | 1.218473e-02 | + |
| R3_00010101 | increasing | 0.2 | 0.12 | 0.4 | 0 | yes | - | yes | pos | 8.432263e-03 | + |
| R3_00010101 | increasing | 0.2 | 0.12 | 0.46 | 0 | yes | - | yes | pos | 3.626409e-03 | + |
| R3_00010101 | increasing | 0.02 | 0.46 | 0.04 | 0 | yes | - | yes | pos | 4.697997e-03 | + |
| R3_00010101 | increasing | 0.02 | 0.46 | 0.1 | 0 | yes | - | yes | pos | 9.944078e-03 | + |
| R3_00010101 | increasing | 0.02 | 0.46 | 0.16 | 0 | yes | - | yes | pos | 1.307486e-02 | + |
| R3_00010101 | increasing | 0.02 | 0.46 | 0.22 | 0 | yes | - | yes | pos | 1.421456e-02 | + |
| R3_00010101 | increasing | 0.02 | 0.46 | 0.28 | 0 | yes | - | yes | pos | 1.355164e-02 | + |
| R3_00010101 | increasing | 0.02 | 0.46 | 0.34 | 0 | yes | - | yes | pos | 1.132617e-02 | + |
| R3_00010101 | increasing | 0.02 | 0.46 | 0.4 | 0 | yes | - | yes | pos | 7.819898e-03 | + |
| R3_00010101 | increasing | 0.02 | 0.46 | 0.46 | 0 | yes | - | yes | pos | 3.348467e-03 | + |
| R2_1000 | decreasing | 0.05 | 0.3 | 0.04 | 1 | yes | - | yes | pos | 7.021401e-03 | + |
| R2_1000 | decreasing | 0.05 | 0.3 | 0.1 | 1 | yes | - | yes | pos | 1.542731e-02 | + |
| R2_1000 | decreasing | 0.05 | 0.3 | 0.16 | 1 | yes | - | yes | pos | 2.114054e-02 | + |
| R2_1000 | decreasing | 0.05 | 0.3 | 0.22 | 1 | yes | - | yes | pos | 2.404366e-02 | + |
| R2_1000 | decreasing | 0.05 | 0.3 | 0.28 | 1 | yes | - | yes | pos | 2.406748e-02 | + |
| R2_1000 | decreasing | 0.05 | 0.3 | 0.34 | 1 | yes | - | yes | pos | 2.119666e-02 | + |
| R2_1000 | decreasing | 0.05 | 0.3 | 0.4 | 1 | yes | - | yes | pos | 1.547859e-02 | + |
| R2_1000 | decreasing | 0.05 | 0.3 | 0.46 | 0 | no | 0 1 01 | no | neg | -2.577163e-02 | - |
| R2_1000 | decreasing | 0.2 | 0.12 | 0.04 | 1 | yes | - | yes | pos | 6.056007e-03 | + |
| R2_1000 | decreasing | 0.2 | 0.12 | 0.1 | 1 | yes | - | yes | pos | 1.327574e-02 | + |
| R2_1000 | decreasing | 0.2 | 0.12 | 0.16 | 1 | yes | - | yes | pos | 1.816115e-02 | + |
| R2_1000 | decreasing | 0.2 | 0.12 | 0.22 | 1 | yes | - | yes | pos | 2.063269e-02 | + |
| R2_1000 | decreasing | 0.2 | 0.12 | 0.28 | 1 | yes | - | yes | pos | 2.064501e-02 | + |
| R2_1000 | decreasing | 0.2 | 0.12 | 0.34 | 1 | yes | - | yes | pos | 1.819014e-02 | + |
| R2_1000 | decreasing | 0.2 | 0.12 | 0.4 | 1 | yes | - | yes | pos | 1.330212e-02 | + |
| R2_1000 | decreasing | 0.2 | 0.12 | 0.46 | 0 | no | 0 1 01 | no | neg | -2.734349e-02 | - |
| R2_1000 | decreasing | 0.02 | 0.46 | 0.04 | 1 | yes | - | yes | pos | 5.034643e-03 | + |
| R2_1000 | decreasing | 0.02 | 0.46 | 0.1 | 1 | yes | - | yes | pos | 1.106621e-02 | + |
| R2_1000 | decreasing | 0.02 | 0.46 | 0.16 | 1 | yes | - | yes | pos | 1.516871e-02 | + |
| R2_1000 | decreasing | 0.02 | 0.46 | 0.22 | 1 | yes | - | yes | pos | 1.725499e-02 | + |
| R2_1000 | decreasing | 0.02 | 0.46 | 0.28 | 1 | yes | - | yes | pos | 3.352054e-02 | + |
| R2_1000 | decreasing | 0.02 | 0.46 | 0.34 | 1 | yes | - | yes | pos | 2.837341e-02 | + |
| R2_1000 | decreasing | 0.02 | 0.46 | 0.4 | 1 | yes | - | yes | pos | 1.110586e-02 | + |
| R2_1000 | decreasing | 0.02 | 0.46 | 0.46 | 1 | yes | - | yes | pos | 5.046655e-03 | + |
| R4_1000000000000000 | decreasing | 0.05 | 0.3 | 0.04 | 1 | yes | - | yes | pos | 2.585921e-06 | + |
| R4_1000000000000000 | decreasing | 0.05 | 0.3 | 0.1 | 1 | yes | - | yes | pos | 3.514097e-05 | + |
| R4_1000000000000000 | decreasing | 0.05 | 0.3 | 0.16 | 1 | yes | - | yes | pos | 1.224044e-04 | + |
| R4_1000000000000000 | decreasing | 0.05 | 0.3 | 0.22 | 1 | yes | - | yes | pos | 2.622484e-04 | + |
| R4_1000000000000000 | decreasing | 0.05 | 0.3 | 0.28 | 1 | yes | - | yes | pos | 4.251767e-04 | + |
| R4_1000000000000000 | decreasing | 0.05 | 0.3 | 0.34 | 0 | yes | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no | neg | -3.701194e-02 | - |
| R4_1000000000000000 | decreasing | 0.05 | 0.3 | 0.4 | 0 | yes | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no | neg | -2.019535e-02 | - |
| R4_1000000000000000 | decreasing | 0.2 | 0.12 | 0.04 | 1 | yes | - | yes | pos | 2.088134e-06 | + |
| R4_1000000000000000 | decreasing | 0.2 | 0.12 | 0.1 | 1 | yes | - | yes | pos | 2.837533e-05 | + |
| R4_1000000000000000 | decreasing | 0.2 | 0.12 | 0.16 | 1 | yes | - | yes | pos | 9.882838e-05 | + |
| R4_1000000000000000 | decreasing | 0.2 | 0.12 | 0.22 | 1 | yes | - | yes | pos | 2.117039e-04 | + |
| R4_1000000000000000 | decreasing | 0.2 | 0.12 | 0.28 | 1 | yes | - | yes | pos | 3.431658e-04 | + |
| R4_1000000000000000 | decreasing | 0.2 | 0.12 | 0.34 | 0 | yes | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no | neg | -6.263167e-02 | - |
| R4_1000000000000000 | decreasing | 0.2 | 0.12 | 0.4 | 0 | yes | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no | neg | -3.389586e-02 | - |
| R4_1000000000000000 | decreasing | 0.33 | 0.36 | 0.04 | 1 | yes | - | yes | pos | 1.264620e-06 | + |
| R4_1000000000000000 | decreasing | 0.33 | 0.36 | 0.1 | 1 | yes | - | yes | pos | 1.718395e-05 | + |
| R4_1000000000000000 | decreasing | 0.33 | 0.36 | 0.16 | 1 | yes | - | yes | pos | 5.984271e-05 | + |
| R4_1000000000000000 | decreasing | 0.33 | 0.36 | 0.22 | 1 | yes | - | yes | pos | 1.281664e-04 | + |
| R4_1000000000000000 | decreasing | 0.33 | 0.36 | 0.28 | 1 | yes | - | yes | pos | 2.077065e-04 | + |
| R4_1000000000000000 | decreasing | 0.33 | 0.36 | 0.34 | 0 | yes | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no | neg | -1.011461e-02 | - |
| R4_1000000000000000 | decreasing | 0.33 | 0.36 | 0.4 | 0 | yes | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no | neg | -5.423741e-03 | - |
| R4_1000000000000000 | decreasing | 0.02 | 0.46 | 0.04 | 1 | yes | - | yes | pos | 1.814535e-06 | + |
| R4_1000000000000000 | decreasing | 0.02 | 0.46 | 0.1 | 1 | yes | - | yes | pos | 2.465848e-05 | + |
| R4_1000000000000000 | decreasing | 0.02 | 0.46 | 0.16 | 1 | yes | - | yes | pos | 8.589278e-05 | + |
| R4_1000000000000000 | decreasing | 0.02 | 0.46 | 0.22 | 1 | yes | - | yes | pos | 1.840279e-04 | + |
| R4_1000000000000000 | decreasing | 0.02 | 0.46 | 0.28 | 1 | yes | - | yes | pos | 2.983689e-04 | + |
| R4_1000000000000000 | decreasing | 0.02 | 0.46 | 0.34 | 1 | yes | - | yes | pos | 3.888095e-04 | + |
| R4_1000000000000000 | decreasing | 0.02 | 0.46 | 0.4 | 0 | yes | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no | neg | -7.618779e-03 | - |
| R4_0000000000000001 | increasing | 0.05 | 0.3 | 0.04 | 0 | no | - | no | pos | 2.585921e-06 | + |
| R4_0000000000000001 | increasing | 0.05 | 0.3 | 0.1 | 0 | no | - | no | pos | 3.514097e-05 | + |
| R4_0000000000000001 | increasing | 0.05 | 0.3 | 0.16 | 0 | no | - | no | pos | 1.224044e-04 | + |
| R4_0000000000000001 | increasing | 0.05 | 0.3 | 0.22 | 0 | no | - | no | pos | 2.622484e-04 | + |
| R4_0000000000000001 | increasing | 0.05 | 0.3 | 0.28 | 0 | no | - | no | pos | 4.251767e-04 | + |
| R4_0000000000000001 | increasing | 0.05 | 0.3 | 0.34 | 0 | no | - | no | pos | 5.540408e-04 | + |
| R4_0000000000000001 | increasing | 0.05 | 0.3 | 0.4 | 0 | no | - | no | pos | 5.639027e-04 | + |
| R4_0000000000000001 | increasing | 0.2 | 0.12 | 0.04 | 0 | no | - | no | pos | 2.088134e-06 | + |
| R4_0000000000000001 | increasing | 0.2 | 0.12 | 0.1 | 0 | no | - | no | pos | 2.837533e-05 | + |
| R4_0000000000000001 | increasing | 0.2 | 0.12 | 0.16 | 0 | no | - | no | pos | 9.882838e-05 | + |
| R4_0000000000000001 | increasing | 0.2 | 0.12 | 0.22 | 0 | no | - | no | pos | 2.117039e-04 | + |
| R4_0000000000000001 | increasing | 0.2 | 0.12 | 0.28 | 0 | no | - | no | pos | 3.431658e-04 | + |
| R4_0000000000000001 | increasing | 0.2 | 0.12 | 0.34 | 0 | no | - | no | pos | 4.471046e-04 | + |
| R4_0000000000000001 | increasing | 0.2 | 0.12 | 0.4 | 0 | no | - | no | pos | 4.550516e-04 | + |
| R4_0000000000000001 | increasing | 0.33 | 0.36 | 0.04 | 0 | no | - | no | pos | 1.264620e-06 | + |
| R4_0000000000000001 | increasing | 0.33 | 0.36 | 0.1 | 0 | no | - | no | pos | 1.718395e-05 | + |
| R4_0000000000000001 | increasing | 0.33 | 0.36 | 0.16 | 0 | no | - | no | pos | 5.984271e-05 | + |
| R4_0000000000000001 | increasing | 0.33 | 0.36 | 0.22 | 0 | no | - | no | pos | 1.281664e-04 | + |
| R4_0000000000000001 | increasing | 0.33 | 0.36 | 0.28 | 0 | no | - | no | pos | 2.077065e-04 | + |
| R4_0000000000000001 | increasing | 0.33 | 0.36 | 0.34 | 0 | no | - | no | pos | 2.705666e-04 | + |
| R4_0000000000000001 | increasing | 0.33 | 0.36 | 0.4 | 0 | no | - | no | pos | 2.753685e-04 | + |
| R4_0000000000000001 | increasing | 0.02 | 0.46 | 0.04 | 0 | no | - | no | pos | 1.814535e-06 | + |
| R4_0000000000000001 | increasing | 0.02 | 0.46 | 0.1 | 0 | no | - | no | pos | 2.465848e-05 | + |
| R4_0000000000000001 | increasing | 0.02 | 0.46 | 0.16 | 0 | no | - | no | pos | 8.589278e-05 | + |
| R4_0000000000000001 | increasing | 0.02 | 0.46 | 0.22 | 0 | no | - | no | pos | 1.840279e-04 | + |
| R4_0000000000000001 | increasing | 0.02 | 0.46 | 0.28 | 0 | no | - | no | pos | 2.983689e-04 | + |
| R4_0000000000000001 | increasing | 0.02 | 0.46 | 0.34 | 0 | no | - | no | pos | 3.888095e-04 | + |
| R4_0000000000000001 | increasing | 0.02 | 0.46 | 0.4 | 0 | no | - | no | pos | 3.957321e-04 | + |
| R4_0000000100010111 | increasing | 0.05 | 0.3 | 0.04 | 0 | yes | - | yes | pos | 2.490752e-04 | + |
| R4_0000000100010111 | increasing | 0.05 | 0.3 | 0.1 | 0 | yes | - | yes | pos | 1.274344e-03 | + |
| R4_0000000100010111 | increasing | 0.05 | 0.3 | 0.16 | 0 | yes | - | yes | pos | 2.602307e-03 | + |
| R4_0000000100010111 | increasing | 0.05 | 0.3 | 0.22 | 0 | yes | - | yes | pos | 3.781666e-03 | + |
| R4_0000000100010111 | increasing | 0.05 | 0.3 | 0.28 | 0 | yes | - | yes | pos | 4.458118e-03 | + |
| R4_0000000100010111 | increasing | 0.05 | 0.3 | 0.34 | 0 | yes | - | yes | pos | 4.385124e-03 | + |
| R4_0000000100010111 | increasing | 0.05 | 0.3 | 0.4 | 0 | yes | - | yes | pos | 3.437574e-03 | + |
| R4_0000000100010111 | increasing | 0.2 | 0.12 | 0.04 | 0 | yes | - | yes | pos | 1.873119e-04 | + |
| R4_0000000100010111 | increasing | 0.2 | 0.12 | 0.1 | 0 | yes | - | yes | pos | 9.575095e-04 | + |
| R4_0000000100010111 | increasing | 0.2 | 0.12 | 0.16 | 0 | yes | - | yes | pos | 1.953015e-03 | + |
| R4_0000000100010111 | increasing | 0.2 | 0.12 | 0.22 | 0 | yes | - | yes | pos | 2.834848e-03 | + |
| R4_0000000100010111 | increasing | 0.2 | 0.12 | 0.28 | 0 | yes | - | yes | pos | 3.339047e-03 | + |
| R4_0000000100010111 | increasing | 0.2 | 0.12 | 0.34 | 0 | yes | - | yes | pos | 3.283332e-03 | + |
| R4_0000000100010111 | increasing | 0.2 | 0.12 | 0.4 | 0 | yes | - | yes | pos | 2.575241e-03 | + |
| R4_0000000100010111 | increasing | 0.33 | 0.36 | 0.04 | 0 | yes | - | yes | pos | 1.048368e-04 | + |
| R4_0000000100010111 | increasing | 0.33 | 0.36 | 0.1 | 0 | yes | - | yes | pos | 5.353385e-04 | + |
| R4_0000000100010111 | increasing | 0.33 | 0.36 | 0.16 | 0 | yes | - | yes | pos | 1.090374e-03 | + |
| R4_0000000100010111 | increasing | 0.33 | 0.36 | 0.22 | 0 | yes | - | yes | pos | 1.580564e-03 | + |
| R4_0000000100010111 | increasing | 0.33 | 0.36 | 0.28 | 0 | yes | - | yes | pos | 1.859912e-03 | + |
| R4_0000000100010111 | increasing | 0.33 | 0.36 | 0.34 | 0 | yes | - | yes | pos | 1.828433e-03 | + |
| R4_0000000100010111 | increasing | 0.33 | 0.36 | 0.4 | 0 | yes | - | yes | pos | 1.435215e-03 | + |
| R4_0000000100010111 | increasing | 0.02 | 0.46 | 0.04 | 0 | yes | - | yes | pos | 1.769383e-04 | + |
| R4_0000000100010111 | increasing | 0.02 | 0.46 | 0.1 | 0 | yes | - | yes | pos | 9.053986e-04 | + |
| R4_0000000100010111 | increasing | 0.02 | 0.46 | 0.16 | 0 | yes | - | yes | pos | 1.849250e-03 | + |
| R4_0000000100010111 | increasing | 0.02 | 0.46 | 0.22 | 0 | yes | - | yes | pos | 2.687844e-03 | + |
| R4_0000000100010111 | increasing | 0.02 | 0.46 | 0.28 | 0 | yes | - | yes | pos | 3.169110e-03 | + |
| R4_0000000100010111 | increasing | 0.02 | 0.46 | 0.34 | 0 | yes | - | yes | pos | 3.117419e-03 | + |
| R4_0000000100010111 | increasing | 0.02 | 0.46 | 0.4 | 0 | yes | - | yes | pos | 2.443607e-03 | + |
| R4_0001010101010101 | increasing | 0.05 | 0.3 | 0.04 | 0 | yes | - | yes | pos | 4.352073e-03 | + |
| R4_0001010101010101 | increasing | 0.05 | 0.3 | 0.1 | 0 | yes | - | yes | pos | 8.784776e-03 | + |
| R4_0001010101010101 | increasing | 0.05 | 0.3 | 0.16 | 0 | yes | - | yes | pos | 1.098139e-02 | + |
| R4_0001010101010101 | increasing | 0.05 | 0.3 | 0.22 | 0 | yes | - | yes | pos | 1.132282e-02 | + |
| R4_0001010101010101 | increasing | 0.05 | 0.3 | 0.28 | 0 | yes | - | yes | pos | 1.021891e-02 | + |
| R4_0001010101010101 | increasing | 0.05 | 0.3 | 0.34 | 0 | yes | - | yes | pos | 8.074683e-03 | + |
| R4_0001010101010101 | increasing | 0.05 | 0.3 | 0.4 | 0 | yes | - | yes | pos | 5.267401e-03 | + |
| R4_0001010101010101 | increasing | 0.2 | 0.12 | 0.04 | 0 | yes | - | yes | pos | 3.093245e-03 | + |
| R4_0001010101010101 | increasing | 0.2 | 0.12 | 0.1 | 0 | yes | - | yes | pos | 6.222344e-03 | + |
| R4_0001010101010101 | increasing | 0.2 | 0.12 | 0.16 | 0 | yes | - | yes | pos | 7.760836e-03 | + |
| R4_0001010101010101 | increasing | 0.2 | 0.12 | 0.22 | 0 | yes | - | yes | pos | 7.992818e-03 | + |
| R4_0001010101010101 | increasing | 0.2 | 0.12 | 0.28 | 0 | yes | - | yes | pos | 7.212660e-03 | + |
| R4_0001010101010101 | increasing | 0.2 | 0.12 | 0.34 | 0 | yes | - | yes | pos | 5.704711e-03 | + |
| R4_0001010101010101 | increasing | 0.2 | 0.12 | 0.4 | 0 | yes | - | yes | pos | 3.729474e-03 | + |
| R4_0001010101010101 | increasing | 0.33 | 0.36 | 0.04 | 0 | yes | - | yes | pos | 1.637387e-03 | + |
| R4_0001010101010101 | increasing | 0.33 | 0.36 | 0.1 | 0 | yes | - | yes | pos | 3.280384e-03 | + |
| R4_0001010101010101 | increasing | 0.33 | 0.36 | 0.16 | 0 | yes | - | yes | pos | 4.081429e-03 | + |
| R4_0001010101010101 | increasing | 0.33 | 0.36 | 0.22 | 0 | yes | - | yes | pos | 4.199004e-03 | + |
| R4_0001010101010101 | increasing | 0.33 | 0.36 | 0.28 | 0 | yes | - | yes | pos | 3.790017e-03 | + |
| R4_0001010101010101 | increasing | 0.33 | 0.36 | 0.34 | 0 | yes | - | yes | pos | 3.001977e-03 | + |
| R4_0001010101010101 | increasing | 0.33 | 0.36 | 0.4 | 0 | yes | - | yes | pos | 1.967732e-03 | + |
| R4_0001010101010101 | increasing | 0.02 | 0.46 | 0.04 | 0 | yes | - | yes | pos | 3.124062e-03 | + |
| R4_0001010101010101 | increasing | 0.02 | 0.46 | 0.1 | 0 | yes | - | yes | pos | 6.309621e-03 | + |
| R4_0001010101010101 | increasing | 0.02 | 0.46 | 0.16 | 0 | yes | - | yes | pos | 7.890380e-03 | + |
| R4_0001010101010101 | increasing | 0.02 | 0.46 | 0.22 | 0 | yes | - | yes | pos | 8.137498e-03 | + |
| R4_0001010101010101 | increasing | 0.02 | 0.46 | 0.28 | 0 | yes | - | yes | pos | 7.344526e-03 | + |
| R4_0001010101010101 | increasing | 0.02 | 0.46 | 0.34 | 0 | yes | - | yes | pos | 5.802665e-03 | + |
| R4_0001010101010101 | increasing | 0.02 | 0.46 | 0.4 | 0 | yes | - | yes | pos | 3.783954e-03 | + |
| R4_1110100010000000 | decreasing | 0.05 | 0.3 | 0.04 | 1 | yes | - | yes | pos | 2.490752e-04 | + |
| R4_1110100010000000 | decreasing | 0.05 | 0.3 | 0.1 | 1 | yes | - | yes | pos | 1.274344e-03 | + |
| R4_1110100010000000 | decreasing | 0.05 | 0.3 | 0.16 | 1 | yes | - | yes | pos | 2.602307e-03 | + |
| R4_1110100010000000 | decreasing | 0.05 | 0.3 | 0.22 | 1 | yes | - | yes | pos | 3.781666e-03 | + |
| R4_1110100010000000 | decreasing | 0.05 | 0.3 | 0.28 | 1 | yes | - | yes | pos | 4.458118e-03 | + |
| R4_1110100010000000 | decreasing | 0.05 | 0.3 | 0.34 | 1 | yes | - | yes | pos | 4.385124e-03 | + |
| R4_1110100010000000 | decreasing | 0.05 | 0.3 | 0.4 | 1 | yes | - | yes | pos | 3.437574e-03 | + |
| R4_1110100010000000 | decreasing | 0.2 | 0.12 | 0.04 | 1 | yes | - | yes | pos | 1.873119e-04 | + |
| R4_1110100010000000 | decreasing | 0.2 | 0.12 | 0.1 | 1 | yes | - | yes | pos | 9.575095e-04 | + |
| R4_1110100010000000 | decreasing | 0.2 | 0.12 | 0.16 | 1 | yes | - | yes | pos | 1.953015e-03 | + |
| R4_1110100010000000 | decreasing | 0.2 | 0.12 | 0.22 | 1 | yes | - | yes | pos | 2.834848e-03 | + |
| R4_1110100010000000 | decreasing | 0.2 | 0.12 | 0.28 | 1 | yes | - | yes | pos | 3.339047e-03 | + |
| R4_1110100010000000 | decreasing | 0.2 | 0.12 | 0.34 | 1 | yes | - | yes | pos | 3.283332e-03 | + |
| R4_1110100010000000 | decreasing | 0.2 | 0.12 | 0.4 | 1 | yes | - | yes | pos | 2.575241e-03 | + |
| R4_1110100010000000 | decreasing | 0.33 | 0.36 | 0.04 | 1 | yes | - | yes | pos | 1.048368e-04 | + |
| R4_1110100010000000 | decreasing | 0.33 | 0.36 | 0.1 | 1 | yes | - | yes | pos | 5.353385e-04 | + |
| R4_1110100010000000 | decreasing | 0.33 | 0.36 | 0.16 | 1 | yes | - | yes | pos | 1.090374e-03 | + |
| R4_1110100010000000 | decreasing | 0.33 | 0.36 | 0.22 | 1 | yes | - | yes | pos | 1.580564e-03 | + |
| R4_1110100010000000 | decreasing | 0.33 | 0.36 | 0.28 | 1 | yes | - | yes | pos | 1.859912e-03 | + |
| R4_1110100010000000 | decreasing | 0.33 | 0.36 | 0.34 | 1 | yes | - | yes | pos | 1.828433e-03 | + |
| R4_1110100010000000 | decreasing | 0.33 | 0.36 | 0.4 | 1 | yes | - | yes | pos | 1.435215e-03 | + |
| R4_1110100010000000 | decreasing | 0.02 | 0.46 | 0.04 | 1 | yes | - | yes | pos | 1.769383e-04 | + |
| R4_1110100010000000 | decreasing | 0.02 | 0.46 | 0.1 | 1 | yes | - | yes | pos | 9.053986e-04 | + |
| R4_1110100010000000 | decreasing | 0.02 | 0.46 | 0.16 | 1 | yes | - | yes | pos | 1.849250e-03 | + |
| R4_1110100010000000 | decreasing | 0.02 | 0.46 | 0.22 | 1 | yes | - | yes | pos | 2.687844e-03 | + |
| R4_1110100010000000 | decreasing | 0.02 | 0.46 | 0.28 | 1 | yes | - | yes | pos | 3.169110e-03 | + |
| R4_1110100010000000 | decreasing | 0.02 | 0.46 | 0.34 | 1 | yes | - | yes | pos | 3.117419e-03 | + |
| R4_1110100010000000 | decreasing | 0.02 | 0.46 | 0.4 | 1 | yes | - | yes | pos | 2.443607e-03 | + |
| R4_0100000000000000 | mixed | 0.05 | 0.3 | 0.04 | 0 | yes | 1 2 3 12 13 23 123 | no | neg | -9.335600e-03 | - |
| R4_0100000000000000 | mixed | 0.05 | 0.3 | 0.1 | 0 | yes | 1 2 3 12 13 23 123 0123 | no | neg | -1.827379e-02 | - |
| R4_0100000000000000 | mixed | 0.05 | 0.3 | 0.16 | 0 | yes | 1 2 3 12 13 23 123 0123 | no | neg | -2.246523e-02 | - |
| R4_0100000000000000 | mixed | 0.05 | 0.3 | 0.22 | 0 | yes | 1 2 3 12 13 23 012 013 023 123 0123 | no | neg | -2.305427e-02 | - |
| R4_0100000000000000 | mixed | 0.05 | 0.3 | 0.28 | 0 | yes | 1 2 3 12 13 23 012 013 023 123 0123 | no | neg | -2.091440e-02 | - |
| R4_0100000000000000 | mixed | 0.05 | 0.3 | 0.34 | 0 | yes | 1 2 3 12 13 23 012 013 023 123 0123 | no | neg | -1.674543e-02 | - |
| R4_0100000000000000 | mixed | 0.05 | 0.3 | 0.4 | 0 | yes | 1 2 3 12 13 23 012 013 023 123 0123 | no | neg | -1.113986e-02 | - |
| R4_0100000000000000 | mixed | 0.2 | 0.12 | 0.04 | 0 | yes | 1 2 3 12 13 23 123 | no | neg | -1.559351e-02 | - |
| R4_0100000000000000 | mixed | 0.2 | 0.12 | 0.1 | 0 | yes | 1 2 3 12 13 23 123 0123 | no | neg | -3.062596e-02 | - |
| R4_0100000000000000 | mixed | 0.2 | 0.12 | 0.16 | 0 | yes | 1 2 3 12 13 23 123 0123 | no | neg | -3.771776e-02 | - |
| R4_0100000000000000 | mixed | 0.2 | 0.12 | 0.22 | 0 | yes | 1 2 3 12 13 23 012 013 023 123 0123 | no | neg | -3.872080e-02 | - |
| R4_0100000000000000 | mixed | 0.2 | 0.12 | 0.28 | 0 | yes | 1 2 3 12 13 23 012 013 023 123 0123 | no | neg | -3.509920e-02 | - |
| R4_0100000000000000 | mixed | 0.2 | 0.12 | 0.34 | 0 | yes | 1 2 3 12 13 23 012 013 023 123 0123 | no | neg | -2.805722e-02 | - |
| R4_0100000000000000 | mixed | 0.2 | 0.12 | 0.4 | 0 | yes | 1 2 3 12 13 23 012 013 023 123 0123 | no | neg | -1.862493e-02 | - |
| R4_0100000000000000 | mixed | 0.33 | 0.36 | 0.04 | 0 | yes | 1 2 3 12 13 23 123 | no | neg | -2.481465e-03 | - |
| R4_0100000000000000 | mixed | 0.33 | 0.36 | 0.1 | 0 | yes | 1 2 3 12 13 23 123 0123 | no | neg | -4.893153e-03 | - |
| R4_0100000000000000 | mixed | 0.33 | 0.36 | 0.16 | 0 | yes | 1 2 3 12 13 23 123 0123 | no | neg | -6.038680e-03 | - |
| R4_0100000000000000 | mixed | 0.33 | 0.36 | 0.22 | 0 | yes | 1 2 3 12 13 23 012 013 023 123 0123 | no | neg | -6.201684e-03 | - |
| R4_0100000000000000 | mixed | 0.33 | 0.36 | 0.28 | 0 | yes | 1 2 3 12 13 23 012 013 023 123 0123 | no | neg | -5.616315e-03 | - |
| R4_0100000000000000 | mixed | 0.33 | 0.36 | 0.34 | 0 | yes | 1 2 3 12 13 23 012 013 023 123 0123 | no | neg | -4.480913e-03 | - |
| R4_0100000000000000 | mixed | 0.33 | 0.36 | 0.4 | 0 | yes | 1 2 3 12 13 23 012 013 023 123 0123 | no | neg | -2.966970e-03 | - |
| R4_0100000000000000 | mixed | 0.02 | 0.46 | 0.04 | 0 | yes | 1 2 3 12 13 23 123 | no | neg | -3.524776e-03 | - |
| R4_0100000000000000 | mixed | 0.02 | 0.46 | 0.1 | 0 | yes | 1 2 3 12 13 23 123 0123 | no | neg | -6.895655e-03 | - |
| R4_0100000000000000 | mixed | 0.02 | 0.46 | 0.16 | 0 | yes | 1 2 3 12 13 23 123 0123 | no | neg | -8.474759e-03 | - |
| R4_0100000000000000 | mixed | 0.02 | 0.46 | 0.22 | 0 | yes | 1 2 3 12 13 23 012 013 023 123 0123 | no | neg | -8.696418e-03 | - |
| R4_0100000000000000 | mixed | 0.02 | 0.46 | 0.28 | 0 | yes | 1 2 3 12 13 23 012 013 023 123 0123 | no | neg | -7.890247e-03 | - |
| R4_0100000000000000 | mixed | 0.02 | 0.46 | 0.34 | 0 | yes | 1 2 3 12 13 23 012 013 023 123 0123 | no | neg | -6.319149e-03 | - |
| R4_0100000000000000 | mixed | 0.02 | 0.46 | 0.4 | 0 | yes | 1 2 3 12 13 23 012 013 023 123 0123 | no | neg | -4.205306e-03 | - |
| R4_1000000000000001 | non-unate | 0.05 | 0.3 | 0.04 | 1 | yes | - | yes | pos | 1.535160e-03 | + |
| R4_1000000000000001 | non-unate | 0.05 | 0.3 | 0.1 | 1 | yes | - | yes | pos | 2.737681e-03 | + |
| R4_1000000000000001 | non-unate | 0.05 | 0.3 | 0.16 | 1 | yes | - | yes | pos | 2.957973e-03 | + |
| R4_1000000000000001 | non-unate | 0.05 | 0.3 | 0.22 | 1 | yes | - | yes | pos | 2.556792e-03 | + |
| R4_1000000000000001 | non-unate | 0.05 | 0.3 | 0.28 | 1 | yes | - | yes | pos | 1.847799e-03 | + |
| R4_1000000000000001 | non-unate | 0.05 | 0.3 | 0.34 | 0 | yes | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no | neg | -2.329929e-02 | - |
| R4_1000000000000001 | non-unate | 0.05 | 0.3 | 0.4 | 0 | yes | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no | neg | -9.260455e-03 | - |
| R4_1000000000000001 | non-unate | 0.2 | 0.12 | 0.04 | 1 | yes | - | yes | pos | 1.219721e-03 | + |
| R4_1000000000000001 | non-unate | 0.2 | 0.12 | 0.1 | 1 | yes | - | yes | pos | 2.172211e-03 | + |
| R4_1000000000000001 | non-unate | 0.2 | 0.12 | 0.16 | 1 | yes | - | yes | pos | 2.346167e-03 | + |
| R4_1000000000000001 | non-unate | 0.2 | 0.12 | 0.22 | 1 | yes | - | yes | pos | 2.028647e-03 | + |
| R4_1000000000000001 | non-unate | 0.2 | 0.12 | 0.28 | 1 | yes | - | yes | pos | 1.467203e-03 | + |
| R4_1000000000000001 | non-unate | 0.2 | 0.12 | 0.34 | 0 | yes | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no | neg | -3.920802e-02 | - |
| R4_1000000000000001 | non-unate | 0.2 | 0.12 | 0.4 | 0 | yes | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no | neg | -1.547946e-02 | - |
| R4_1000000000000001 | non-unate | 0.33 | 0.36 | 0.04 | 1 | yes | - | yes | pos | 7.247012e-04 | + |
| R4_1000000000000001 | non-unate | 0.33 | 0.36 | 0.1 | 1 | yes | - | yes | pos | 1.288530e-03 | + |
| R4_1000000000000001 | non-unate | 0.33 | 0.36 | 0.16 | 1 | yes | - | yes | pos | 1.391173e-03 | + |
| R4_1000000000000001 | non-unate | 0.33 | 0.36 | 0.22 | 1 | yes | - | yes | pos | 1.203428e-03 | + |
| R4_1000000000000001 | non-unate | 0.33 | 0.36 | 0.28 | 1 | yes | - | yes | pos | 8.711662e-04 | + |
| R4_1000000000000001 | non-unate | 0.33 | 0.36 | 0.34 | 0 | yes | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no | neg | -6.290131e-03 | - |
| R4_1000000000000001 | non-unate | 0.33 | 0.36 | 0.4 | 0 | yes | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no | neg | -2.464863e-03 | - |
| R4_1000000000000001 | non-unate | 0.02 | 0.46 | 0.04 | 1 | yes | - | yes | pos | 1.080134e-03 | + |
| R4_1000000000000001 | non-unate | 0.02 | 0.46 | 0.1 | 1 | yes | - | yes | pos | 1.926654e-03 | + |
| R4_1000000000000001 | non-unate | 0.02 | 0.46 | 0.16 | 1 | yes | - | yes | pos | 2.081813e-03 | + |
| R4_1000000000000001 | non-unate | 0.02 | 0.46 | 0.22 | 1 | yes | - | yes | pos | 1.799367e-03 | + |
| R4_1000000000000001 | non-unate | 0.02 | 0.46 | 0.28 | 1 | yes | - | yes | pos | 1.300248e-03 | + |
| R4_1000000000000001 | non-unate | 0.02 | 0.46 | 0.34 | 1 | yes | - | yes | pos | 7.623055e-04 | + |
| R4_1000000000000001 | non-unate | 0.02 | 0.46 | 0.4 | 0 | yes | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no | neg | -3.495907e-03 | - |
| R4_0110100010000000 | non-unate | 0.05 | 0.3 | 0.04 | 0 | yes | - | yes | pos | 2.265563e-04 | + |
| R4_0110100010000000 | non-unate | 0.05 | 0.3 | 0.1 | 0 | yes | 0123 | no | neg | -1.262810e-02 | - |
| R4_0110100010000000 | non-unate | 0.05 | 0.3 | 0.16 | 1 | yes | 0 1 2 3 01 02 03 12 13 23 | no | neg | -2.455951e-02 | - |
| R4_0110100010000000 | non-unate | 0.05 | 0.3 | 0.22 | 1 | yes | 0 1 2 3 | no | neg | -6.239083e-03 | - |
| R4_0110100010000000 | non-unate | 0.05 | 0.3 | 0.28 | 1 | yes | - | yes | pos | 3.569770e-03 | + |
| R4_0110100010000000 | non-unate | 0.05 | 0.3 | 0.34 | 1 | yes | - | yes | pos | 3.337992e-03 | + |
| R4_0110100010000000 | non-unate | 0.05 | 0.3 | 0.4 | 0 | yes | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no | neg | -2.796058e-02 | - |
| R4_0110100010000000 | non-unate | 0.2 | 0.12 | 0.04 | 0 | yes | - | yes | pos | 1.740521e-04 | + |
| R4_0110100010000000 | non-unate | 0.2 | 0.12 | 0.1 | 0 | yes | 0123 | no | neg | -2.117480e-02 | - |
| R4_0110100010000000 | non-unate | 0.2 | 0.12 | 0.16 | 1 | yes | 0 1 2 3 01 02 03 12 13 23 | no | neg | -4.231757e-02 | - |
| R4_0110100010000000 | non-unate | 0.2 | 0.12 | 0.22 | 1 | yes | 0 1 2 3 | no | neg | -1.046983e-02 | - |
| R4_0110100010000000 | non-unate | 0.2 | 0.12 | 0.28 | 1 | yes | - | yes | pos | 2.733019e-03 | + |
| R4_0110100010000000 | non-unate | 0.2 | 0.12 | 0.34 | 1 | yes | - | yes | pos | 2.555506e-03 | + |
| R4_0110100010000000 | non-unate | 0.2 | 0.12 | 0.4 | 0 | yes | 0 1 2 3 01 02 03 12 13 23 012 013 023 123 0123 | no | neg | -4.736949e-02 | - |
| R4_0110100010000000 | non-unate | 0.33 | 0.36 | 0.04 | 0 | yes | - | yes | pos | 9.962468e-05 | + |
| R4_0110100010000000 | non-unate | 0.33 | 0.36 | 0.1 | 0 | yes | 0123 | no | neg | -3.381748e-03 | - |
| R4_0110100010000000 | non-unate | 0.33 | 0.36 | 0.16 | 1 | yes | 0 1 2 3 01 02 03 12 13 23 | no | neg | -6.889336e-03 | - |
| R4_0110100010000000 | non-unate | 0.33 | 0.36 | 0.22 | 1 | yes | 0 1 2 3 | no | neg | -1.670027e-03 | - |
| R4_0110100010000000 | non-unate | 0.33 | 0.36 | 0.28 | 1 | yes | - | yes | pos | 1.131856e-03 | + |
| R4_0110100010000000 | non-unate | 0.33 | 0.36 | 0.34 | 1 | yes | - | yes | pos | 1.456849e-03 | + |
| R4_0110100010000000 | non-unate | 0.33 | 0.36 | 0.4 | 1 | yes | - | yes | pos | 1.073691e-03 | + |
| R4_0110100010000000 | non-unate | 0.02 | 0.46 | 0.04 | 0 | yes | - | yes | pos | 1.603314e-04 | + |
| R4_0110100010000000 | non-unate | 0.02 | 0.46 | 0.1 | 0 | yes | 0123 | no | neg | -4.764436e-03 | - |
| R4_0110100010000000 | non-unate | 0.02 | 0.46 | 0.16 | 1 | yes | 0 1 2 3 01 02 03 12 13 23 | no | neg | -9.209465e-03 | - |
| R4_0110100010000000 | non-unate | 0.02 | 0.46 | 0.22 | 1 | yes | 0 1 2 3 | no | neg | -2.352969e-03 | - |
| R4_0110100010000000 | non-unate | 0.02 | 0.46 | 0.28 | 1 | yes | - | yes | pos | 1.637385e-03 | + |
| R4_0110100010000000 | non-unate | 0.02 | 0.46 | 0.34 | 1 | yes | - | yes | pos | 2.363646e-03 | + |
| R4_0110100010000000 | non-unate | 0.02 | 0.46 | 0.4 | 1 | yes | - | yes | pos | 1.738983e-03 | + |
| R5_00000000000000010000000100010111 | increasing | 0.05 | 0.3 | 0.06 | 0 | yes | - | yes | pos | 1.829830e-05 | + |
| R5_00000000000000010000000100010111 | increasing | 0.05 | 0.3 | 0.16 | 0 | yes | - | yes | pos | 2.400977e-04 | + |
| R5_00000000000000010000000100010111 | increasing | 0.05 | 0.3 | 0.26 | 0 | yes | - | yes | pos | 6.431207e-04 | + |
| R5_00000000000000010000000100010111 | increasing | 0.05 | 0.3 | 0.36 | 0 | yes | - | yes | pos | 8.633574e-04 | + |
| R5_00000000000000010000000100010111 | increasing | 0.2 | 0.12 | 0.06 | 0 | yes | - | yes | pos | 1.406161e-05 | + |
| R5_00000000000000010000000100010111 | increasing | 0.2 | 0.12 | 0.16 | 0 | yes | - | yes | pos | 1.844275e-04 | + |
| R5_00000000000000010000000100010111 | increasing | 0.2 | 0.12 | 0.26 | 0 | yes | - | yes | pos | 4.936001e-04 | + |
| R5_00000000000000010000000100010111 | increasing | 0.2 | 0.12 | 0.36 | 0 | yes | - | yes | pos | 6.622546e-04 | + |
| R5_00000000000000010000000100010111 | increasing | 0.02 | 0.46 | 0.06 | 0 | yes | - | yes | pos | 1.334872e-05 | + |
| R5_00000000000000010000000100010111 | increasing | 0.02 | 0.46 | 0.16 | 0 | yes | - | yes | pos | 1.751651e-04 | + |
| R5_00000000000000010000000100010111 | increasing | 0.02 | 0.46 | 0.26 | 0 | yes | - | yes | pos | 4.692566e-04 | + |
| R5_00000000000000010000000100010111 | increasing | 0.02 | 0.46 | 0.36 | 0 | yes | - | yes | pos | 6.300149e-04 | + |
| R5_00000000000000000000000000010101 | increasing | 0.05 | 0.3 | 0.06 | 0 | yes | - | yes | pos | 6.324121e-06 | + |
| R5_00000000000000000000000000010101 | increasing | 0.05 | 0.3 | 0.16 | 0 | yes | - | yes | pos | 8.630409e-05 | + |
| R5_00000000000000000000000000010101 | increasing | 0.05 | 0.3 | 0.26 | 0 | yes | - | yes | pos | 2.422939e-04 | + |
| R5_00000000000000000000000000010101 | increasing | 0.05 | 0.3 | 0.36 | 0 | yes | - | yes | pos | 3.453195e-04 | + |
| R5_00000000000000000000000000010101 | increasing | 0.2 | 0.12 | 0.06 | 0 | yes | - | yes | pos | 4.977595e-06 | + |
| R5_00000000000000000000000000010101 | increasing | 0.2 | 0.12 | 0.16 | 0 | yes | - | yes | pos | 6.791667e-05 | + |
| R5_00000000000000000000000000010101 | increasing | 0.2 | 0.12 | 0.26 | 0 | yes | - | yes | pos | 1.906074e-04 | + |
| R5_00000000000000000000000000010101 | increasing | 0.2 | 0.12 | 0.36 | 0 | yes | - | yes | pos | 2.715876e-04 | + |
| R5_00000000000000000000000000010101 | increasing | 0.02 | 0.46 | 0.06 | 0 | yes | - | yes | pos | 4.594808e-06 | + |
| R5_00000000000000000000000000010101 | increasing | 0.02 | 0.46 | 0.16 | 0 | yes | - | yes | pos | 6.270624e-05 | + |
| R5_00000000000000000000000000010101 | increasing | 0.02 | 0.46 | 0.26 | 0 | yes | - | yes | pos | 1.760541e-04 | + |
| R5_00000000000000000000000000010101 | increasing | 0.02 | 0.46 | 0.36 | 0 | yes | - | yes | pos | 2.509243e-04 | + |
| R5_10000000000000000000000000000000 | decreasing | 0.05 | 0.3 | 0.06 | 1 | yes | - | yes | pos | 2.474114e-07 | + |
| R5_10000000000000000000000000000000 | decreasing | 0.05 | 0.3 | 0.16 | 1 | yes | - | yes | pos | 9.668643e-06 | + |
| R5_10000000000000000000000000000000 | decreasing | 0.05 | 0.3 | 0.26 | 1 | yes | - | yes | pos | 4.760926e-05 | + |
| R5_10000000000000000000000000000000 | decreasing | 0.05 | 0.3 | 0.36 | 0 | yes | 0 1 2 3 4 01 02 03 04 12 13 14 23 24 34 012 013 014 023 024 034 123 124 134 234 0123 0124 0134 0234 1234 01234 | no | neg | -1.597912e-02 | - |
| R5_10000000000000000000000000000000 | decreasing | 0.2 | 0.12 | 0.06 | 1 | yes | - | yes | pos | 1.974349e-07 | + |
| R5_10000000000000000000000000000000 | decreasing | 0.2 | 0.12 | 0.16 | 1 | yes | - | yes | pos | 7.715436e-06 | + |
| R5_10000000000000000000000000000000 | decreasing | 0.2 | 0.12 | 0.26 | 1 | yes | - | yes | pos | 3.798821e-05 | + |
| R5_10000000000000000000000000000000 | decreasing | 0.2 | 0.12 | 0.36 | 0 | yes | 0 1 2 3 4 01 02 03 04 12 13 14 23 24 34 012 013 014 023 024 034 123 124 134 234 0123 0124 0134 0234 1234 01234 | no | neg | -3.373764e-02 | - |
| R5_10000000000000000000000000000000 | decreasing | 0.02 | 0.46 | 0.06 | 1 | yes | - | yes | pos | 1.793472e-07 | + |
| R5_10000000000000000000000000000000 | decreasing | 0.02 | 0.46 | 0.16 | 1 | yes | - | yes | pos | 7.008773e-06 | + |
| R5_10000000000000000000000000000000 | decreasing | 0.02 | 0.46 | 0.26 | 1 | yes | - | yes | pos | 3.451231e-05 | + |
| R5_10000000000000000000000000000000 | decreasing | 0.02 | 0.46 | 0.36 | 0 | yes | 0 1 2 3 4 01 02 03 04 12 13 14 23 24 34 012 013 014 023 024 034 123 124 134 234 0123 0124 0134 0234 1234 01234 | no | neg | -4.649858e-03 | - |
| R5_00000000000000000000010000000000 | mixed | 0.05 | 0.3 | 0.06 | 0 | yes | 1 3 13 | no | neg | -1.949500e-05 | - |
| R5_00000000000000000000010000000000 | mixed | 0.05 | 0.3 | 0.16 | 0 | yes | 1 3 13 | no | neg | -2.551433e-04 | - |
| R5_00000000000000000000010000000000 | mixed | 0.05 | 0.3 | 0.26 | 0 | yes | 1 3 13 013 123 134 | no | neg | -1.138614e-03 | - |
| R5_00000000000000000000010000000000 | mixed | 0.05 | 0.3 | 0.36 | 0 | yes | 1 3 13 013 123 134 | no | neg | -1.619169e-03 | - |
| R5_00000000000000000000010000000000 | mixed | 0.2 | 0.12 | 0.06 | 0 | yes | 1 3 13 | no | neg | -4.080928e-05 | - |
| R5_00000000000000000000010000000000 | mixed | 0.2 | 0.12 | 0.16 | 0 | yes | 1 3 13 | no | neg | -5.341539e-04 | - |
| R5_00000000000000000000010000000000 | mixed | 0.2 | 0.12 | 0.26 | 0 | yes | 1 3 13 013 123 134 | no | neg | -2.384709e-03 | - |
| R5_00000000000000000000010000000000 | mixed | 0.2 | 0.12 | 0.36 | 0 | yes | 1 3 13 013 123 134 | no | neg | -3.391971e-03 | - |
| R5_00000000000000000000010000000000 | mixed | 0.02 | 0.46 | 0.06 | 0 | yes | 1 3 13 | no | neg | -5.681066e-06 | - |
| R5_00000000000000000000010000000000 | mixed | 0.02 | 0.46 | 0.16 | 0 | yes | 1 3 13 | no | neg | -7.435040e-05 | - |
| R5_00000000000000000000010000000000 | mixed | 0.02 | 0.46 | 0.26 | 0 | yes | 1 3 13 013 123 134 | no | neg | -3.317773e-04 | - |
| R5_00000000000000000000010000000000 | mixed | 0.02 | 0.46 | 0.36 | 0 | yes | 1 3 13 013 123 134 | no | neg | -4.717868e-04 | - |
| R5_11101000100000001000000000000000 | decreasing | 0.05 | 0.3 | 0.06 | 1 | yes | - | yes | pos | 1.829830e-05 | + |
| R5_11101000100000001000000000000000 | decreasing | 0.05 | 0.3 | 0.16 | 1 | yes | - | yes | pos | 2.400977e-04 | + |
| R5_11101000100000001000000000000000 | decreasing | 0.05 | 0.3 | 0.26 | 1 | yes | - | yes | pos | 6.431207e-04 | + |
| R5_11101000100000001000000000000000 | decreasing | 0.05 | 0.3 | 0.36 | 1 | yes | - | yes | pos | 8.633574e-04 | + |
| R5_11101000100000001000000000000000 | decreasing | 0.2 | 0.12 | 0.06 | 1 | yes | - | yes | pos | 1.406161e-05 | + |
| R5_11101000100000001000000000000000 | decreasing | 0.2 | 0.12 | 0.16 | 1 | yes | - | yes | pos | 1.844275e-04 | + |
| R5_11101000100000001000000000000000 | decreasing | 0.2 | 0.12 | 0.26 | 1 | yes | - | yes | pos | 4.936001e-04 | + |
| R5_11101000100000001000000000000000 | decreasing | 0.2 | 0.12 | 0.36 | 1 | yes | - | yes | pos | 6.622546e-04 | + |
| R5_11101000100000001000000000000000 | decreasing | 0.02 | 0.46 | 0.06 | 1 | yes | - | yes | pos | 1.334872e-05 | + |
| R5_11101000100000001000000000000000 | decreasing | 0.02 | 0.46 | 0.16 | 1 | yes | - | yes | pos | 1.751651e-04 | + |
| R5_11101000100000001000000000000000 | decreasing | 0.02 | 0.46 | 0.26 | 1 | yes | - | yes | pos | 4.692566e-04 | + |
| R5_11101000100000001000000000000000 | decreasing | 0.02 | 0.46 | 0.36 | 1 | yes | - | yes | pos | 6.300149e-04 | + |
