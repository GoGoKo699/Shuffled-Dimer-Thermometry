# What a shuffled sample contains

[Science map](README.md) · [Converse](converse.md) · [One-bit protocol](decoder.md)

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

Then $`K`$ is binomial with parameters $`n,p`$. Conditional on $`K=k`$, the law of $`M`$ is the sum of $`k`$ independent projections with weights $`e^{\beta m}/D_\beta`$. In particular

```math
\mathbb E[M\mid K]=K a_\beta,\qquad
\mu=\mathbb E[M]/n=p a_\beta.
```

Both $`p`$ and $`1-p`$ have positive lower bounds. The derivative $`a'_b`$ is the variance of a triplet projection. It is positive and bounded away from zero on $`I`$. Denote the minimum allowed $`p`$ by $`p_*`$.

## Three kinds of access

* **Labeled.** The receiver gets the original dimers with known pairing.
* **Shuffled.** Each preparation undergoes an independent uniform hidden permutation of all individual spins. All spins remain available. No external reference stores the permutation.
* **One bit.** Before each shuffle, the source may copy a classical binary statistic of $`K`$ to a record. Given an independent public setting and $`K=k`$, use an arbitrary parameter-independent binary kernel. Each count block of the input is simply reweighted by this probability. The source cannot replace spins, rotate within blocks, or communicate through timing or other settings. The receiver gets the bit as well as the shuffled sample.

The third rule defines a **passive** measurement. Even preserving the numerical value of $`K`$ would be too weak a restriction if the apparatus could also write a message into the spins. The [Ramsey circuit](resources.md) implements the stipulated instrument on the Gibbs inputs. All receivers may use arbitrary joint quantum measurements over all available systems. The achievable one-bit procedure uses only the field-axis total after mixing.

## Global risk theorem

For each experiment let $`\mathcal R`$ be the infimum over allowed procedures of the supremum over $`\beta,J_1,\dots,J_R`$ of $`\mathbb E[(\widehat\beta-\beta)^2]`$. The expectation includes measurement, setting and shuffle randomness. For integers $`n,R\ge1`$,

```math
\mathcal R_{\rm lab}\asymp\frac{1}{nR},
\qquad
\mathcal R_0\asymp\frac{1}{R},
```

```math
\frac{c}{R}\max\{n^{-1},4^{-R}\}
\le \mathcal R_1
\le \frac{C}{nR}+C e^{-\gamma R}.
```

Positive constants depend only on the fixed parameter intervals. Subscripts 0 and 1 count saved bits per shot. The lower bounds hold even with one fixed unknown exchange. The upper bounds allow the whole sequence above. The same orders apply to temperature itself by the bounded derivatives of inversion on the compact interval.

Consequently $`R\ge C_0\log(2n)`$ suffices to recover the labeled rate. Achieving that rate up to a fixed factor requires $`R\ge(\log_2 n)/2-O(1)`$. The exponential constants in the bounds need not coincide. All logarithms without a base are natural.

### Benchmark with labels

Measure singlet versus triplet and the projection of each dimer jointly. Divide the pooled magnetization by the pooled triplet count and project the ratio onto $`a(I)`$ before applying $`a^{-1}`$. Use any point in $`I`$ for a zero denominator. Conditional on all counts the unprojected ratio has mean $`a_\beta`$ and variance at most the reciprocal total count when positive. Except with probability exponentially small in $`nR`$, the total is at least $`np_* R/2`$ by the bounded-sum tail inequality. Lipschitz inversion gives the upper bound.

For the lower bound fix an interior exchange. All the states commute in the same pair basis. The log partition function has bounded second derivative, the energy variance, so the relative entropy between two nearby one-pair laws is at most a constant times their squared inverse-temperature difference. Choose interior inverse temperatures separated by a small constant times $`1/\sqrt{nR}`$. Additivity and Pinsker's inequality keep total variation below one half. A closer-point test from any estimate incurs squared error at least one quarter of the squared spacing on a wrong decision. This proves the lower bound even with labels. The same bound transfers by simulation to both other experiments.

The remaining bounds follow from [the reduced experiment](converse.md) and [the global decoder](decoder.md).
