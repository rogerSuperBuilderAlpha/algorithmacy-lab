# Uniform Averages Lie About Organizational Integration: Stationary vs. Transient $\Phi_4$ Across 120 Networks

When we measure how tightly an organization integrates information using Integrated Information Theory (IIT 4.0), we usually compute $\Phi_4(s)$ across every possible state $s$ and take a uniform average $E_U[\Phi_4]$. That treats every configuration of the organization as equally likely.

Real organizations do not visit every state equally. Under any coordination rule with small noise, the organization's state follows a Markov chain $P$ and settles into a stationary distribution $\pi$ ($\pi P = \pi$). Some states absorb almost all of the organization's time; others are visited almost never.

In [`org_frontier/studies/ergodic_attractor_phi_landscape_n4/`](../../org_frontier/studies/ergodic_attractor_phi_landscape_n4/), we ran **120 four-node organizational networks** (6 canonical topologies $\times$ 4 local rules $\times$ 5 noise levels $\varepsilon \in \{0.01, 0.03, 0.05, 0.15, 0.30\}$, totaling **21,120 exact PyPhi 4.0 `sia()` calls**) and compared uniform expectations $E_U[\Phi_4]$ against exact stationary expectations $E_\pi[\Phi_4]$.

---

## 1. A 13.4× Mirage in Consensus Rules — and the Exact Opposite Sign in `XOR`

The ergodic gap $\Delta_{\text{erg}} = E_\pi[\Phi_{\max}] - E_U[\Phi_{\max}]$ does not just add noise. It flips sign cleanly by rule family:

- **Monotone consensus rules (`AND` and `OR`) collapse under stationary weighting:** In **60 / 60 (100%)** of `AND`/`OR` networks, $\Delta_{\text{erg}} < 0$. Uniform averaging reports $E_U[\Phi_{\max}] = 0.3410$ bits, while the stationary chain realizes only $E_\pi[\Phi_{\max}] = 0.0254$ bits — a **13.4× overstatement** ($\Delta_{\text{erg}} = -0.3156$ bits).
- **Non-monotone `XOR` reverses the sign:** Across all 30 `XOR` networks, stationary weighting *raises* realized integration ($E_\pi = 0.9416$ vs. $E_U = 0.8492$ bits, $\Delta_{\text{erg}} = +0.0924$ bits, peaking at $+0.4542$ bits). On topologies whose adjacency matrix has full $\text{GF}(2)$ rank (`Peer_Backup_Ring`, `Hierarchical_Tree`, `Complete_AllToAll`), `XOR` is doubly stochastic so $\pi = U$ and $\Delta_{\text{erg}} = 0$ exactly. On rank-deficient topologies (`Mediated_Star`, `Dual_Hub`, `Directed_Cycle`), stationary probability concentrates directly on the high-$\Phi$ image subspace.
- **Symmetric majority (`MAJ`) sits in between:** Pooled $\Delta_{\text{erg}} = -0.1407$ bits, negative on dense/star forms and modestly positive on `Directed_Cycle` ($+0.1024$) and `Hierarchical_Tree` ($+0.0302$).

---

## 2. The Knife-Edge Attractor Paradox

Our third pre-registered hypothesis (H3) predicted that transient states would score higher than deterministic attractors in `AND`/`OR`. The data refuted H3 in the opposite direction ($E_{\text{trans}} - E_{\text{attr}} = -1.2365$ bits; only **6 / 60** positive) and exposed a sharper mechanism we call the **Knife-Edge Attractor Paradox**.

Take `Complete_AllToAll` ($K_4$) running `AND` at $\varepsilon = 0.01$. It has exactly two deterministic fixed points:
- **`0000`** (all-OFF consensus): $\Phi_{\max} = 0.0000$ bits, basin size 15 of 16 states, stationary probability **$\pi(0000) = 0.9606$**.
- **`1111`** (all-ON consensus): $\Phi_{\max} = 11.1484$ bits, basin size 1 state (any single error drops the system to `0000`), stationary probability **$\pi(1111) < 10^{-6}$**.

Averaging uniformly over the two deterministic attractors gives $E_{\text{attr}} = 5.5742$ bits; averaging uniformly over all 16 states gives $E_U = 0.9278$ bits. Both numbers are mirages: the actual noisy organization realizes **$E_\pi = 0.0000$ bits**. High-integration consensus states exist on paper, but they sit on a knife-edge that vanishes under 1% noise.

---

## 3. Nearly Half of All Networks Flip Their Winning Organizational Boundary

Stationary weighting does not merely rescale $\Phi_4$ — it changes **which subsystem wins IIT-4.0 exclusion**. Across the 120 networks:
- **77 / 120 (64.2%)** have win-share total variation distance $\text{TV}_{\text{win}} \ge 0.10$ (mean $0.3280$, max $0.8213$).
- **57 / 120 (47.5%)** flip their plurality winning boundary class between uniform and stationary weighting: **46** collapse from `DYAD_2` $\to$ `NONE`, while **11** emerge from `NONE` $\to$ `WHOLE_4`.
- Slower mixing predicts larger ergodic distortion (Spearman $\rho(\gamma, |\Delta_{\text{erg}}|) = -0.4776$, $p = 3.47 \times 10^{-8}$), and raising noise $\varepsilon$ decays $|\Delta_{\text{erg}}|$ monotonically from `0.3845` ($\varepsilon=0.01$) down to `0.0215` ($\varepsilon=0.30$).

---

## 4. Upstream PyPhi 4.0 Findings Logged Along the Way

Following our standing rule to audit PyPhi during every study (`results/pyphi_audit.json`):
- **Round-trip `infer_cm()` bug (`PYPHI-ERG4-02`):** Passing a clean TPM through `convert.sbn2sbs` $\to$ `convert.sbs2sbn` adds only $2.22 \times 10^{-16}$ float64 rounding, yet `ExplicitTPM.infer_cm()` hallucinates **528 spurious edges across 99 / 120 (82.5%)** networks due to zero-tolerance equality checks.
- **`system_state` tie spread (`PYPHI-ERG4-05`):** At $\varepsilon = 0.05$, **41 / 179 (22.9%)** tied `(cause, effect)` calls produced nonzero `sia.phi` spread up to **0.9398 bits**.
- We also logged **220** `AND`/`OR` bit-flip duality breaks on $\Phi \le 0$ (**0** on $\Phi > 0$), **1,625** negative `sia.phi` calls (worst $-4.3072$ bits), and **284 / 284** silent tie drops in `maximal_complex()`.
