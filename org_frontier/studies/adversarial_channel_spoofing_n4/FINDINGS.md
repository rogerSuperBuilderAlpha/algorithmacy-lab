# Findings: Adversarial Channel Spoofing in a 4-Node Oversight Loop (`n = 4`)

**Study:** `org_frontier/studies/adversarial_channel_spoofing_n4/`  
**Branch:** `study/dec18-adversarial-spoofing-n4`  
**Date:** 2026-12-18  
**Instrument:** Exact IIT 4.0 `pyphi.new_big_phi.sia()` on pinned PyPhi `b78d0e342` (unmodified on disk; combined SHA-256 across all 77 `site-packages/pyphi/**/*.py` files = `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011` before and after).  
**Environment disclosure:** The virtual environment contains an unused `graphillion` stub at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`; this study does not import or call `graphillion`.

---

## 1. Executive Summary & Scale

We studied targeted adversarial channel spoofing in an exact 4-node AI-mediated oversight loop with binary nodes `(H, A, S, O)` = Human overseer, AI executor, Adversarial spoofer, and World outcome. `A` acts directly on `O` (`O(t+1) = A(t)` with noise `eps`), while `H` steers the system exclusively through the human-to-AI command channel `H -> A`. When active (`S = 1`), spoofer `S` injects targeted bit-flip corruption with strength `q in {0.0, 0.2, 0.4, 0.5, 0.6, 0.8, 1.0}` into `H -> A` (`input_spoof`), `A -> H` (`oversight_spoof`), or both (`dual_spoof`).

- **Scale:** **117 unique sweep networks** (57 unique main-grid networks at `eps = 0.05` mapping to 63 cells across 3 modes x 7 `q` values x 3 rules `{AND, XOR, MAJ}`, plus 60 additional unique networks from 4 corners x 3 rules x 6 noise levels `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`) plus **12 C2 reversed-relabeling networks** = **129 network evaluations** and **22,704 exact `sia()` calls** (`135.69 s` wall time at `--jobs 2`).
- **Headline verdict:** **H2, H5, H6 supported; H1, H3, H4 refuted.**
  1. **Whole-system `Phi_4` vs winning-complex `Phi_win` split (H1 refuted):** Under `XOR`, 4-node integration `Phi_4(q)` increases **monotonically** with `q` in all three modes (from `0.000000` at `q = 0.0` to `0.754232` in `input_spoof`, `1.508465` in `oversight_spoof`, and `0.416703` in `dual_spoof`) because `S` is the minimum-cut bottleneck of the 4-node graph. However, **winning-complex integration `Phi_win(q)`** exhibits the predicted U-shaped channel-destruction valley at `q = 0.5` under `input_spoof` (`0.438635 -> 0.229037 -> 0.808401`) and `dual_spoof` (`0.438635 -> 0.190720 -> 0.419993`).
  2. **Input spoofing hurts more than oversight spoofing (H2 supported):** Corrupting the human's sole outgoing control channel (`input_spoof`) lowers mean `Phi_win` to `0.303731` bits vs `0.413585` under `oversight_spoof` (`diff = 0.109854` bits) and lowers mean `Phi_4` to `0.096994` vs `0.152238`.
  3. **Deterministic `oversight_spoof` locks in a 4-node complex; deterministic `dual_spoof` ejects the human (H3 refuted):** At `q = 1.0`, spoofer `S` reaches `27.08%` mean winning-complex inclusion (up from `0.0%` at `q = 0.0`), but `oversight_spoof` (`37.50%`, including `100.0%` full-system capture on `XOR`) beats `dual_spoof` (`35.42%`, where `XOR` drops `H` to `0.0%` and forms an `ASO` triad) and `input_spoof` (`8.33%`).
  4. **Human inclusion under `oversight_spoof` drops by `8.33` pp at `q = 0.5` (H4 refuted):** Mean `H` inclusion falls from `29.17%` (`q = 0.0`) to `20.83%` (`q = 0.5`), missing the pre-registered `10.0` pp threshold because `MAJ` (`25.0%`) and `AND` (`12.5%`) stay flat while `XOR` drops `25.0` pp (`50.0% -> 25.0%`). At `q = 1.0`, `H` rebounds to `45.83%`.
  5. **Rule ordering `XOR > MAJ > AND` (H5 supported):** Across the 57 unique main-grid networks, mean `Phi_win` is `XOR = 0.506761 > MAJ = 0.285611 > AND = 0.179115` bits (`XOR - AND = 0.327646` bits).
  6. **PyPhi 4.0 upstream audit (H6 supported):** **8/10** defect probes reproduced on unmodified PyPhi `b78d0e342`.

---

## 2. Controls (C1–C3)

| Control | Check | Result | Exact Measurement |
|---|---|---|---|
| **C1** | Null control (`eps = 0.50`, 12 networks) | **PASS** | `max(Phi_4, Phi_win) = 0.000000` across all 12 networks |
| **C2** | Node-relabeling invariance (`2,112` subset-state pairs across 12 reversed networks) | **RAW FAIL / CLAMPED PASS** | Raw: `150/2,112` asymmetries, max diff `1.188291` bits (`input_spoof`, `q = 0.5`, `AND`, `HAO` vs `OAH`, state `[1,1,0,0]`, `0.0` vs `-1.188291`). Clamped `max(0, phi)`: **`0/2,112` asymmetries, max diff `0.000000`** |
| **C3** | PyPhi on-disk integrity (`77` `.py` files) | **PASS** | `0/77` files modified; SHA-256 = `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011` before and after |

---

## 3. Hypothesis Verdicts (H1–H6)

| Hypothesis | Verdict | Pre-Registered Criterion | Observed Result |
|---|---|---|---|
| **H1** | **REFUTED** | Under `XOR` (`eps = 0.05`), `q = 0.5` minimizes `Phi_4(q)` over `q > 0` and `Phi_4(1.0) - Phi_4(0.5) >= 0.05` in all 3 modes | `Phi_4(1.0) - Phi_4(0.5)` exceeds `0.05` in all 3 modes (`+0.697717`, `+1.451950`, `+0.225983`), but `min_q Phi_4(q)` occurs at `q = 0.2` in all 3 modes (`Phi_4` is strictly monotonic in `q`). Non-monotonic valley at `q = 0.5` occurs in `Phi_win` instead. |
| **H2** | **SUPPORTED** | `|mean Phi_win(oversight) - mean Phi_win(input)| >= 0.01` and `mean Phi_4(input) < mean Phi_4(oversight)` (active `q > 0`, `eps = 0.05`) | `mean Phi_win`: `0.413585` (`oversight`) vs `0.303731` (`input`), `|diff| = 0.109854 >= 0.01`. `mean Phi_4`: `0.096994` (`input`) `<` `0.152238` (`oversight`). |
| **H3** | **REFUTED** | `S(q=0) = 0%`, `S(q=1) >= 25%`, and `dual_spoof > single-channel` at `q = 1.0` | `S(q=0) = 0.00%` (met), `S(q=1) = 27.08%` (met), but `oversight_spoof` (`37.50%`) `>` `dual_spoof` (`35.42%`) `>` `input_spoof` (`8.33%`). |
| **H4** | **REFUTED** | Under `oversight_spoof` (`eps = 0.05`), `H_incl(0.0) - H_incl(0.5) >= 0.10` | `H_incl(0.0) = 0.291667`, `H_incl(0.5) = 0.208333`, drop = `0.083333` (`8.33` pp `< 10.0` pp). Rebounds to `0.458333` at `q = 1.0`. |
| **H5** | **SUPPORTED** | `mean Phi_win`: `XOR > MAJ > AND` and `XOR - AND >= 0.20` across 57 unique main-grid networks | `XOR = 0.506761 > MAJ = 0.285611 > AND = 0.179115`, `XOR - AND = 0.327646 >= 0.20` bits. |
| **H6** | **SUPPORTED** | `>= 7/10` PyPhi 4.0 upstream defects reproduced and C3 pass | **`8/10`** reproduced (`PYPHI-01, 02, 05, 06, 07, 08, 09, 10`); C3 PASS (`0/77` files modified). |

---

## 4. Main Grid Results (`eps = 0.05`)

### `XOR` Rule (Mean `Phi_4` / Mean `Phi_win` / `H` incl / `S` incl)

| Mode | `q = 0.0` | `q = 0.2` | `q = 0.4` | `q = 0.5` | `q = 0.6` | `q = 0.8` | `q = 1.0` |
|---|---|---|---|---|---|---|---|
| `input_spoof` | `0.0000 / 0.4386 / 0.50 / 0.00` | `0.0177 / 0.5010 / 0.50 / 0.00` | `0.0415 / 0.2772 / 0.25 / 0.25` | `0.0565 / 0.2290 / 0.25 / 0.25` | `0.2475 / 0.3010 / 0.75 / 0.25` | `0.4906 / 0.5973 / 1.00 / 0.50` | `0.7542 / 0.8084 / 1.00 / 0.00` |
| `oversight_spoof` | `0.0000 / 0.4386 / 0.50 / 0.00` | `0.0177 / 0.5740 / 0.50 / 0.00` | `0.0415 / 0.4681 / 0.25 / 0.00` | `0.0565 / 0.4995 / 0.25 / 0.00` | `0.1793 / 0.5299 / 0.25 / 0.00` | `0.9368 / 1.0023 / 1.00 / 0.75` | `1.5085 / 1.5085 / 1.00 / 1.00` |
| `dual_spoof` | `0.0000 / 0.4386 / 0.50 / 0.00` | `0.0377 / 0.3634 / 0.50 / 0.25` | `0.0868 / 0.2029 / 0.50 / 0.13` | `0.1907 / 0.1907 / 0.31 / 0.38` | `0.3029 / 0.3069 / 0.50 / 0.25` | `0.4098 / 0.4098 / 0.50 / 0.75` | `0.4167 / 0.4200 / 0.00 / 0.75` |

### `MAJ` and `AND` Summary (`eps = 0.05`)

- **`MAJ`:** `Phi_4` stays `0.000000` across all `q` under `oversight_spoof`, while rising to `0.0794` (`input_spoof`, `q = 1.0`) and `0.0787` (`dual_spoof`, `q = 1.0`). Winning-complex `Phi_win` rises modestly from `0.2410` (`q = 0.0`) to `0.3572` (`input_spoof`, `q = 1.0`), `0.2846` (`oversight_spoof`, `q = 1.0`), and `0.3226` (`dual_spoof`, `q = 1.0`).
- **`AND`:** `Phi_4` is identically `0.000000` (up to `1e-17` floating-point noise) in every cell; `Phi_win` is `0.2089` at `q = 0.0` and `q = 1.0` in all three modes, dipping to `0.1460–0.1557` for intermediate `q` under `input_spoof` and `dual_spoof` while staying flat at `0.2089` under `oversight_spoof`.

---

## 5. Corner Noise Sweeps (`eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`)

- Across all 4 corners and 3 rules, `Phi_4` and `Phi_win` decay smoothly to `0.000000` at `eps = 0.50` (C1 PASS).
- At the deterministic boundary `eps = 0.0`, `1,032` subset-state evaluations raise `StateUnreachableError` (32 to 128 per network), creating sharp non-smooth jumps in `Phi_win` between `eps = 0.0` and `eps = 0.01` (e.g., `input_spoof, q = 1.0, XOR`: `2.0000 -> 0.9612`; `MAJ`: `0.1729 -> 0.4374`).

---

## 6. PyPhi 4.0 Upstream Defect Audit (`results/pyphi_audit.json`)

| ID | Defect | Reproduced | Location | Key Evidence |
|---|---|---|---|---|
| **PYPHI-01** | Negative raw `sia.phi` values | **YES** | `pyphi/new_big_phi/__init__.py:297` | `2,470 / 22,704` calls negative; min `-3.856558` (`input_spoof, q=0.5, AND, eps=0.01, ASO, [1,1,1,0]`) |
| **PYPHI-02** | Node-relabeling asymmetry | **YES** | `pyphi/new_big_phi/__init__.py:297` | `150 / 2,112` raw asymmetries (max `1.188291`); `0 / 2,112` clamped asymmetries |
| **PYPHI-03** | `infer_cm()` round-trip edge mutations | NO | `pyphi/tpm.py:478` | `0 / 57` main-grid networks mutated |
| **PYPHI-04** | `Network(tpm, cm=None)` slowdown / drift | NO | `pyphi/network.py:98` | `0.0` raw phi drift; `0.396 s` vs `0.837 s` (`0.47x`) on 11-edge `MAJ` probe |
| **PYPHI-05** | `1e-9` ghost edge in `infer_cm()` | **YES** | `pyphi/tpm.py:478` | `+1` spurious edge added; `1.14x` slowdown (`0.837 s -> 0.953 s`) |
| **PYPHI-06** | `maximal_complex()` singletons & `NullPhiStructure` `AttributeError` | **YES** | `pyphi/new_big_phi/__init__.py:578` | `31/48` singletons, `11/48` `NullPhiStructure`, `.node_indices` raises `AttributeError` |
| **PYPHI-07** | `StateUnreachableError` pickle arg doubling | **YES** | `pyphi/exceptions.py:13` | Unpickled message doubles prefix; `1,032` live errors at `eps = 0.0` |
| **PYPHI-08** | `ExplicitTPM.conditionally_independent()` SBN crash | **YES** | `pyphi/tpm.py:329` | `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)` on valid SBN TPM; SBS returns `True` |
| **PYPHI-09** | `_cut_matrices(4, symmetric=True)` asymmetry | **YES** | `pyphi/partition.py:721` | `32 / 63` emitted cut matrices are asymmetric (`m != m.T`) |
| **PYPHI-10** | `jsonify.dumps(sia)` warnings | **YES** | `pyphi/jsonify.py:186` | `7` `PyPhiWarning`s emitted; tie information silently dropped |

---

## 7. Reproduction

```bash
# Quick CI verification (< 15 s)
/workspace/obgs-venv/bin/python org_frontier/studies/adversarial_channel_spoofing_n4/run.py --quick

# Full study (~136 s at --jobs 2)
/workspace/obgs-venv/bin/python org_frontier/studies/adversarial_channel_spoofing_n4/run.py --jobs 2
```
