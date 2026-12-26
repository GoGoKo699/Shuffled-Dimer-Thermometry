# A single bit from the full tray

[Model](model.md) · [Lower bounds](converse.md) · [Sampling proof](sampling.md) · [Circuit and precision](resources.md)

The encoder knows which spins are paired. It does not know the temperature, the exchange or the eventual magnetization. Its job is to supply a reference for the fluctuating number of triplets. An ordinary threshold on that count can saturate far from a nominal operating point. Instead we measure one randomly chosen component of a phase and compare it to a function of the measured magnetization.

## One preparation

Choose a resolution parameter $`1\le N\le n`$. Usually $`N=n`$. At the end we reduce $`N`$ if there are too few shots to resolve the phase globally. Use all $`n`$ pairs either way.

1. Choose $`S`$ uniformly from the midpoints of $`Q=\lceil16\sqrt n\rceil`$ equal subdivisions of the unit interval. Independently draw $`\phi`$ uniformly from $`0,\pi/2,\pi,3\pi/2`$. Use fresh public draws each shot.
2. Set $`w=c S\sqrt N/n`$ with a sufficiently small positive constant $`c`$ depending only on the parameter ranges. Record $`B\in\{-1,1\}`$ with conditional mean $`\cos(wK+\phi)`$. The [circuit](resources.md) does this without storing $`K`$.
3. After the shuffle, measure $`M`$. Keep $`w,\phi,B,M`$.

For a candidate $`b\in I`$ introduce the triplet generating function

```math
F_b(z)=\frac{e^{-b}z^{-1}+1+e^b z}{D_b}.
```

Choose $`z_b=z_b(w)`$ near one with $`F_b(z_b)=e^{iw}`$. An explicit solution is

```math
u=D_b e^{iw}-1,\qquad
z_b=\frac{u+\sqrt{u^2-4}}{2e^b}.
```

At zero angle use the positive square root and continue that branch. Since $`b_0\gt0`$, the discriminant stays away from zero and the branch cut for sufficiently small angles uniformly on the interval. Define the complex statistic

```math
T_b=2 B e^{i\phi} z_b^M.
```

The quarter phases give $`\mathbb E[2B e^{i\phi}\mid K,M,S]=e^{-iwK}`$. Conditional on $`K`$, the magnetization generating function is $`F_\beta(z)^K`$. Therefore

```math
\mathbb E[T_b\mid K,S]
=\left(e^{-iw}F_\beta(z_b)\right)^K.
```

At $`b=\beta`$ this equals **one for every count and setting S**. The cancellation is exact even when exchange changes between shots. The modulus of the inverse root matters. Replacing it by a phase based only on the triplet mean neglects the spread of the individual projections.

## Uniform separation

Let $`m_b`$ be the average of the $`R`$ expectations of $`T_b`$ under the actual exchanges. We show that the observations are bounded and

```math
|m_b-1|\asymp \min\{\sqrt N\,|b-\beta|,1\}.
```

All constants are independent of sample sizes and the exchange sequence. Analytic logarithms near one give

```math
\begin{aligned}
\log z_b &= iw/a_b+O(w^2),\\
\log F_\beta(z_b)-iw
&=iw h+O(|\beta-b|w^2),\\
h&=a_\beta/a_b-1.
\end{aligned}
```

For the second line, the remainder after removing the constant and linear terms vanishes identically on the diagonal $`\beta=b`$. Its second angle derivative has a bounded temperature derivative on a common compact neighborhood. Taylor's formula and the mean value theorem give the stated extra factor. Since $`n w^2\le c^2`$, even negative exponents $`M`$ give $`|T_b|\le 2e^{C c^2}`$. Also $`|h|\asymp|b-\beta|`$.

For the next expectation, choose a shot index uniformly, then draw its count and setting. Set $`D=c\sqrt N h`$. The conditional identity and $`|e^u-1|\le |u|e^{|u|}`$ yield

```math
\left|m_b-\mathbb E e^{i S D K/n}\right|
\le C c^2|\beta-b|.
```

This proves the desired upper bound by the triangle inequality. Two different components of the signal give the lower bound.

**Nearby candidates.** If $`|D|\le1`$, all the imaginary parts have the sign of $`D`$. Using $`|\sin x|\ge |x|/2`$ on that range, independence and $`\mathbb E S=1/2`$, the absolute average imaginary part is at least $`|D|p_*/4`$. The error above is smaller than half this bound for small enough $`c`$. Since $`N\ge1`$, this choice is uniform.

**Distant candidates.** Suppose $`|D|\gt1`$. For a continuous uniform setting, the mean real deficit at count $`K`$ would equal

```math
1-\frac{\sin x}{x},\qquad x=D K/n,
```

with value zero at zero. On $`|x|\ge p_*/2`$ it is bounded below by some $`\eta\gt0`$ by continuity, strict positivity and its limit one. Since $`K/n\le1`$ and its mean is at least $`p_*`$, the event $`K/n\ge p_*/2`$ has probability at least $`p_*/2`$. The midpoint average of $`\cos(Sx)`$ differs from the integral by at most $`|x|/(4Q)`$ by its Lipschitz bound. This is at most $`c\sup |h|/64`$. Choose $`c`$ so that this discretization error and the logarithm error together are below $`\eta p_*/4`$. The real deficit remains uniformly positive.

To choose the scale from known ranges, first restrict the angle so that the discriminant has positive real part and both logarithms stay on their branches near one. On this compact box, a bound on the mixed derivative above supplies the remainder constant. Use the minimum slope and maximum polarization to bound the ratio of the absolute value of h to the parameter distance from below. Halve the angle cap until both error comparisons hold. For the sinc bound one may minimize on the closed interval from half the minimum triplet probability to two, then use the lower bound one half beyond two.

This argument gives a single choice of angle scale over the whole rectangle. Neither cancellation uses a distributional model for exchange. Independence of the chosen settings from the exchange is essential to both averages.

## From a signal to squared risk

Divide $`I`$ into $`\lceil |I|\sqrt{NR}\rceil`$ equal intervals. At the grid points minimize the modulus of the sample mean of $`T_b`$ minus one. Break ties toward the lower candidate. The mesh is comparable to $`1/\sqrt{NR}`$ with constants allowed to depend on $`I`$.

The closest grid point has population residual at most $`C/\sqrt R`$. A point $`j`$ grid steps from it has population residual at least $`c_1\min\{j/\sqrt R,1\}`$ for $`j\ge2`$. For sufficiently large $`R`$ and $`j`$ beyond a fixed constant, winning against the nearest point requires a deviation at one of those two candidates of at least a constant times $`\min\{j/\sqrt R,1\}`$. Apply Hoeffding's inequality to real and imaginary parts of the bounded independent shots. The two candidates need not be independent. The chance this point wins is at most

```math
C\exp[-\kappa\min\{j^2,R\}].
```

For $`j\le\sqrt R`$, sum this tail times $`C(j+1)^2/(NR)`$, counting at most two grid points at a given distance. The finitely many closest points contribute $`O(1/(NR))`$ directly. For farther candidates charge the squared diameter of $`I`$ and count the grid points. Increasing the constant covers small $`R`$ as well. The risk is at most

```math
\frac{C}{NR}+C\sqrt{NR}\,e^{-\kappa R}.
```

**Many shots.** Taking $`N=n`$ gives the labeled rate when $`R\ge C_0\log(2n)`$ for sufficiently large $`C_0`$. The polynomial factor in $`R`$ is absorbed by the exponential.

**All shot counts.** To avoid an enormous grid when little data are available, use $`N=\min\{n,e^{\alpha R}\}`$ with a fixed $`0\lt\alpha\lt\kappa`$. The tail is then at most $`C e^{-\gamma R}`$ for some $`\gamma\gt0`$, and the first term is at most $`C/(nR)+C e^{-\alpha R}/R`$. This proves the [global upper bound](model.md) after reducing $`\gamma`$ if necessary. The [converse](converse.md) excludes eliminating the exponential term uniformly.
