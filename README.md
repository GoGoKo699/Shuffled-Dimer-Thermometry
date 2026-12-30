# Shuffled dimer thermometry

**How many pairs must a thermometer inspect before their labels disappear?** A tray contains $`n`$ thermal spin pairs in a known field with an unknown exchange energy. A probe may visit $`k`$ intact pairs and save one bit. A fresh random shuffle then hides all the pairings. The receiver keeps every spin.

With enough preparations, the worst-case mean-square error scales inversely with the number of pairs the probe **visited**. Inspecting a fixed fraction of the pairs restores the labeled precision rate. Inspecting a vanishing fraction cannot do so, even with a joint measurement on all the shuffled spins.

The useful bit says something about **how many pairs can carry magnetization**. A singlet contributes zero. A triplet has three possible field-axis projections, +1, 0 and −1. The receiver measures total magnetization. The bit helps separate the prevalence of triplets from how strongly each is polarized.


**[How long should the probe visit the tray?](science/dephasing.md)** — For known dephasing γ per pair, the effective number of visits is b = min{k, 1+1/γ}. Once the budget reaches that scale, longer coherent tours cannot improve the minimax order.

## What changes with pair access?

Each of $`R`$ independent preparations undergoes its own uniform permutation of all $`2n`$ spins. The magnetic field fixes the energy unit. The exchange sequence can vary and is fixed before the random settings are chosen.

| Information available | Worst-case mean-square error in inverse temperature |
| --- | --- |
| Pair identities retained | $`\Theta(1/(nR))`$ |
| Shuffled sample alone | $`\Theta(1/R)`$ |
| One bit from $`k`$ pairs plus all shuffled spins | $`\Theta(1/(kR))`$ for $`R\ge C_0\log(2k)`$ |

The bounds cover a fixed interval of positive inverse temperatures and a bounded unknown exchange in a fixed interval of positive length. Even **one fixed unknown exchange** gives the lower bounds. For $`1\le k\le n`$, the [minimax risk](science/model.md) at any shot count obeys

```math
\frac{c_1}{R}\max\{k^{-1},4^{-R}\}
\le\mathcal R_1(k)
\le \frac{C}{kR}+C e^{-\gamma R}.
```

The transcript term forces logarithmically many shots to reach the $`1/(kR)`$ rate as $`k`$ grows. The sharp threshold constant is open. The choice $`k=n`$ recovers the whole-tray one-bit result.

## How to read the sample

1. Select $`k`$ pairs uniformly without replacement. Choose a public phase and interaction angle independently of the tray. A single probe qubit visits each selected pair once, picks up a phase on its triplet sector and produces one signed bit.
2. Shuffle the spins and sum all their field-axis projections.
3. Combine that sum with the bit and settings. At each candidate temperature, [correct the signal for sampling fluctuations](science/sampling.md) using the same measured sum. Choose the candidate whose average corrected signal is closest to zero.

For example, suppose the tray has just two pairs and exactly one is a triplet. A probe visiting one pair misses it half the time. The uncorrected phase signal at the true temperature averages to the cosine of half the interaction angle, whereas visiting both pairs gives one. The correction works without knowing the number of triplets.

The bit is a passive record. Pair selection, $`k`$ controlled interactions, phase accuracy, measurement of the entire tray and [classical decoding](science/resources.md) all count. The scheme needs no initial temperature estimate. It recovers a precision **rate** under specified controls. The leading constants and tolerance to fixed hardware noise are separate questions.

## Read and reproduce

* [Scientific account](science/README.md) · [Why even a joint measurement is limited](science/converse.md) · [How the bit works](science/decoder.md) · [Partial sampling](science/sampling.md) · [Control precision](science/resources.md)
* [Learning guide](learning/README.md) · [Worked tutorial](learning/TUTORIAL.md) · [30 milestones](learning/MILESTONES.md)
* [Prior work](references/RELATED_WORK.md) · [Bibliography](references/references.bib) · [Verification and expected output](verification/README.md)

With Python 3.10 or later and NumPy, run from the repository root

```sh
python3 -B examples/sampled.py
python3 -B examples/check_sampled.py
python3 -B examples/thermometer.py
python3 -B examples/check.py
```

The first two commands simulate a partially sampled tray and check the correction. The last two reproduce the full-tray decoder and the collective-information calculation.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
