# Audit Latency Evicts the Human Governor—Without the Audit Log Taking Over

When an organization puts an algorithmic system between human oversight and daily operations, the standard governance fix is an audit log: record what the AI did, buffer it for review, and let a human overseer act on the delayed record.

In [our new five-node exact IIT 4.0 study](../../studies/feedback_delay_memory_register_n5/FINDINGS.md), we tested what happens to organizational coordination when you insert one-step (`M1`) and two-step (`M2`) memory registers between an algorithmic intermediary (`A`) and a human governor (`H`), alongside an operational outcome node (`O`). Using PyPhi 4.0 (`pyphi.new_big_phi.sia()`), we evaluated **60 exact five-node networks** (`51,520` exact `sia()` calls) across four delay regimes (`delay_0`, `delay_1`, `delay_2`, and noisy `delay_2_leaky`), three decision rules (`AND`, `XOR`, `MAJ`), three coupling strengths (`c = 0.4, 0.7, 1.0`), and three noise levels (`eps = 0.0, 0.05, 0.15`).

## The headline finding

Audit latency shrinks overall winning integration and pushes the human governor out of the system's dominant causal core—**not because the audit log traps the core, but because the fast operational pair `{A, O}` closes around the delay.**

- **Pooled winning integration (`Φ_win`) drops monotonically with delay:** from `0.280206` bits with instantaneous feedback (`delay_0`), to `0.194884` bits at one-step delay (`-30.5%`), to `0.183818` bits at two-step delay (`-34.4%`), and down to `0.152401` bits when the two-step audit registers are noisy (`eps_reg = 0.20`, `-45.6%`).
- **Human inclusion drops by 31 percentage points:** Under instantaneous feedback, `H`, `A`, and `O` sit in the winning complex equally often (`82.78%` of positive-`Φ` states). Adding a two-step audit delay cuts human inclusion to `51.78%` (`-30.99 pp`)—and to `47.41%` when the registers are noisy—while `A` (`83.17%`) and `O` (`87.44%`) stay firmly inside the core.
- **Zero register-only capture:** We pre-registered a hypothesis (H3) that the memory registers would trap the winning complex (`> 30%` inclusion). That hypothesis was **refuted**: register inclusion in `delay_2` was `25.51%`, and in **0.00% of states across all 60 networks** did a memory register appear in the winning complex without `H`. The audit log never becomes an autonomous core; it simply slows `H` down enough for `{A, O}` to out-integrate the governance loop.

## The decision rule flips the effect of latency

Pooling across rules hides a sharp split between consensus governance (`AND`), majority governance (`MAJ`), and parity/discrepancy governance (`XOR`):

- **Consensus (`AND`) collapses under delay:** Winning integration falls **-68.3%** (`0.423727 -> 0.134342` bits), and human inclusion plummets from `100.0%` in `delay_0` to `25.0%` in `delay_2` and `15.0%` in `delay_2_leaky`.
- **Majority (`MAJ`) never integrates all five nodes:** Full five-node `Φ_5` is **`0.000000`** across every single `delay_2` and `delay_2_leaky` network.
- **Discrepancy detection (`XOR`) actually gains from delay:** Under instantaneous feedback at full coupling (`c = 1.0`), symmetric `XOR` locks `H`, `A`, and `O` into redundant parity updates (which also refuted our coupling-monotonicity hypothesis H6: `delay_0` peaks at `c = 0.7` with `0.374292` bits rather than `c = 1.0` with `0.297565` bits). Inserting one- or two-step memory registers breaks that lockstep, raising `XOR` winning integration from `0.190071` to `0.299795` (`delay_1`) and `0.284758` (`delay_2`), with `44 / 160` (`27.5%`) full five-node wins and `mean Φ_5 = 0.256652` bits (`4.81x` `AND`'s `0.053379`).

## Noisy audit logs hurt most when the rest of the system is clean

Corrupting the two-step audit registers (`eps_reg = 0.20`) cuts full five-node `Φ_5` by **60.4%** (`0.103344 -> 0.040920` bits) and pushes registers further out of the winning complex (`25.51% -> 18.73%`). Surprisingly, at `c = 1.0` under `delay_2_leaky`, raising base governance noise from `eps = 0.05` to `eps = 0.15` *raises* `Φ_5` by **+66.2%** (`0.044241 -> 0.073515` bits)—matching noise across the loop reduces the causal impedance mismatch between clean operations and noisy logs.

---

*Full pre-registered hypotheses, exact CSV/JSON data, controls C1–C3, and our read-only PyPhi 4.0 upstream defect audit are in [`studies/feedback_delay_memory_register_n5/`](../../studies/feedback_delay_memory_register_n5/).*
