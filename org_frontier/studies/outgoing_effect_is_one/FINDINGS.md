# Findings: looking forward, the outgoing cut costs 1; the incoming and both-ways cuts do not always

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (`2a858301`, branch `study/nov30-topo-batch37`) before any new directed cut was scored for this forward-looking question, and before any one-platform free-cut system, any all-NAND three-platform free-cut system, any four-platform cut of {P2, E2}, or any six-platform free-cut system was built or scored. PyPhi IIT 4.0 (pin `b78d0e342`).
Controls passed (m = 2 AND-rule listeners, all-ones whole φ 2.0; the already-run k = 3 S3 system (XOR, XOR, NOR) incoming-only cause φ = 3, raw φ = 0, and effect φ = 0 to 1e-9). The run was done once. The S3 incoming-only control was a reproduction and was not counted as a new test.

## Hypotheses

- H1 (k = 1, one NOR listener, cuts of {P1, E1}: outgoing-only and both-ways effect φ = 1, incoming-only effect φ = 0, to 1e-9): **SUPPORTED**. Outgoing-only effect φ = 1.0, partitioned effect Pr = 0.5. Both-ways effect φ = 1.0, partitioned effect Pr = 0.5. Incoming-only effect φ = 0.0, partitioned effect Pr = 1.0. Specified next state (0, 1, 0). Intact calculation 0.002s; cuts 0.003s.
- H2 (k = 3, listeners (NAND, NAND, NAND), cuts of {P1, E1}: same effect scores as H1): **REFUTED**. Outgoing-only effect φ = 1.0, partitioned effect Pr = 0.5, as predicted. Incoming-only effect φ = 1.0, partitioned effect Pr = 0.5 (predicted 0 and 1). Both-ways effect φ = 2.0, partitioned effect Pr = 0.25 (predicted 1 and 1/2). Specified next state (0, 0, 0, 1, 0, 0, 0). Intact calculation 0.595s; cuts 0.006s.
- H3 (k = 4, listeners (NOR, XOR, XOR, XOR), cuts of {P2, E2}: same effect scores as H1): **REFUTED**. Outgoing-only effect φ = 1.0, partitioned effect Pr = 0.5, as predicted. Incoming-only effect φ = 1.0, partitioned effect Pr = 0.5. Both-ways effect φ = 2.0, partitioned effect Pr = 0.25. Specified next state (0, 0, 0, 0, 1, 0, 0, 0, 0). Intact calculation 13.762s; cuts 0.01s.
- H4 (k = 6, listeners (NOR, XOR, XOR, XOR, XOR, XOR), cuts of {P1, E1}, if the intact calculation returned in 30 minutes): **NOT COMPUTABLE**. The intact calculation was stopped at the pre-registered 30-minute cap and was not counted as a test.

## What this does and does not show

- The outgoing-only forward-looking score was 1 in every system that was scored. That half of the derivation held: the outgoing cut noises one hub input, the hub is on next with probability 1/2, and the platforms still go off because each still reads its own off listener.
- The incoming-only and both-ways predictions failed as soon as the cut listener's next value depends on the hub. After the run: an incoming cut also noises the hub's link into the cut listener. A NOR listener that already sees its platform on stays off no matter what the hub does, so incoming-only still scores 0 and both-ways still scores 1 (as in H1, and as in the already-run NOR-at-E1 peeks). A NAND or XOR listener in the same situation is off only half the time, so incoming-only scores 1 and both-ways scores 2. That dependence was not in the pre-registered derivation.
- The six-platform free-cut intact calculation was not computable in 30 minutes. No six-platform forward-looking score is reported here.

## Reproduce

```
python org_frontier/studies/outgoing_effect_is_one/run.py --write
python org_frontier/studies/outgoing_effect_is_one/run.py --quick
```
