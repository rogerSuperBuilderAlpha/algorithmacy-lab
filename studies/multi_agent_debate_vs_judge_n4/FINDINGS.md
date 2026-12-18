# Findings: Adversarial Multi-Agent Debate vs Independent Judge (n = 4)

**Study ID:** `multi_agent_debate_vs_judge_n4`  
**Branch:** `study/dec18-debate-vs-judge-n4`  
**Date:** 2026-12-18  
**Instrument:** Pinned PyPhi 4.0 (`b78d0e342`), exact `pyphi.new_big_phi.sia()`, `PROGRESS_BARS = False`, `PARALLEL = False`.  
**Compute:** 213 unique networks, 39,936 exact `sia()` calls, 389.11 s (`--jobs 2`).  
**PyPhi Source Integrity:** `0 / 77` files modified inside `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/`.  
**Environment Stub Disclosure:** An unused 401-byte stub file exists at `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py`. This study never imports or calls `graphillion`.

---

## 1. Executive Summary

Strong inter-AI debate does **not** boost whole-system integration or human agency — it destroys both.

Across 153 exact $n = 4$ networks at $\varepsilon = 0.05$ modeling two AI agents $\{A_1, A_2\}$, a human judge $H$, and a decision outcome $O$:

- **Independent parallel advisors ($d = 0$) outperform every debate regime** on both full-system integration ($\Phi_4 = 0.090780$ bits) and human judge complex inclusion ($P(H \in C^*) = 64.2\%$), with **0.0%** autonomous AI dyad capture.
- **Turning up inter-AI debate coupling $d: 0.00 \to 1.00$ triggers a monotonic takeover by $\{A_1, A_2\}$:**
  - In **adversarial** ($1 - A_2$) debate, full-system $\Phi_4$ drops **88.9%** ($0.090780 \to 0.010035$ bits), while the winning complex $\Phi^*$ surges **2.83×** ($0.271346 \to 0.767447$ bits) because the AI dyad $\{A_1, A_2\}$ captures the winning complex in **82.9%** of states and drives human judge inclusion down to **17.1%**.
  - At pure unsteered debate ($d = 1.0, f = 0.0$), **both** adversarial and cooperative debate yield $\Phi_4 = 0.000000$, **100.0%** AI dyad lock-in ($\Phi^* = 1.671429$ bits), and **0.0%** human judge inclusion across all three judge rules (`XOR`, `MAJ`, `AND`).
- **Cooperative consensus beats adversarial debate overall ($0.042832$ vs $0.029169$ bits, 1.47×)** because contrarian negation ($1 - A_2$) starves `AND` conjunctions ($0.010460$ vs $0.055577$, 5.31× lower). The sole exception is `MAJ`, where adversarial debate doubles integration ($0.022090$ vs $0.010329$, 2.14×), and mild adversarial tension ($d = 0.25, f = 0.0$) under `MAJ` reaches $\Phi_4 = 0.229902$ bits (+21.9% above independent `MAJ`).

---

## 2. Controls (C1–C3)

| Control | Check | Result |
|---|---|---|
| **C1** | Disconnected ($P = 0.5$) & Feedforward DAG ($A_1, A_2 \to H \to O$) | **PASS** — $\max \Phi_4 = 0.000000$ (disconnected) and $0.000000$ (feedforward) |
| **C2** | $A_1 \leftrightarrow A_2$ node-relabeling symmetry (2,448 full-system state pairs) | **PASS (clamped)** — `0 / 2,448` clamped asymmetries ($\max |\Delta \Phi_{\text{clamped}}| = 2.62 \times 10^{-16}$); raw PyPhi had `634 / 2,448` asymmetries ($\max |\Delta \Phi_{\text{raw}}| = 0.699141$) |
| **C3** | Exact TPM shape/bounds, corner formulas, and $d = 0$ equivalence | **PASS** — $\max |\Delta \text{TPM}| = 0.0$ across all regimes at $d = 0$ |

---

## 3. Pre-Registered Hypothesis Verdicts (H1–H6)

**Summary:** **2 Supported (H1, H6); 4 Refuted (H2, H3, H4, H5).**

| ID | Hypothesis | Verdict | Exact Evidence |
|---|---|---|---|
| **H1** | Autonomous AI dyad lock-in at $(d = 1.0, f = 0.0, \varepsilon = 0.05)$: $\Phi_4 = 0$, $P(\{A_1, A_2\}) > 75\%$, $P(H) < 25\%$ | **SUPPORTED** | All 6 `{adversarial, cooperative} × {XOR, MAJ, AND}` networks hit $\Phi_4 = 0.000000$, $P(\{A_1, A_2\}) = 100.0\%$, $P(H) = 0.0\%$ ($\Phi^* = 1.671429$ bits). |
| **H2** | `adversarial` $> $ `cooperative` on mean $\Phi_4$ for every judge rule ($d > 0, \varepsilon = 0.05$) | **REFUTED** | Holds only for `MAJ` ($0.022090 > 0.010329$, 2.14×). Reverses for `AND` ($0.010460 < 0.055577$, 0.19×) and `XOR` ($0.054957 < 0.062589$, 0.88×). Pooled: `cooperative` $0.042832 >$ `adversarial` $0.029169$. |
| **H3** | Moderate-to-strong `adversarial` ($d \in \{0.25, 0.50, 0.75\}$) beats `independent` ($d = 0$) on both $\Phi_4$ and $P(H)$ at $f \ge 0.50$ | **REFUTED** | `independent` beats `adversarial` on **both** metrics: $\Phi_4 = 0.052216$ vs $0.023234$ (**2.25×** higher) and $P(H) = 66.67\%$ vs $53.94\%$ (**+12.73 pp**). |
| **H4** | At $d = 1.0$, raising $f: 0 \to 1$ monotonically lifts $P(H)$ and brings $\Phi_4 > 0$ in $\ge 2/3$ rules for both regimes | **REFUTED** | Monotonic $P(H)$ lift passes for all 6 pairs (`XOR`: $0 \to 62.5\%$, `MAJ`: $0 \to 50.0\%$, `AND`: $0 \to 25.0\%$). `cooperative` lifts $\Phi_4 > 0$ in 2/3 rules (`XOR`: $0.046847$, `AND`: $0.039702$, `MAJ`: $0.0$), but `adversarial` lifts only **1/3** (`XOR`: $0.046847$; `MAJ` and `AND` remain $0.000000$). |
| **H5** | Strict rule hierarchy `XOR > MAJ > AND` on mean $\Phi_4$ in both `adversarial` and `cooperative` ($d > 0$) | **REFUTED** | Holds in `adversarial` ($0.054957 > 0.022090 > 0.010460$), but **reverses** in `cooperative` ($0.062589 > \text{AND } 0.055577 > \text{MAJ } 0.010329$) and in `independent` ($0.127529 > \text{AND } 0.079493 > \text{MAJ } 0.065319$). |
| **H6** | $\varepsilon = 0.05$ eliminates `StateUnreachableError` while keeping $\Phi^* > 0$, and clamping restores exact $A_1 \leftrightarrow A_2$ symmetry | **SUPPORTED** | Unreachable errors drop from `1,074` ($\varepsilon = 0$) to `0` ($\varepsilon = 0.05$), mean $\Phi^* = 0.460466$ bits, and $\max |\Delta \Phi_{\text{clamped}}| = 2.62 \times 10^{-16} < 10^{-9}$. |

---

## 4. Regime, Coupling, Rule, and Noise Breakdown

### 4.1 Regime Comparison ($\varepsilon = 0.05$)

| Regime | Networks | Mean $\Phi_4$ | Mean $\Phi^*$ | $P(H \in C^*)$ | $P(C^* = \{A_1, A_2\})$ | $P(C^* = \{H, A_1, A_2, O\})$ |
|---|---:|---:|---:|---:|---:|---:|
| `independent` ($d = 0$) | 15 | **0.090780** | 0.271346 | **64.2%** | **0.0%** | 5.8% |
| `cooperative` ($d > 0$) | 60 | 0.042832 | 0.495310 | 40.4% | 59.2% | 4.1% |
| `adversarial` ($d > 0$) | 60 | 0.029169 | 0.492387 | 40.2% | 59.4% | 3.3% |
| `adversarial_xor` ($d \in \{0.5, 1.0\}$) | 18 | 0.016998 | 0.395517 | 50.3% | 31.6% | 0.7% |

### 4.2 Debate Coupling Sweep $d$ (Pooled across $f$ and Rules, $\varepsilon = 0.05$)

| Regime | $d$ | Mean $\Phi_4$ | Mean $\Phi^*$ | $P(H \in C^*)$ | $P(C^* = \{A_1, A_2\})$ | $P(C^* = \{H, A_1, A_2, O\})$ |
|---|---:|---:|---:|---:|---:|---:|
| `independent` | 0.00 | 0.090780 | 0.271346 | 64.2% | 0.0% | 5.8% |
| `adversarial` | 0.25 | 0.060353 | 0.309172 | 66.7% | 31.7% | 6.7% |
| `adversarial` | 0.50 | 0.030600 | 0.378036 | 49.2% | 50.8% | 4.2% |
| `adversarial` | 0.75 | 0.015688 | 0.514894 | 27.9% | 72.1% | 1.7% |
| `adversarial` | 1.00 | 0.010035 | 0.767447 | 17.1% | 82.9% | 0.8% |
| `cooperative` | 0.25 | 0.086312 | 0.318169 | 66.3% | 32.1% | 9.6% |
| `cooperative` | 0.50 | 0.042289 | 0.375158 | 48.3% | 51.7% | 4.2% |
| `cooperative` | 0.75 | 0.025164 | 0.518911 | 29.2% | 70.8% | 1.7% |
| `cooperative` | 1.00 | 0.017561 | 0.769004 | 17.9% | 82.1% | 0.8% |
| `adversarial_xor` | 0.50 | 0.026448 | 0.333622 | 54.9% | 25.7% | 1.4% |
| `adversarial_xor` | 1.00 | 0.007548 | 0.457411 | 45.8% | 37.5% | 0.0% |

### 4.3 Peak Full-System Networks ($\varepsilon = 0.05$)

1. `independent | XOR | d = 0.00 | f = 0.25`: $\Phi_4 = 0.253277$, $\Phi^* = 0.514344$, $P(H) = 100.0\%$, $P(\{A_1, A_2\}) = 0.0\%$.
2. `adversarial | MAJ | d = 0.25 | f = 0.00`: $\Phi_4 = 0.229902$, $\Phi^* = 0.405822$, $P(H) = 75.0\%$, $P(\{A_1, A_2\}) = 25.0\%$, full-system wins $= 12.5\%$.
3. `independent | XOR | d = 0.00 | f = 0.00`: $\Phi_4 = 0.208351$, $\Phi^* = 0.365527$, $P(H) = 50.0\%$.
4. `adversarial | XOR | d = 0.25 | f = 0.00` & `cooperative | XOR | d = 0.25 | f = 0.00`: $\Phi_4 = 0.198690$, $\Phi^* = 0.742669$, $P(H) = 100.0\%$.

### 4.4 Noise Sweep (Key Corners across $\varepsilon \in \{0.00, 0.02, 0.05, 0.10, 0.20\}$)

| $\varepsilon$ | Networks | `StateUnreachableError` | Mean $\Phi_4$ | Mean $\Phi^*$ |
|---:|---:|---:|---:|---:|
| 0.00 | 15 | 1,074 | 0.026699 | 1.059452 |
| 0.02 | 15 | 0 | 0.020513 | 1.007407 |
| 0.05 | 153 (full grid) | 0 | 0.039135 | 0.460466 |
| 0.10 | 15 | 0 | 0.013832 | 0.715550 |
| 0.20 | 15 | 0 | 0.007753 | 0.448900 |

---

## 5. PyPhi 4.0 Upstream Defect Audit (Read-Only)

**Result:** **8 / 10** tested upstream defects reproduced; **0 / 77** PyPhi source files modified.

| ID | Defect | Status | Observed Evidence & Location |
|---|---|---|---|
| **D1** | Negative raw `sia.phi` | **Reproduced** | **5,831 / 39,936** calls returned negative raw `sia.phi` (min `-1.663327` bits on `adversarial_xor | AND | d=1, f=0, eps=0.05`, state `(1,0,1,0)`, full 4-node subset). Location: `pyphi/new_big_phi/__init__.py`. |
| **D2** | Raw $A_1 \leftrightarrow A_2$ relabeling asymmetry | **Reproduced** | **634 / 2,448 (25.9%)** state pairs showed raw `sia.phi` asymmetry up to **0.699141** bits, dropping to **0 / 2,448** ($\max 2.62 \times 10^{-16}$) once negative values are clamped to `0.0`. Location: `pyphi/new_big_phi/__init__.py`. |
| **D3a** | `StateUnreachableError` pickle arg doubling | Not reproduced here | 1,074 live `StateUnreachableError`s raised at $\varepsilon = 0$, 0 pickle arg-length doublings on this Python 3.13 / PyPhi `b78d0e342` build (`pyphi/exceptions.py:13-19`). |
| **D3b** | `VALIDATE_SUBSYSTEM_STATES = False` bypass | **Reproduced** | Setting `pyphi.config.VALIDATE_SUBSYSTEM_STATES = False` still raises `StateUnreachableError` on `(1, 0, 1, 0)` inside `_backward_tpm`. Location: `pyphi/subsystem.py:110-113` & `pyphi/tpm.py:699`. |
| **D4** | `_cut_matrices(4, symmetric=True)` asymmetry | **Reproduced** | **32 / 63 (50.8%)** returned matrices are not symmetric (`m != m.T`). Location: `pyphi/partition.py:721-745`. |
| **D5a** | `NullSystemIrreducibilityAnalysis.to_json()` crash | **Reproduced** | Raises `KeyError: '_ties'` (after emitting `PyPhiWarning`). Location: `pyphi/new_big_phi/__init__.py:159-165`. |
| **D5b** | `jsonify.dumps(sia)` tie-dropping warnings | **Reproduced** | Emitted **7** warnings on a single `sia` serialization. Location: `pyphi/jsonify.py:186`. |
| **D6** | Dead-code `partitions == "GENERAL"` branch | **Reproduced** | Confirmed dead branch at `pyphi/new_big_phi/__init__.py:352`. |
| **D7** | `copy.deepcopy(Subsystem)` strips `ExplicitTPM` | **Reproduced** | `sia(copy.deepcopy(sub))` crashes with `AttributeError: 'numpy.ndarray' object has no attribute 'condition_tpm'`. Location: `pyphi/subsystem.py` & `pyphi/tpm.py`. |
| **D8** | `__pyphi_cache__/config` mkdir without `parents=True` | Not located via static grep | Runtime `FileNotFoundError: '__pyphi_cache__/config'` observed on initial import in a fresh directory without `__pyphi_cache__/`; study script pre-creates `__pyphi_cache__` in cwd as a clean workaround. |

---

## 6. Reproduction

```bash
# Fast CI verification (~12 s, 8 anchor networks + C1-C3 + PyPhi integrity)
/workspace/obgs-venv/bin/python studies/multi_agent_debate_vs_judge_n4/study.py --quick --jobs 2

# Full study (~390 s, 213 unique networks, 39,936 exact sia() calls)
/workspace/obgs-venv/bin/python studies/multi_agent_debate_vs_judge_n4/study.py --jobs 2
```

Artifacts: `studies/multi_agent_debate_vs_judge_n4/results/summary.json`, `grid_results.csv`, and `pyphi_audit.json`.
