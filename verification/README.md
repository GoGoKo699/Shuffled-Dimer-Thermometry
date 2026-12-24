# Reproduce the four-spin check and the decoder

Run from the repository root with Python 3.10 or later and NumPy. The reference run used NumPy 2.3.5 on CPU. No data files, network, accelerator or quantum device are needed.

```sh
python3 -B examples/check.py
python3 -B examples/thermometer.py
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
python3 -B examples/thermometer.py --pairs 256 --shots 256 --beta 1.1 --seed 19
```

The example uses the full resolution choice N = n and illustrative angle scale 0.35. It does not optimize constants, cap resolution for short records, or certify that angle for every parameter range. One seeded run cannot establish minimax scaling. The uniform proof and sufficient precision bounds are in the [scientific account](../science/README.md).
