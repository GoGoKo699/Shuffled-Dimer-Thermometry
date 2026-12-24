# What one saved bit costs

[Experiment](model.md) · [Decoder proof](decoder.md) · [Numerical checks](../verification/README.md)

## Operational implementation

The source can address each original pair before the permutation. It prepares one probe in the equal superposition of zero and one. For each pair, condition the following unitary on probe state one,

```math
U_w=\Pi_s+e^{iw}\Pi_t,\qquad
\Pi_t=I-\Pi_s.
```

It acts on a spin pair in the singlet and triplet basis. One explicit implementation rotates the Bell basis to the computational basis by a CNOT followed by a Hadamard on the control. The singlet maps to the word 11. Apply phase $`w`$ to the probe's one state, undo it with a doubly controlled phase $`-w`$ when both transformed spins are one, then reverse the Bell transform. This uses a constant number of one-, two- and three-qubit gates per pair with arbitrary phase gates available. Rotations are specified by the setting, independent of the exchange Hamiltonian.

Apply the extra phase $`\phi`$ on the probe and measure it in the X basis. On a block with $`k`$ triplets the two probe components have relative phase $`wk+\phi`$. The signed bit has mean $`\cos(wk+\phi)`$. The input already has no coherence between count blocks. Each conditional Kraus operator acts as a scalar on a block, so discarding the bit leaves the input unchanged. This is the passive instrument assumed in the converse.

Per preparation this uses one clean probe, $`n`$ sequential controlled pair interactions, one binary measurement, then a sum of $`2n`$ ordinary spin projections after the shuffle. It assumes the probe can reach each pair. Geometry, travel, decoherence and synthesis in a discrete fault-tolerant gate set are outside this cost. Alternatively one can measure each pair's singlet indicator and process the outcomes at the source using a counter. That procedure needs temporary storage for the count. Neither implementation sends that count.

## Precision and classical work

An independent choice among $`4Q`$ settings is recorded with each shot. This is a public control choice, distinct from the one sample-dependent bit. One may round $`Q`$ up to a power of two and use $`2+\log_2 Q`$ fair bits. The proof needs only the stated lower bound on $`Q`$. The magnetization takes $`2n+1`$ values. The receiver may store the $`R`$ records and scan a grid of order $`\sqrt{NR}`$ points, with $`O(R\sqrt{NR})`$ evaluations. Integer powers can be formed by repeated squaring with $`O(\log(2n))`$ complex multiplications. No query access to the original samples is needed after readout.

Here are sufficient, conservative precision requirements. Use the intended angles in the decoder. Suppose each controlled phase has an absolute angle error at most $`\epsilon/(n\sqrt R)`$ and the final phase has error at most $`\epsilon/\sqrt R`$. Keep these rotations diagonal in the specified basis. The actual total phase error is then at most $`2\epsilon/\sqrt R`$. Cosine is 1-Lipschitz, so the conditional bit mean changes by at most that much. The bounded multiplier in the [statistic](decoder.md) gives a uniform $`O(1/\sqrt R)`$ change in every population residual. Independent shot noise or deterministic preassigned errors satisfying those bounds are allowed. This claim excludes arbitrary cross-shot dependence.

The same tolerance suffices for absolute numerical error in each statistic. For example approximate the root to $`O(1/(n\sqrt R))`$. Its modulus is between $`e^{-C/n}`$ and $`e^{C/n}`$ by the logarithmic expansion. Along the short segment to the computed root, the derivative of $`z^M`$ is bounded by $`C'n`$ for all $`|M|\le n`$, including negative exponents. The root formula has bounded derivatives on the chosen branch. One can evaluate a logarithm near one, multiply by the integer $`M`$ and evaluate the exponential, carrying guard bits for the resulting phase and for summing $`R`$ terms. Rounding each intermediate power or the logarithm and final argument more finely than $`1/((n+1)^2(R+1)^2)`$ suffices up to interval-dependent factors. For powers, a relative error at an intermediate multiplication is propagated at most $`O(n)`$ times across the expanded product. Thus logarithmically many **bits of precision** in $`2nR`$ suffice with ordinary bounded-error elementary functions. This counts precision, not elementary bit operations. It assumes computable parameter bounds and control constants.

These perturbations change only the constant number of nearby grid steps that must be charged directly in the risk proof. The tail bound still applies outside them by boundedness and independence. A fixed nonvanishing systematic gate error as $`n,R`$ grow has no such guarantee.

## Interpretation and limits

The source sees a quantity that the shuffled receiver cannot reconstruct. The receiver sees a magnetization that depends jointly on that quantity and temperature. The comparison of a random phase with the magnetization extracts their relation. It is possible to implement the same statistics with classical processing of commuting pair measurements. The quantum content of the limit is that even unrestricted processing of the shuffled density operators cannot do better in order.

Three changes would lead to different experiments. A calibrated exchange removes the freedom to follow the constant-mean curve. A repeated hidden matching across shots may itself be learnable. A vanishing field or a temperature range reaching zero inverse temperature loses the positive slope of the generating function at one used for inversion. The constants here are not uniform in those limits.
