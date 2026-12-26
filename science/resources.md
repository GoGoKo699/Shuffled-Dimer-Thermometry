# What one saved bit costs

[Experiment](model.md) · [Decoder proof](decoder.md) · [Sampled pairs](sampling.md) · [Numerical checks](../verification/README.md)

## Operational implementation

The source addresses the selected intact pairs before the permutation. Prepare one probe in the equal superposition of zero and one. For each selected pair, apply the following unitary controlled on probe state one.

```math
U_w=\Pi_s+e^{iw}\Pi_t,\qquad
\Pi_t=I-\Pi_s.
```

It acts on a spin pair in the singlet and triplet basis. One explicit implementation rotates the Bell basis to the computational basis by a CNOT followed by a Hadamard on the control. The singlet maps to the word 11. Apply phase $`w`$ to the probe's one state, undo it with a doubly controlled phase $`-w`$ when both transformed spins are one, then reverse the Bell transform. This uses a constant number of one-, two- and three-qubit gates per pair with arbitrary phase gates available. Rotations are specified by the setting, independent of the exchange Hamiltonian.

Apply the extra phase $`\phi`$ on the probe and measure it in the X basis. On a block with $`H`$ sampled triplets the two probe components have relative phase $`wH+\phi`$. The signed bit has mean $`\cos(wH+\phi)`$. Full access gives $`H=K`$. The input already has no coherence between count blocks. Each conditional Kraus operator acts as a scalar on a block, so discarding the bit leaves the input unchanged. This is the passive instrument assumed in the converse.

Per preparation this uses one clean probe, $`k`$ sequential controlled pair interactions, one binary measurement, then a sum of $`2n`$ ordinary spin projections after the shuffle. A uniform subset can be drawn by selecting a uniform integer below $`\binom nk`$ and decoding the subset in a fixed order. For a nontrivial choice, rejection from the next binary range costs fewer than $`2\lceil\log_2\binom nk\rceil`$ fair bits in expectation. The source handles these addresses locally. The decoder never needs the subset. The model assumes the probe can reach the selected pairs. Geometry, travel, decoherence and synthesis in a discrete fault-tolerant gate set are outside this cost. Alternatively one can measure each selected pair's singlet indicator and process the outcomes at the source using a counter. That procedure needs temporary storage for the count. Neither implementation sends that count.

## Precision and classical work

An independent choice among $`4Q`$ settings is recorded with each shot. This is a public control choice, distinct from the one sample-dependent bit. One may round $`Q`$ up to a power of two and use $`2+\log_2 Q`$ fair bits. The proof needs only the stated lower bound on $`Q`$. The magnetization takes $`2n+1`$ values. The receiver may store the $`R`$ records and scan a grid of order $`\sqrt{NR}`$ points, with $`O(R\sqrt{NR})`$ evaluations. Integer powers can be formed by repeated squaring with $`O(\log(2n))`$ complex multiplications. No query access to the original samples is needed after readout.

Here are sufficient, conservative precision requirements. Use the intended angles in the decoder. Suppose each effective controlled phase has an absolute angle error at most $`\epsilon/(k\sqrt R)`$ and the final phase has error at most $`\epsilon/\sqrt R`$. Keep these rotations diagonal in the specified basis. The actual total phase error is then at most $`2\epsilon/\sqrt R`$. Cosine is 1-Lipschitz, so the conditional bit mean changes by at most that much. The bounded multiplier in the [statistic](decoder.md) gives a uniform $`O(1/\sqrt R)`$ change in every population residual. Independent shot noise or deterministic preassigned errors satisfying those bounds are allowed. This claim excludes arbitrary cross-shot dependence.

The same tolerance suffices for absolute numerical error in each statistic. For example approximate the root to $`O(1/(n\sqrt R))`$. Its modulus is between $`e^{-C/n}`$ and $`e^{C/n}`$ by the logarithmic expansion. Along the short segment to the computed root, the derivative of $`z^M`$ is bounded by $`C'n`$ for all $`|M|\le n`$, including negative exponents. The root formula has bounded derivatives on the chosen branch. One can evaluate a logarithm near one, multiply by the integer $`M`$ and evaluate the exponential, carrying guard bits for the resulting phase and for summing $`R`$ terms. Rounding each intermediate power or the logarithm and final argument more finely than $`1/((n+1)^2(R+1)^2)`$ suffices up to interval-dependent factors. For powers, a relative error at an intermediate multiplication is propagated at most $`O(n)`$ times across the expanded product. Thus logarithmically many **bits of precision** in $`2nR`$ suffice with ordinary bounded-error elementary functions. This counts precision, not elementary bit operations. It assumes computable parameter bounds and control constants.

These perturbations change only the constant number of nearby grid steps that must be charged directly in the risk proof. The tail bound still applies outside them by boundedness and independence. A fixed nonvanishing systematic gate error as $`n,R`$ grow has no such guarantee.

## Computing the sampled correction

For the [sampled protocol](sampling.md), use $`Q=\lceil16\sqrt k\rceil`$ and $`N\le k`$. The angle seen by the inverse root in $`Y_b`$ is $`wk/n`$. The preceding phase-error bound still applies because the probe visits $`k`$ pairs and the correction itself uses only the intended settings and magnetization.

The finite sum for $`G_b`$ need not be evaluated at full degree. Its term bound is eventually geometric, uniformly in the candidate, sample size and magnetization. A cutoff

```math
J_*=\min\{n,\lceil C_0'\log(2R)\rceil\}
```

with an interval-dependent constant makes the omitted tail at most $`1/\sqrt R`$. At $`k=n`$ simply use one for the correction. Otherwise let $`V=At`$, $`d=D_b u_0-1`$ and $`\Delta=d^2-4`$ in the notation of the sampling proof. Write $`(n)_j=n(n-1)\cdots(n-j+1)`$ and $`(n)_0=1`$. Factor the summands as $`f_j h_j`$ with

```math
f_j=\frac{n^j V^j e_j}{(n)_j},
\qquad
h_j=\frac{j!}{n^j}[v^j]Z_b(u_0+v)^M .
```

The generating polynomial $`E(s)`$ of the centered entries obeys

```math
(1+(1-2r)s-r(1-r)s^2)E'
=-nr(1-r)sE .
```

Thus $`f_0=1`$, $`f_1=0`$ and for $`1\le j\lt n`$

```math
\begin{aligned}
f_{j+1}={}&-\frac{n}{(n-j)(j+1)}\\
&\times\big((1-2r)jV f_j+k(1-r)V^2 f_{j-1}\big).
\end{aligned}
```

For $`y(v)=Z_b(u_0+v)^M`$ and $`x=d+D_bv`$, logarithmic differentiation gives $`y'/y=MD_b/\sqrt{x^2-4}`$. Hence

```math
(x^2-4)y''+D_b x y'-M^2D_b^2 y=0 .
```

This identity remains valid for negative $`M`$. Start with $`h_0=Z_b(u_0)^M`$ and $`h_1=MD_b h_0/(n\sqrt\Delta)`$. Matching coefficients gives, for $`0\le j\le n-2`$,

```math
\begin{aligned}
\Delta h_{j+2}
={}&D_b^2\frac{M^2-j^2}{n^2}h_j\\
&-dD_b\frac{2j+1}{n}h_{j+1}.
\end{aligned}
```

The [implementation](../examples/sampled.py) accumulates these products with constant auxiliary storage per scalar evaluation. The work per shot and grid point is $`O(\log(2n)+J_*)`$ arithmetic operations including integer powers, with the same grid size as above. Keeping all terms costs $`O(n)`$ operations.

**Precision with the cutoff.** The coefficients of the second recurrence are bounded because the discriminant stays away from zero. Those in the first are bounded by $`C n/(n-j)`$ since $`k|V|^2\le c^2`$. The product of these extra factors through $`J_*-1`$ obeys

```math
\frac{n^{J_*}}{(n)_{J_*}}
\le\frac{J_*^{J_*}}{J_*!}\le e^{J_*}.
```

The first bound uses $`\binom nj\ge(n/j)^j`$. Therefore the exact iterates and the propagation of any additive step error are bounded by $`C_1^{J_*}`$ for some fixed $`C_1\gt1`$, using the maximum norm on two consecutive entries. This remains true for coefficient changes of absolute size at most one, with a larger constant. Subtracting the two perturbed recurrences shows that a uniform coefficient and step error $`\epsilon'`$ contributes at most $`\epsilon'`$ times a polynomial in $`R`$ to the sum, since $`J_*=O(\log(2R))`$. The initial powers and elementary coefficients require at most additional polynomial factors in $`n,R`$ by the root bounds above and $`n-j\ge1`$. Thus $`O(\log(2nR))`$ bits including guard bits suffice at the stated cutoff and residual tolerance. A fixed floating-point format and a full-degree computation at arbitrary tray size have no such guarantee.

## Interpretation and limits

The source sees a quantity that the shuffled receiver cannot reconstruct. The receiver sees a magnetization that depends jointly on that quantity and temperature. The comparison of a random phase with the magnetization extracts their relation. It is possible to implement the same statistics with classical processing of commuting pair measurements. The quantum content of the limit is that even unrestricted processing of the shuffled density operators cannot do better in order.

Three changes would lead to different experiments. A calibrated exchange removes the freedom to follow the constant-mean curve. A repeated hidden matching across shots may itself be learnable. A vanishing field or a temperature range reaching zero inverse temperature loses the positive slope of the generating function at one used for inversion. The constants here are not uniform in those limits.
