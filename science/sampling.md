# A thermometer that visits only part of the tray

[Experiment and rates](model.md) · [Lower bound](converse.md) · [Full access](decoder.md) · [Implementation](resources.md)

Suppose a probe can visit $`k`$ of the $`n`$ pairs. It returns one bit. All spins then undergo the same hidden shuffle, including the ones the probe visited. The final magnetization $`M`$ contains the projections of every triplet, while the probe saw only a random fraction of them. The central problem is to correct for that mismatch without learning either count.

The resulting mean-square error has order $`1/(kR)`$ after $`C_0\log(2k)`$ preparations. We prove the upper bound here. The [converse](converse.md) even lets the receiver keep the sampled pairs with their labels when bounding the information they can supply.

## The two counts

Use the entire sampling budget. Let $`K`$ be the number of triplets on the tray and $`H`$ the number among the $`k`$ selected pairs. Given $`K`$,

```math
\Pr(H=h\mid K)
=\frac{\binom{K}{h}\binom{n-K}{k-h}}{\binom nk}.
```

Conditional on $`K`$, the triplet projections are independent of the occupied positions and of the random choice of pairs. Thus $`H`$ and $`M`$ are conditionally independent. Here and below the calculation is within a single shot at its actual exchange.

Choose resolution $`1\le N\le k`$ and a sufficiently small fixed $`c\gt0`$. Draw $`S`$ uniformly from the midpoints of $`Q=\lceil16\sqrt k\rceil`$ equal subintervals of the unit interval, and independently draw $`\phi`$ uniformly from the four quarter turns. Both settings are public. Write

```math
r=k/n,\quad w=cS\sqrt N/k,\quad
A=e^{iwr},\quad t=e^{-iw}-1 .
```

Set the signed bit $`B`$ to have conditional mean $`\cos(wH+\phi)`$. Record $`w,\phi,B,M`$. Write $`Z_b(u)`$ for the root near one of $`F_b(Z_b(u))=u`$, using the [triplet generating function](decoder.md). Explicitly,

```math
d=D_b u-1,\qquad
Z_b(u)=\frac{d+\sqrt{d^2-4}}{2e^b}.
```

Select the branch equal to one at $`u=1`$. Consider the signal at candidate inverse temperature $`b`$,

```math
Y_b=2 B e^{i\phi} Z_b(A)^M.
```

The four phases isolate $`e^{-iwH}`$. At the true inverse temperature the projection average gives $`A^K`$. Consequently

```math
\mathbb E[Y_\beta\mid K,S]
=\mathbb E[e^{-iw(H-rK)}\mid K,S]
=:P_K .
```

The phase average $`P_K`$ depends on the setting. For $`n=2,k=1,K=1`$ it equals $`\cos(w/2)`$. Subtracting one leaves a bias even with unlimited shots. The correction below uses the observed magnetization alone once the setting and candidate are fixed.

## An exact correction

Let $`[s^j]`$ denote a Taylor coefficient at zero. Define

```math
\begin{aligned}
u_0&=A(1+rt),\\
e_j&=[s^j](1+(1-r)s)^k(1-rs)^{n-k},\\
G_b(M)&=\sum_{j=0}^n
\frac{e_j(At)^j}{\binom nj}\,
[v^j]Z_b(u_0+v)^M .
\end{aligned}
```

Use the residual $`Y_b-G_b(M)`$. Its mean at truth is **zero for every total count and every setting S**. To see why, mark the sampled positions by ones and all others by zeros. The indicators $`I_1,\ldots,I_K`$ at the triplet positions are draws without replacement from this population. The product below contains one factor per triplet,

```math
A^K e^{-iwH}
=\prod_{\ell=1}^K\left(u_0+At(I_\ell-r)\right).
```

The expected product of any $`j`$ distinct centered indicators is $`e_j/\binom nj`$ by averaging over subsets. Expanding the product therefore gives

```math
P_K=\sum_{j=0}^K
\binom Kj u_0^{K-j}(At)^j \frac{e_j}{\binom nj}.
```

At $`b=\beta`$ the conditional expectation of $`Z_b(u_0+v)^M`$ is $`(u_0+v)^K`$. Its $`j`$th coefficient supplies precisely $`\binom Kj u_0^{K-j}`$ for $`j\le K`$ and zero thereafter. The magnetization has finite support, so the average and coefficient extraction commute. This proves

```math
\mathbb E[G_\beta(M)\mid K,S]=P_K .
```

At $`k=n`$ one has $`u_0=1`$ and $`e_j=0`$ for $`j\ge1`$. The correction becomes exactly one, recovering the [full-tray decoder](decoder.md).

## Why the coefficients stay usable

The statistic must be bounded even at atypical magnetizations and for small sampling fractions. The key is to center the population *before* expanding its product.

First, $`u_0`$ is the mean of $`e^{-iw(I-r)}`$ for a Bernoulli variable of mean $`r`$. The linear term cancels. Since $`|e^{ix}-1-ix|\le x^2/2`$ for real $`x`$,

```math
|u_0-1|\le w^2r(1-r)/2\le c^2/(2n).
```

The same argument gives $`|P_K-1|\le Cc^2`$. Indeed the variance of $`H`$ conditional on $`K`$ is at most $`k`$ by the nonpositive covariance of distinct draws. For $`n=1`$ the variance is zero.

Second, the centered entries have sum zero and sum of squares $`k(1-r)`$. The bound $`|1+x|\le\exp(\mathrm{Re}\,x+|x|^2/2)`$ controls their generating polynomial on every circle of radius $`\rho`$ by $`\exp(k\rho^2/2)`$. Cauchy's estimate at $`\rho=\sqrt{j/k}`$ gives

```math
|e_j|\le (e k/j)^{j/2},\qquad j\ge1.
```

Finally $`Z_b(u)`$ and its logarithm are analytic on a fixed neighborhood of $`u=1`$ and the compact temperature interval, including a small complex neighborhood of $`b`$. At $`u=1`$ the real discriminant is $`4\sinh^2 b`$, bounded away from zero, and the chosen root stays one there under continuation in $`b`$. Hence $`|\log Z_b(u)|\le C|u-1|`$ throughout a smaller neighborhood. With $`\delta,c`$ sufficiently small, Cauchy's estimate on $`|v|=\delta j/n`$ yields for $`1\le j\le n`$ and $`|M|\le n`$

```math
\left|[v^j]Z_b(u_0+v)^M\right|
\le e^{C c^2}(C' n/j)^j .
```

This uses $`n|u_0+v-1|\le c^2/2+\delta j`$. Now use $`\binom nj\ge(n/j)^j`$ and $`|t|\le c/\sqrt k`$. The absolute value of the $`j`$th summand in $`G_b`$ is bounded by

```math
e^{C c^2}(C''c/\sqrt j)^j .
```

The first-degree summand vanishes because $`e_1=0`$. The constant summand differs from one by $`O(c^2)`$ by the bound on $`u_0`$. Summing and using Cauchy's derivative bound on a fixed circle in $`b`$ for $`G_b-1`$ gives, uniformly,

```math
|G_b(M)-1|+|\partial_bG_b(M)|\le Cc^2 .
```

For real candidates the [inverse-root expansion](decoder.md) with angle $`wr`$ gives $`|Y_b|\le 2e^{Cc^2}`$, since $`n(wr)^2\le c^2`$. In particular neither term requires a cutoff on negative $`M`$.

## Why false temperatures separate

Put $`h=a_\beta/a_b-1`$ and $`D=c\sqrt N h`$. For any candidate define

```math
U_b=\left(F_\beta(Z_b(A))/A\right)^K .
```

Conditional independence gives $`\mathbb E[Y_b\mid K,S]=P_K U_b`$. Therefore the exact conditional mean of the residual is

```math
P_K(U_b-1)+
\mathbb E[G_\beta(M)-G_b(M)\mid K,S].
```

The logarithmic expansion in the [full-access proof](decoder.md) at angle $`wr=cS\sqrt N/n`$ gives $`U_b=e^{iSDK/n}+O(c^2|b-\beta|)`$. Since $`|P_K-1|\le Cc^2`$ and $`|e^{iSDK/n}-1|\le\min\{|D|,2\}`$, the conditional mean differs from $`e^{iSDK/n}-1`$ by at most

```math
Cc^2\left(\min\{|D|,2\}+|b-\beta|\right).
```

Both terms vanish on the diagonal, which is essential at large $`R`$. The projection slope gives $`|h|\asymp|b-\beta|`$.

* For $`|D|\le1`$, the projection onto the imaginary axis has absolute mean at least $`p_*|D|/4`$ before this perturbation, by averaging $`S`$ and $`K/n`$ as in the whole-tray proof. The perturbation is $`O(c|D|)`$ since $`N\ge1`$.
* For $`|D|\gt1`$, the event $`K/n\ge p_*/2`$ has probability at least $`p_*/2`$. On this event the continuous-setting real deficit $`1-\sin(x)/x`$ at $`x=DK/n`$ has a positive uniform lower bound. The midpoint error is at most $`|D|/(4Q)\le c\sup |h|/64`$ since $`N\le k`$. The additional perturbation is $`O(c^2)`$.

Choose $`c`$ small enough for both bounds and the analytic neighborhoods above. The comparison holds for each exchange with common signs in the indicated components, so it survives averaging over shots. The triangle inequality gives the matching upper bound. Thus

```math
\left|\frac1R\sum_{s=1}^R
\mathbb E_s[Y_b-G_b(M)]\right|
\asymp \min\{\sqrt N\,|b-\beta|,1\}.
```

## From the corrected signal to risk

Minimize the absolute average residual on the [same grid](decoder.md) of $`\lceil |I|\sqrt{NR}\rceil`$ intervals. The concentration and summation argument there uses only independent bounded observations and the last separation estimate. It gives risk at most

```math
C/(NR)+C\sqrt{NR}\,e^{-\kappa R}.
```

Taking $`N=\min\{k,e^{\alpha R}\}`$ with $`0\lt\alpha\lt\kappa`$ gives $`C/(kR)+C e^{-\gamma R}`$ for some positive $`\gamma`$. Together with the two [lower bounds](converse.md) this proves the [sampling theorem](model.md). The [implementation](resources.md) evaluates the correction by short recurrences at the accuracy needed for this risk.
