# What a shuffled sample contains

[Science map](README.md) · [Converse](converse.md) · [One-bit protocol](decoder.md) · [Sampling proof](sampling.md)

## Experiment

Set Boltzmann's constant and the known Zeeman splitting to one. Each spin is a spin half, with operators equal to the Pauli matrices divided by two. On one dimer write $`X=S_1^z+S_2^z`$. The Hamiltonian is

```math
H_J=J\,\mathbf S_1\cdot\mathbf S_2-X
    =J/4-J\Pi_s-X,
```

where $`\Pi_s`$ projects onto the singlet. Dropping the scalar shift gives this Gibbs law.

| Level | Projection | Relative weight |
| --- | --- | --- |
| Singlet | 0 | $`e^{\beta J}`$ |
| Triplet | $`m=-1,0,1`$ | $`e^{\beta m}`$ per level |

The common inverse temperature lies in a known interval $`I=[b_0,b_1]`$ with $`0\lt b_0\lt b_1\lt\infty`$. The unknown exchange belongs to a known bounded closed interval of positive length. Each of $`R`$ independent shots supplies $`n`$ independent identical dimers at exchange $`J_r`$. The entire sequence of exchanges is fixed before the independent random settings are drawn. A constant unknown exchange is allowed. All parameter bounds are known to the procedure, but no exchange values are supplied. The apparatus cannot vary the field or request a second readout of the original labeled sample.

In a shot, $`K`$ counts triplets and $`M`$ sums all projections. Write

```math
D_b=1+2\cosh b,\qquad
p=\frac{D_\beta}{D_\beta+e^{\beta J}},\qquad
a_b=\frac{2\sinh b}{D_b}.
```

Then $`K`$ is binomial with parameters $`n,p`$. Conditional on $`K=q`$, the law of $`M`$ is the sum of $`q`$ independent projections with weights $`e^{\beta m}/D_\beta`$. In particular

```math
\mathbb E[M\mid K]=K a_\beta,\qquad
\mu=\mathbb E[M]/n=p a_\beta.
```

Both $`p`$ and $`1-p`$ have positive lower bounds. The derivative $`a'_b`$ is the variance of a triplet projection. It is positive and bounded away from zero on $`I`$. Denote the minimum allowed $`p`$ by $`p_*`$.

## Three kinds of access

* **Labeled.** The receiver gets the original dimers with known pairing.
* **Shuffled.** Each preparation undergoes an independent uniform hidden permutation of all individual spins. All spins remain available. No external reference stores the permutation.
* **One bit with a sampling budget.** Before each shuffle the source may sample up to $`k`$ intact pairs uniformly without replacement, $`1\le k\le n`$. The sample size and settings are independent of the tray. Let $`H`$ count triplets in this subset. Given the settings, use a parameter-independent binary kernel of $`H`$. It reweights the Gibbs blocks of this sampled count and leaves states within each block unchanged. The receiver gets the bit and the entire shuffled sample. The subset carries no data about the new positions. At $`k=n`$ the source can use $`H=K`$, the count in the original full-tray protocol.

The third rule defines a **passive** measurement. The source cannot replace spins, rotate within a count block, preserve a label through the shuffle, or communicate through timing, settings or other records. Each shot uses its own binary kernel with independent public settings and no other information passed from the source. Discarding the bit restores the shuffled Gibbs sample. The [Ramsey circuit](resources.md) implements the rule on these inputs. Receivers may perform arbitrary joint quantum measurements. The attaining one-bit procedure measures just the total projection after mixing.

## Global risk theorem

Let $`\mathcal R`$ be the infimum over permitted procedures of the supremum over $`\beta,J_1,\dots,J_R`$ of $`\mathbb E[(\widehat\beta-\beta)^2]`$. The expectation includes sampling, setting, measurement and shuffle randomness. For integers $`n,R\ge1`$ the labeled and shuffled risks are

```math
\mathcal R_{\rm lab}\asymp\frac{1}{nR},
\qquad
\mathcal R_0\asymp\frac{1}{R}.
```

With one bit per shot and at most $`k`$ sampled pairs per shot,

```math
\frac{c_1}{R}\max\{k^{-1},4^{-R}\}
\le \mathcal R_1(k)
\le \frac{C}{kR}+C e^{-\gamma R}.
```

Positive constants depend only on the fixed parameter intervals. The lower bounds hold even with a single unknown exchange fixed across all shots. The upper bounds allow the entire preassigned exchange sequence above. Bounded derivatives of inversion in both directions give the same orders for temperature itself. A zero sampling budget provides only a data-independent bit and gives the shuffled risk.

In particular $`R\ge C_0\log(2k)`$ suffices for risk $`\Theta(1/(kR))`$. Reaching this order up to a fixed factor requires $`R\ge(\log_2 k)/2-O(1)`$. The optimal exponential constants for short records remain open. All logs without a base are natural.

**How many pairs does labeled precision require?** Even if one measures all the surviving spins together, achieving $`O(1/(nR))`$ requires $`k=\Omega(n)`$. For $`R\ge C_0\log(2n)`$ any fixed positive fraction of the original pairs suffices. For instance sampling around $`\sqrt n`$ pairs gives risk of order $`1/(\sqrt n R)`$ in this many-shot regime. The bit budget is identical in these examples.

### Benchmark with labels

Measure singlet versus triplet and the projection of each dimer jointly. Divide the pooled magnetization by the pooled triplet count and project the ratio onto $`a(I)`$ before applying $`a^{-1}`$. Use any point in $`I`$ for a zero denominator. Conditional on all counts the unprojected ratio has mean $`a_\beta`$ and variance at most the reciprocal total count when positive. Except with probability exponentially small in $`nR`$, the total is at least $`np_* R/2`$ by the bounded-sum tail inequality. Lipschitz inversion gives the upper bound.

For the lower bound fix an interior exchange. All the states commute in the same pair basis. The log partition function has bounded second derivative, the energy variance, so the relative entropy between two nearby one-pair laws is at most a constant times their squared inverse-temperature difference. Choose interior inverse temperatures separated by a small constant times $`1/\sqrt{nR}`$. Additivity and Pinsker's inequality keep total variation below one half. A closer-point test from any estimate incurs squared error at least one quarter of the squared spacing on a wrong decision. This proves the lower bound even with labels. The same bound transfers by simulation to both other experiments.

The [reduced experiment](converse.md) gives the converse. The [whole-tray decoder](decoder.md) supplies the inverse root and the estimation argument. The [sampling proof](sampling.md) identifies and cancels the extra fluctuations introduced by partial access.
