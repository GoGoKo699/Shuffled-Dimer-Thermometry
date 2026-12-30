# From one pair to the whole sample

A spin pair can have zero field projection for two different reasons. It may be a singlet, or it may be the zero-projection member of a triplet. A magnetization measurement cannot tell those events apart. Retaining the pairing lets us count how many trials the polarized fraction actually represents.

| Question | Argument |
| --- | --- |
| Which quantity is estimated and which operations are allowed? | [Gibbs weights, passive records and the risk theorem](model.md) |
| Could a collective measurement infer the missing count? | [The two-integer experiment and a bounded information direction](converse.md) |
| Why is one bit useful at an unknown temperature? | [Conditional generating functions and a global risk bound](decoder.md) |
| How many pairs must the probe visit? | [Sampling law and exact correction from magnetization](sampling.md) |
| How precise must the phase and offline computation be? | [Probe implementation, costs and limitations](resources.md) |

The lower bound first reduces a quantum problem to an exact probability law. It then finds a curve of temperatures and exchanges with the same mean magnetization. The upper bound uses a different conditional law, the distribution of magnetization at a specified triplet count. With full access its generating function gives a signal whose mean at truth is one even if exchange drifts. Sampling only some pairs introduces a count-dependent bias. A second function of the same magnetization cancels it. The resulting rate scales with the number of sampled pairs, which can be much smaller than the tray.

For a four-spin example see the [tutorial](../learning/TUTORIAL.md). For the scope of earlier work see the [comparison](../references/RELATED_WORK.md). The [verification guide](../verification/README.md) separates numerical checks from the analytical argument.

[Project overview](../README.md)


**[How long should the probe visit the tray?](../science/dephasing.md)** — For known dephasing γ per pair, the effective number of visits is b = min{k, 1+1/γ}. Once the budget reaches that scale, longer coherent tours cannot improve the minimax order.
