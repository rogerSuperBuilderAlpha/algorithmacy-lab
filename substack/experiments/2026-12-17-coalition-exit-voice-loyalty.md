# Exit, Voice, and Loyalty in a Platform Triad: What Exact IIT 4.0 Shows

In 1970, Albert O. Hirschman argued that when an organization degrades, its members have two ways to respond—**Exit** (leave for an outside option) or **Voice** (push back to change the organization)—and a third force, **Loyalty**, that holds people in place long enough for Voice to work.

We built an exact 4-node Markov model of a platform—**Worker (`W`)**, **Customer (`C`)**, **Platform (`P`)**, and a **Voice channel (`V`)**—and swept 164 combinations of Exit ($e$), Voice ($v$), and Loyalty ($l$) through exact IIT 4.0 (`pyphi`, commit `b78d0e342`), testing all 16 states and all 11 multi-node subsets in 107.46 seconds.

## What We Found

1. **Without Voice, the platform never integrates—no matter how loyal users are (H4 supported).**  
   Across all 25 symmetric cells where the platform ignores feedback ($v = 0$), **0 of 400 states** produced positive integration for the whole system or for *any* subset containing the platform `P`. Loyalty without Voice is pure directive capture.

2. **Voice alone binds dyads; Loyalty + Voice fuses the triad.**  
   At pure Voice with zero Loyalty ($e = 0, v = 1, l = 0$), active-voice states `(0,0,0,1)` and `(1,1,1,1)` bind each party to the platform separately: $\Phi(\text{WP}) = \Phi(\text{CP}) = +0.2767$ bits, while the 3-party triad `WCP` sits at $0.0000$. Raise Loyalty to $l = 0.75$ and the picture flips: the dyads drop to $+0.1095$ bits while **$\Phi(\text{WCP})$ jumps to $+0.2039$ bits**, making the 3-party triad the unique maximal complex. Raise Loyalty all the way to $l = 1.00$ and everything collapses back to $0$. Across the 125-cell symmetric grid, `WCP` became the dominant maximal complex in 16 cells—every single one requiring both Voice and Loyalty.

3. **A stateless Voice channel stays outside the complex (H1 & H6 refuted).**  
   In **0 of 164 cells** did the full 4-node system `WCPV` achieve positive $\Phi$. Because our grievance detector `V` had no memory of its own and only sent signals to `P`, IIT 4.0's minimum cut cleanly peeled `V` off `{W, C, P}` at zero cost.

4. **Asymmetric Exit locks the complex onto the trapped party (H3 supported).**  
   When the Worker is locked in ($e_W = 0$) and the Customer can leave ($e_C > 0$), **16 of 16** responsive asymmetric cells shifted their dominant maximal complex onto the locked-in dyad `WP`. At full unilateral exit ($e_C = 1$), `C` disappeared from the maximal complex in 100% of positive states.

5. **Outside-option Exit dissolves the system; Peer-to-Peer Bypass shifts it to `WC` (H2).**  
   When both parties exit to an outside option ($e = 1$), all subsets collapse to $\Phi = 0$. When exiting instead means bypassing the platform to coordinate directly ($W \leftrightarrow C$), the whole system still collapses to $0$, while the bypass dyad `WC` becomes the unique maximal complex in **8/8 (100%)** positive states at $+1.0000$ bits.

6. **An honest caveat on H5 and five PyPhi upstream bugs.**  
   Our literal preregistered H5 check passed (7/12 interior exit-and-voice pairs raised raw `whole_phi_mean` at moderate loyalty), **but every single one of those 12 pairs had negative raw `whole_phi`**—an artifact of PyPhi's negative-$\Phi$ short-circuit rather than positive 4-node integration. Our standing PyPhi audit also logged **two new upstream code bugs**: `StateUnreachableError` double-wraps its message when pickled across multiprocessing workers (`pyphi/exceptions.py:13-19`), and `new_big_phi.sia` checks `if partitions == "GENERAL":` inside `if partitions is None:` (`pyphi/new_big_phi/__init__.py:349-351`), making its disconnecting-partition filter dead code.

Full code, preregistered hypotheses, and exact tables: [`org_frontier/studies/coalition_exit_voice_loyalty/`](../../org_frontier/studies/coalition_exit_voice_loyalty/).
