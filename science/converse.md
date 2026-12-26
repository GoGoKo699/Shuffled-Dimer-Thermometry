# Why collective readout cannot recover the missing information

[Model and theorem](model.md) · [One-bit protocol](decoder.md) · [Sampled pairs](sampling.md)

A large magnetization can mean that many dimers are triplets or that each triplet is strongly polarized. We will vary exchange with temperature to keep that mean fixed. The main difficulty is to bound what **all** the residual quantum fluctuations can reveal.

## Reduction to two integers

Let $`L`$ label total spin, so the collective spin squared has eigenvalue $`L(L+1)`$. The spin-half tensor power splits into spin spaces indexed by $`l=0,\ldots,n`$ and corresponding multiplicity spaces. By [Schur–Weyl duality](../references/RELATED_WORK.md), averaging all permutations depolarizes each multiplicity space and removes coherence between inequivalent sectors.

Before the field factor $`e^{\beta M}`$ is applied, the exchange Gibbs operator is invariant under collective rotations. So is every fixed-count restriction. After permutation averaging it is scalar on each whole spin sector by irreducibility. The field factor commutes with permutations and restores the weight $`e^{\beta m}`$ at projection $`m`$. Thus all the output states, including the unnormalized states for each permitted bit, commute in a common basis. Given $`L,M`$ the remaining multiplicity is uniformly mixed. Measuring those integers on each shot, and reading any classical records, simulates every joint measurement by a parameter-independent randomization.

Write $`P_j=\Pr(M=j)`$ and $`t=e^{-\beta}`$. If the probability of one sector at its highest projection is $`q_l`$, then for $`j\ge0`$,

```math
P_j=\sum_{l\ge j}t^{l-j}q_l,\qquad
q_l=P_l-tP_{l+1}.
```

Take $`P_{n+1}=0`$. The joint probability at $`l,m`$ is $`t^{l-m}q_l`$ for $`-l\le m\le l`$. The same subtraction works within each count block, including a block fixed by the sampled count. Fixing which pairs are sampled preserves the rotational invariance of the field-free weight. Equivalently, after the full shuffle, any two arrangements with the same total triplet count give the same conditional state. Averaging a partial count kernel over its hypergeometric law therefore gives a kernel of the total count. It prevents counting the higher spins twice.

### A thermometer that survives mixing

Given $`L=l`$ the gap $`G=l-M`$ has weights $`t^g`$ on $`0\le g\le 2l`$, regardless of exchange. Keep shots with $`L\ge1`$ and $`G`$ equal to zero or one. The selection probability is at least $`\mu(1-t)`$ since $`n\Pr(L\ge1)\ge\mathbb E M`$. Among selected shots the probability of one is $`t/(1+t)`$. Estimate it by its frequency, clip to its allowed range and invert. Use the midpoint of $`I`$ if there are no selected shots. Conditional on the selection indicators the retained bits are independent with this common parameter. The count argument from the [labeled benchmark](model.md) gives risk $`O(1/R)`$.

## Holding the mean fixed

Pick an interior pair of parameters. On a closed interval $`I_0`$ of positive length around that inverse temperature, vary exchange to maintain $`p=\mu/a_\beta`$. This is possible because

```math
J(\beta)=\beta^{-1}\log\!\left[D_\beta(1-p)/p\right]
```

is smooth there. Use this same exchange on every shot at each parameter point. Dots below mean derivatives along this curve. We prove that the one-shot Fisher information in $`L,M`$ stays bounded uniformly in $`n`$. Holding $`J`$ fixed while differentiating would test a different direction.

### First bound the information in magnetization

Let $`u`$ be the one-dimer law on $`-1,0,1`$, in that order. All three probabilities are uniformly positive. Normalization and constant mean give $`\dot u=d(1,-2,1)`$ with bounded coefficient $`d`$. The derivative is a second difference. This removes the first-order fluctuation that would normally accumulate across the sample.

For clarity, let $`*`$ denote convolution, $`A=\delta_0-\delta_{-1}`$, $`B=\delta_1-\delta_0`$ and $`V=\delta_{-1}-2\delta_0+\delta_1`$. Multiplying the three-term polynomials gives

```math
u*V=u_- A*A+u_0 A*B+u_+ B*B.
```

Define centered functions $`f(x)=A(x)/u(x)`$ and $`g(x)=B(x)/u(x)`$. For independent one-pair projections $`X_i`$ form

```math
H(x,y)=u_- f(x)f(y)+u_0 f(x)g(y)+u_+ g(x)g(y).
```

For $`n\ge2`$ the score $`\dot P_M/P_M`$ equals the conditional expectation given $`M`$ of

```math
W=\frac{nd}{n(n-1)}\sum_{i\ne j} H(X_i,X_j).
```

Indeed, for each ordered pair, weighting the event $`M=m`$ by its kernel gives the coefficient at $`m`$ of $`u^{*(n-2)}*u*V`$. Multiplying by $`nd`$ differentiates the entire sum law. Each kernel has zero mean conditional on either argument. In the variance expansion only identical and reversed pairs survive. The kernels are bounded, so $`\mathbb E W^2=O(1)`$. Conditional expectation can only reduce the second moment. With the finite case $`n=1`$ included, this proves

```math
\sum_j\dot P_j^2/P_j\le C.
```

### Control the subtraction between adjacent projections

Small differences of probabilities may have large scores. Here a coefficient identity controls cancellation at all macroscopic spins. Put $`A_0=1+e^{\beta J}`$ and let $`d_j^{(n)}`$ be the coefficient of $`z^j`$ in

```math
(A_0+z+z^{-1})^n.
```

These are the magnetization weights with the field removed, so $`tP_{l+1}/P_l=d_{l+1}^{(n)}/d_l^{(n)}`$. Write $`v_j=d_j^{(n-1)}`$, using zero outside the support. Symmetry and monotonicity away from zero hold by induction starting at a unit mass. Indeed for $`l\ge0`$ the difference between consecutive coefficients is

```math
\begin{aligned}
d_l^{(n)}-d_{l+1}^{(n)}
&=v_{l-1}-v_{l+1}\\
&\quad +(A_0-1)(v_l-v_{l+1})\\
&\quad +v_{l+1}-v_{l+2}.
\end{aligned}
```

Each term is nonnegative, including at zero by symmetry. Applying $`z\,d/dz`$ to the polynomial gives $`v_{l-1}-v_{l+1}=(l/n)d_l^{(n)}`$. Hence

```math
q_l\ge (l/n)P_l.
```

For $`l\ge \mu n/2`$ this makes $`q_l`$ comparable to $`P_l`$. Differentiate the subtraction to get $`\dot q_l=\dot P_l-t\dot P_{l+1}+tP_{l+1}`$. Since $`tP_{l+1}\le P_l`$, summing the squared derivative divided by $`q_l`$ costs at most a constant times the magnetization information plus one. For example, $`t^2\dot P_{l+1}^2/P_l\le t\dot P_{l+1}^2/P_{l+1}`$ when the next mass is positive. The endpoint term vanishes. The joint score is $`\dot q_l/q_l-G`$. Summing over gaps costs only uniformly bounded geometric sums of orders zero and two.

For lower spins, $`L\ge M`$ and the bounded independent projections have mean sum $`n\mu`$. Thus $`\Pr(L\lt n\mu/2)\le e^{-c n}`$. Every joint score is bounded by $`Cn`$ because it is the conditional mean of a sum of bounded labeled scores under a fixed measurement channel. The rare region contributes at most $`C n^2 e^{-cn}`$. This proves the asserted one-shot information bound. It covers measurements of all spins, including any information about temperature carried by the probabilities of the spin sectors themselves.

## From a local bound to global risk

Let $`y`$ be the full list of spin sectors and projections over $`R`$ shots on the fixed-mean curve, with mass $`p_b(y)`$ at inverse temperature $`b`$. Its information is at most $`CR`$ by independence. The integrated likelihood envelope satisfies

```math
\begin{aligned}
\sum_y\sup_{b\in I_0}p_b(y)
&\le 1+\int_{I_0}\sum_y|\partial_b p_b(y)|\,db\\
&\le 1+|I_0|\sqrt{CR}.
\end{aligned}
```

The last inequality is Cauchy–Schwarz with weights $`p_b(y)`$. Freeze the public settings. A transcript with at most $`B`$ possible values gives at most $`B`$ candidate estimates per $`y`$ after fixing the decoder's independent randomness. Each joint mass of $`y`$ and one transcript is at most $`p_b(y)`$, since forgetting the passive record returns the original experiment. Integrating against the uniform prior on $`I_0`$, success within $`\epsilon`$ is at most

```math
\frac{2\epsilon B}{|I_0|}\big(1+|I_0|\sqrt{CR}\big).
```

This bound also holds after averaging over settings and decoder randomness. Choose $`\epsilon=c/(B\sqrt R)`$ so success is at most one half. The worst-case squared risk is at least $`\epsilon^2/2`$. Taking $`B=1`$ proves the untagged converse. Taking $`B=2^R`$ proves the term $`c_1 4^{-R}/R`$ in the [one-bit lower bound](model.md) for every sampling budget. No local unbiasedness or regularity of the estimator is required.

For a single shot with the **full count available at the source** and $`B`$ possible symbols, the risk has order $`n^{-1}+B^{-2}`$. To see the upper bound, quantize $`K/n`$ into $`B`$ equal bins. Clip the midpoint from below at $`p_*/2`$, divide $`M/n`$ by that value and invert the clipped polarization as before. On $`K/n\ge p_*/2`$ quantization changes polarization by $`O(1/B)`$ since $`|M|\le K`$. The complement has exponentially small probability. This explains why a binary indication of triplet number by itself is insufficient on one large sample.

## Why sampling fewer pairs has a price

Give the receiver more information on each shot. Supply $`k`$ labeled dimers and, independently, the remaining $`n-k`$ dimers with their spins shuffled. This suffices to simulate every allowed sampled procedure. Exchangeability lets us take the sampled pairs first, padding with unused labeled pairs if necessary. Random labels and a random ordering can be supplied independently. Apply the specified binary kernel on the sampled count, then uniformly shuffle *all* spins. Composing the earlier partial shuffle with this fresh full one gives the required uniform shuffle. The simulation preserves the joint law of the bit and the surviving quantum state.

On the fixed-mean curve the four labeled probabilities are smooth and uniformly positive on $`I_0`$. Their one-pair information is bounded. The remainder contributes bounded information by the spin argument above, even when its size grows. An empty remainder contributes zero. The enlarged experiment has a fixed common eigenbasis, so over $`R`$ preparations its classical information is at most $`CR(k+1)`$. Parameter-independent measurements or simulations cannot improve a test on the full eigenvalue record.

For its law $`P_b`$, the squared Euclidean norm of the derivative of $`\sqrt{P_b}`$ equals a quarter of that information. Zero masses outside the fixed support may be dropped. Integrating this derivative along a short segment in $`I_0`$ gives

```math
\begin{aligned}
\mathrm{TV}(P_b,P_{b+h})
&\le \|\sqrt{P_b}-\sqrt{P_{b+h}}\|_2\\
&\le |h|\sqrt{CR(k+1)}/2 .
\end{aligned}
```

The first inequality follows by factoring each difference of masses and applying Cauchy–Schwarz. Take $`h=c_2/\sqrt{kR}`$ for a small fixed positive $`c_2`$. Both parameters fit in the interval and total variation is at most one half. Even an optimal equal-prior test errs with probability at least one quarter. Choosing the parameter closer to the estimated inverse temperature costs at least $`h^2/4`$ in squared error on each mistake. Thus the risk is at least $`c_2^2/(16kR)`$. Combining with the transcript bound gives both terms of the [sampling converse](model.md).
