# Exact Φ-Structure Anatomy of Oracy, Literacy, and Algorithmacy ($n = 3$, $\epsilon = 0.05$, `IIT_4_0_2026`)

This study decomposes the internal anatomy of the cause–effect structure (Φ-structure) of the canonical triads. Every state is weighted by the exact stationary distribution $\pi$.

## Part A: 8 canonical triads
`oracy_ring`, `literacy_moderator`, `AND`, `OR`, `MAJ`, `XOR`, `W_AND_NOT_C`, `NAND`, with node order (W, S, C) as in Waves 106 and 111.

## Part B: literacy → algorithmacy dial
$\alpha \in \{0, 0.25, 0.5, 0.75, 1\}$ for `AND`, `XOR`, `W_AND_NOT_C`. The TPM is interpolated as $(1-\alpha)\,\text{TPM}_{\text{literacy}} + \alpha\,\text{TPM}_{\text{gate}}$, following the Wave 91A convention. The connectivity matrix is the minimal matrix inferred from TPM dependencies.

## Anatomy measures
- **Φ budget:** distinction $\sum\varphi_d$, degree-1 self-relations, and relations of degree $\geq 2$ ($\sum\varphi_r$). Also the shares of each in $\mathbb{E}_\pi[\Phi]$.
- **Mechanism-order spectrum:** count and $\varphi_d$ mass of order $k = 1, 2, 3$ distinctions.
- **Mediator anchoring:** share of $|D|$ and of $\sum\varphi_d$ whose mechanism contains $S$, versus pure-human mechanisms $\{W\}$, $\{C\}$, $\{W,C\}$.
- **Relation-degree spectrum:** count and $\varphi_r$ mass of degree 2, degree 3, and degree $\geq 4$ relations.

## Accounting note
In PyPhi 2.0 (`929093f0`), `big_phi = ces.sum_phi_distinctions + ces.sum_phi_relations`, and `sum_phi_relations` **includes degree-1 self-relations**. The literal identity `big_phi == sum_phi_d + sum_phi_r(degree ≥ 2)` therefore fails whenever self-relations exist. The identity holds exactly (max error 0.0 over 184 states) once self-relations are counted as a separate budget term. PyPhi's documentation treats self-relations as part of the relation set, so this is a convention difference, not a bug.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
