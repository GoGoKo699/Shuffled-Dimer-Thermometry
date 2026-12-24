# Shuffled dimer thermometry

**How much does a thermometer lose when we forget which spins were paired?** Prepare a tray of spin pairs in a known field. Measure every spin you like, even collectively, after mixing them. If the exchange energy is unknown, making the tray larger eventually buys no improvement in the *order* of the worst-case temperature error. Yet a single bit recorded before mixing restores the precision scaling of the fully labeled tray.

The useful bit says something about **how many pairs can carry magnetization**. A singlet contributes zero. A triplet has three possible field-axis projections, +1, 0 and −1. The receiver still has the sample and can measure its total magnetization. The bit helps separate the number of triplets from how strongly each is polarized.

## What changes with one bit?

Each of $`R`$ independent preparations contains $`n`$ thermal dimers. The pairing is erased by a fresh uniform permutation of all $`2n`$ spins. The magnetic field fixes the energy unit. Exchange can vary between preparations independently of the settings.

| Information available | Worst-case mean-square error in inverse temperature |
| --- | --- |
| Pair identities retained | $`\Theta(1/(nR))`$ |
| Shuffled sample alone | $`\Theta(1/R)`$ |
| Shuffled sample and one saved bit per preparation | $`\Theta(1/(nR))`$ for $`R\ge C\log(2n)`$ |

The bounds cover a fixed interval of positive inverse temperatures and a bounded unknown exchange in a fixed interval of positive length. The constants depend on these intervals. Even **one fixed unknown exchange** gives the lower bounds. The number of preparations needed for the one-bit rate really grows logarithmically. For every allowed one-bit procedure,

```math
\mathrm{risk}\ \ge\ \frac{c}{R}\max\{n^{-1},4^{-R}\}.
```

Thus one bit on one large tray cannot generally give a precise global estimate. The [theorem](science/model.md) also gives bounds below the logarithmic scale. The exact exponential constants are open.

## How to read the sample

1. Draw a phase and an interaction angle independently of the sample. A single probe qubit visits each known pair once, picks up a phase on its triplet sector and produces one binary outcome.
2. Shuffle the spins. Sum their field-axis projections.
3. Combine that sum with the recorded bit and the known settings. For each candidate temperature, [undo the conditional triplet statistics](science/decoder.md). Choose the candidate whose average complex signal comes closest to one.

The bit is a passive record. Pair access, a coherent sequence of $`n`$ controlled phases and the final magnetization measurement all count. The scheme needs no initial temperature estimate. It recovers the error **rate** without claiming identical constants or tolerance to fixed hardware noise.

## Read and reproduce

* [Scientific account](science/README.md) · [Why even a joint measurement is limited](science/converse.md) · [How the bit works](science/decoder.md) · [Control precision](science/resources.md)
* [Learning guide](learning/README.md) · [Worked tutorial](learning/TUTORIAL.md) · [30 milestones](learning/MILESTONES.md)
* [Prior work](references/RELATED_WORK.md) · [Bibliography](references/references.bib) · [Verification and expected output](verification/README.md)

With Python 3.10 or later and NumPy, run from the repository root

```sh
python3 -B examples/thermometer.py
python3 -B examples/check.py
```

The first command simulates a drifting exchange and estimates inverse temperature. The second compares small spin systems against direct enumeration of every shuffle.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
