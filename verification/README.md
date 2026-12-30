# Reproduce the full and sampled thermometers

Run from the repository root with Python 3.10 or later and NumPy. The reference run used NumPy 2.3.5 on CPU. No data files, network, accelerator or quantum device are needed.

```sh
python3 -B examples/check.py
python3 -B examples/thermometer.py
python3 -B examples/check_sampled.py
python3 -B examples/sampled.py
```

## Two independent calculations

[check.py](../examples/check.py) constructs the two-spin Pauli Hamiltonian at inverse temperature 0.8 and exchange 0.6 and diagonalizes it. For one, two and three dimers it checks two identities.

* It propagates the two probe paths through a square root of the Gibbs state, then sums both signs and the four phases for every frequency in the demonstration grid. The true-parameter moment must be one. The largest observed absolute error was below 5 × 10⁻¹⁶.
* It averages the density matrix and its derivatives over 2, 24 and 720 spin permutations respectively. In the density eigenbasis the quantum information is the sum of twice each squared derivative magnitude divided by the corresponding sum of eigenvalues. A separate angular-momentum recurrence adds singlets and triplets, then sums over the geometric gaps. The two calculations agreed within 2 × 10⁻¹⁴ in the reference run.

The acceptance tolerance for both comparisons is 2 × 10⁻¹¹. Last digits depend on platform. The first test concerns the [decoder identity](../science/decoder.md) and the second the [spin experiment](../science/converse.md). A full permutation sum grows factorially, so the larger examples use only the recurrence.

| Pairs | Information along a fixed-mean path | Information at fixed exchange |
| ---: | ---: | ---: |
| 4 | 2.227370 | 1.172404 |
| 16 | 2.104469 | 4.522722 |
| 64 | 2.077431 | 17.935388 |
| 256 | 2.070849 | 71.588542 |
| 1024 | 2.069214 | 286.201762 |

These are **directional** information values. Each column follows a prescribed curve. Neither column minimizes over all possible nuisance slopes. In particular, the order of the columns for four pairs is no contradiction.

## One simulated estimate

[thermometer.py](../examples/thermometer.py) uses 1024 pairs per shot, 512 shots, seed 7 and true inverse temperature 0.8. Exchange oscillates between 0.35 and 0.85. The simulator draws a hidden triplet count. The decoder receives the known design, bit and total projection for each preparation. Its search interval is [0.5, 1.5].

The reference estimate is 0.800690, with squared error about 4.76 × 10⁻⁷ and absolute moment residual 0.03329. To vary the sample size and random stream, try

```sh
python3 -B examples/thermometer.py --pairs 256 --shots 256 \
  --beta 1.1 --seed 19
```

The example uses the full resolution choice N = n and illustrative angle scale 0.35. It does not optimize constants, cap resolution for short records, or certify that angle for every parameter range. One seeded run cannot establish minimax scaling. The uniform proof and sufficient precision bounds are in the [scientific account](../science/README.md).

## Check the sampled-pair correction

[check_sampled.py](../examples/check_sampled.py) tests the [sampling proof](../science/sampling.md) and the [scaled recurrences](../science/resources.md). Each test uses absolute tolerance $`10^{-10}`$ with zero relative tolerance.

* **All possible total counts.** Eight designs cover a single pair, sparse visits, half-tray sampling, almost complete and complete sampling. Given each total count, convolve individual triplet projections and sum the sampling probabilities, four phases and two binary outcomes. Compare the signal mean and the correction mean. The maximum absolute discrepancy in a reference run was below $`5\times10^{-15}`$.
* **Every magnetization on eight pairs.** For each possible positive sample size, enumerate products of centered indicators. Use a 512-point circle to extract coefficients independently of either recurrence. The largest discrepancy from the decoder was below $`2\times10^{-15}`$. This finite contour computation is a numerical reference, with no general quadrature guarantee.
* **Physical four-spin check.** Apply the controlled phase to either of two intact dimers and average each unnormalized outcome over all 24 spin permutations. Both choices yield the same shuffled branches. Forgetting the bit returns the original shuffled state. For the full projection readout, the mean corrected signal had magnitude below $`2\times10^{-16}`$.

For 12 pairs with three sampled, five actual triplets, angle 0.3 and inverse temperature 0.7, the uncorrected conditional mean and the correction mean are both approximately $`0.973460998090+0.000261738117i`$. The discrepancy from a constant of one is large enough to see directly. The test uses the true count only to form the conditional law.

## Run the partial-access estimator

[sampled.py](../examples/sampled.py) uses the same exchange sequence as the full-tray example. It draws the sampled count from its hypergeometric law. Neither count appears in the receiver record. With seed 7, 32 of 128 pairs and 512 shots, the estimate was 0.617188 for a true value of 0.8. Its absolute residual was 0.016817. A small empirical residual on one noisy run need not give a small temperature error.

```sh
python3 -B examples/sampled.py --degree 16
python3 -B examples/sampled.py --sample 8 --resolution 4 --seed 19
```

The first command reproduces the reported estimate at the displayed precision with just 16 degrees. The second changes both access and phase resolution. By default the script uses all degrees and resolution equal to the sample size. The scale 0.25, degree 16 and floating-point arithmetic are illustrative choices. For much larger inputs a full expansion can overflow even when the sum is bounded. The proof specifies a shot-dependent cutoff and precision, and does not rely on fixed machine precision.


Run [the how long should the probe visit the tray? check](../verification/check_dephasing.py) with `python3 -B verification/check_dephasing.py` from the root. The example tests the formulas in [the derivation](../science/dephasing.md).
