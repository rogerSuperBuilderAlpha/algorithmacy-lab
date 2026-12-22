# FINDINGS — Hierarchical $\epsilon_c = 0.0890$, De Morgan Duality, & $n=5$ Stationary Macro-Resurrection Atlas

## Verified Results (`results/n5_stationary_macro_resurrection_atlas.json`)
1. **Sharp Peripheral-Shedding Transition ($\epsilon_c = 0.0890 \pm 0.0003$):** On `hierarchy_and_n5` `(1,1,1,1,1)`, `TRUE_MACRO [[0,1,2]]` holds through $\epsilon=0.0887$ (`1.139x`) and transitions sharply to `MICRO [[0],[1],[2]]` at $\epsilon=0.0893$ (`1.130x`), with a transient 5-node hybrid phase `[[0,1,2],[3],[4]]` at $\epsilon=0.07$ (`0.39997`).
2. **Exact De Morgan Duality (`hierarchy_and_n5` == `hierarchy_or_n5`):** Both achieve `429.20x` (`0.05`: `22/32 TRUE_MACRO`, `21` resurrections, `7.48%` mass) and `116.35x` (`0.10`: `15/32 TRUE_MACRO`, `15` resurrections, `15.27%` mass).
3. **Cross-Topology Stationary Atlas ($n=5$):**
   - `star_hub_and_n5`: `1.81x` (`0.05`) / `2.08x` (`0.10`), `8/32` off-peak resurrection states (`3.25%` / `6.43%` mass).
   - `small_world_and_n5`: `19,751.3x` (`0.05`) / `1,113.2x` (`0.10`), `16/32 TRUE_MACRO` (`0.59%` / `3.39%` mass).
   - `majority_ring_n5`: **noise-induced macro phase transition** from `0/32 TRUE_MACRO` (`0.05`, `0%` mass) to `10/32 TRUE_MACRO` (`0.10`, `15.52%` mass, `E_macro = 0.09149`).
