# When an Adversary Spoofs the Oversight Loop: Random Noise Breaks the Core, Deterministic Lies Build a New One

*Study:* [`org_frontier/studies/adversarial_channel_spoofing_n4/`](../../org_frontier/studies/adversarial_channel_spoofing_n4/)  
*Date:* 2026-12-18

---

In an AI-mediated organization, the human overseer (`H`) rarely touches the world outcome (`O`) directly. The AI (`A`) acts on the world, reports back to the human (`A -> H`), and takes instructions from the human (`H -> A`). What happens when an adversarial spoofer (`S`) taps into those channels and flips bits with probability `q`?

We ran **129 exact IIT 4.0 network evaluations** (**22,704 exact `sia()` calls**) across three spoofing modes—corrupting the human's commands (`input_spoof`), corrupting the AI's reports (`oversight_spoof`), or corrupting both (`dual_spoof`)—and three coordination rules (`XOR`, `MAJ`, `AND`).

## 1. Corrupting Commands Hurts More Than Corrupting Reports

Averaged across active spoofing strengths (`q in {0.2, 0.4, 0.5, 0.6, 0.8, 1.0}`) and all three rules at `eps = 0.05`:
- **`input_spoof` (`H -> A`):** mean winning-complex integration `Phi_win = 0.3037` bits, mean 4-node integration `Phi_4 = 0.0970` bits.
- **`oversight_spoof` (`A -> H`):** mean `Phi_win = 0.4136` bits, mean `Phi_4 = 0.1522` bits.

When the human's only outward lever (`H -> A`) is corrupted, the system loses more integration than when the AI's oversight report (`A -> H`) is corrupted—because under `oversight_spoof`, the human still sees the real-world outcome (`O -> H`) and still sends clean commands.

## 2. Half-Strength Spoofing Destroys the Core; Full Inversion Locks the Spoofer In

We predicted that `q = 0.5` (random coin-flip corruption) would minimize 4-node integration `Phi_4` under `XOR`, while deterministic inversion (`q = 1.0`) would restore it. The exact run split that prediction in two:
- **Winning-complex `Phi_win`** *does* form a sharp U-shaped valley at `q = 0.5` under `input_spoof` (`0.4386 -> 0.2290 -> 0.8084` bits) and `dual_spoof` (`0.4386 -> 0.1907 -> 0.4200` bits).
- **Whole-system `Phi_4`**, however, rises **monotonically** with `q` in all three modes (reaching `1.5085` bits under `oversight_spoof` at `q = 1.0`), because `S` itself is the weakest link of the 4-node cut.

Even more striking: under `XOR` at `q = 1.0`, deterministic `oversight_spoof` turns all four nodes—including the adversary—into a single irreducible complex (`H = 100%`, `S = 100%`, `Phi_4 = Phi_win = 1.5085` bits). Deterministic `dual_spoof`, by contrast, **ejects the human completely** (`H = 0%`, `S = 75%`), leaving an `(A, S, O)` triad running without human participation.

## 3. Coordination Rule & Instrument Audit

Across all 57 unique main-grid networks at `eps = 0.05`, mean `Phi_win` follows the strict ordering **`XOR (0.5068) > MAJ (0.2856) > AND (0.1791)`** bits. Null control C1 passes (`0.000000` at `eps = 0.50`), clamped relabeling C2 passes (`0/2,112` discrepancies, though raw `sia.phi` has `150/2,112` negative-value asymmetries), and C3 confirms `0/77` PyPhi files modified. Our upstream audit reproduced **8/10** PyPhi 4.0 defects on unmodified pinned PyPhi `b78d0e342`.
