# Four spins, one missing count

[Milestones](MILESTONES.md) · [Source bridge](BRIDGE.md) · [Run the experiment](../verification/README.md)

## A zero that means two things

Take $`n=2`$ dimers, $`\beta=\log 2`$ and $`J=1`$. Multiply the one-pair Gibbs weights by two to obtain integers.

| Dimer state | Projection | Weight |
| --- | --- | --- |
| Singlet | 0 | 4 |
| Triplet down | −1 | 1 |
| Triplet zero | 0 | 2 |
| Triplet up | 1 | 4 |

The normalization is 11. The triplet probability is $`7/11`$ and a triplet has mean projection $`3/7`$. Their product gives mean projection $`3/11`$ per dimer.

Suppose the four spins yield $`M=0`$. The total weight is $`6^2+2(1)(4)=44`$. Two singlets account for 16. One singlet and one zero-projection triplet account for 16 more. The other 12 come from two triplets. All three triplet counts can produce the same magnetization.

Knowing just the *mean* magnetization is also insufficient. At $`\beta=\log 3`$ the mean projection of a triplet is $`8/13`$. Choose triplet probability $`39/88`$ and the product is again $`3/11`$. This is feasible when the exchange range includes $`J=\log(49/9)/\log 3`$. The distributions can still differ in their fluctuations. That is why comparing means alone cannot prove the limit.

## What a joint spin measurement adds

For the first tray the weights at projections zero, one and two are 44, 48 and 16, all divided by 121. The highest-weight probabilities for total spins zero, one and two are therefore

```math
(q_0,q_1,q_2)=\frac{1}{121}(20,40,16).
```

For instance, projection one includes weight 8 from spin two, leaving 40 in spin one. Within each sector a step down costs a factor $`1/2`$. Summing the resulting geometric strings gives sector weights $`20,70,31`$ out of 121. This is a direct normalization check on the [subtraction formula](../science/converse.md).

If we see spin one or two and keep only the top two projections, the chance of the lower one is $`1/3`$. This conditional probability is independent of the unknown exchange. Even many spins deliver only one such sector gap per tray.

## How the phase helps

Imagine momentarily that the tray contains exactly one triplet. At the true inverse temperature its conditional generating function is

```math
F(z)=\frac{z^{-1}+2+4z}{7}.
```

At an angle $`w`$ let the receiver choose the root near one satisfying $`F(z)=e^{iw}`$. Averaging the projection gives $`\mathbb E[z^M\mid K=1]=e^{iw}`$. Averaging the four probe phases with the signed outcome gives $`e^{-iw}`$. These factors multiply to one. With two triplets each factor is squared, and with two singlets both factors are already one.

The receiver can try this calculation for many candidate temperatures on **the same classical data**. Choosing the correct temperature makes the cancellation hold at every angle. A wrong one may appear plausible at a single angle because phase is periodic. The [random settings argument](../science/decoder.md) explains why the average over several angles exposes a false candidate.

## A check on the conclusion

If the probe were allowed to replace the spins, could we still conclude that its one-bit output can increase the number of candidate estimates by only a factor of two?

No. It could write an additional message into the surviving spins, for example by preparing a definite magnetization that encodes the count. The experiment explicitly forbids this. The [physical circuit](../science/resources.md) only correlates a probe with each existing count block. Its unconditioned action on a thermal sample leaves the density operator unchanged.
