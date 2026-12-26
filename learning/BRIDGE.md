# From a known Hamiltonian to a shuffled sample

Read Antonella De Pasquale and Thomas M. Stace, [*Quantum Thermometry*, arXiv:1807.05762v1](https://arxiv.org/abs/1807.05762v1). Use the page numbers of this version.

## Begin with the outcome law

In [Quantum Estimation Theory and Quantum Metrology, pp. 1–5](https://arxiv.org/pdf/1807.05762v1#page=1), follow the passage from a measurement distribution to Fisher information, then to optimization over quantum measurements. Equations (1), (4) and (5) separate a chosen readout from an unrestricted one.

For this experiment the parameter is inverse temperature $`\beta`$. A single independent trial in the chapter becomes one preparation of a whole tray. Within a tray the initial dimers are independent, but the shuffled output is a mixture over permutations. One cannot assign the labeled pair information to every two adjacent output spins. The [spin reduction](../science/converse.md) explains why measuring two integers still captures *all* accessible information.

## Then identify the thermometer

In [Quantum Thermometry, pp. 5–6](https://arxiv.org/pdf/1807.05762v1#page=5), examine the thermal fluctuation formula in Eq. (13). With units fixed by the Zeeman splitting, $`T=1/\beta`$. The chain rule for Fisher information gives

```math
\mathcal I_\beta=\mathcal I_T/\beta^4
=\mathrm{Var}_\beta(H)
```

for a known, temperature-independent Gibbs Hamiltonian and full access. The factors of temperature cancel. This formula gives a useful benchmark when exchange is known.

Now ask which energy measurement is available. Each dimer contributes a field projection and an exchange term. In the labeled experiment we can distinguish all four levels without knowing the exchange coefficient. We can therefore condition on triplet count. In the shuffled experiment the pairing needed to evaluate that observable is missing.

## The steps beyond the chapter

1. Introduce a second unknown, exchange. Find a [curve of constant polarization](../science/converse.md) and differentiate along it. This bounds worst-case performance even when an independent observer could do well at known exchange.
2. Replace local unbiased estimation by a global squared risk on an interval. The likelihood envelope argument applies even to a biased or discretized estimate.
3. Compare a passive binary record with no record. At fixed triplet count the receiver knows the *form* of the conditional projection law. The [inverse generating function](../science/decoder.md) turns that knowledge into a bounded statistic.

## What does local access mean here?

Read [Eq. (15) on p. 7](https://arxiv.org/pdf/1807.05762#page=7), which measures thermal sensitivity through a reduced state. Imagine marking the pairs a probe visited. What part of the system is finally measured? In this experiment all the spins survive, but the shuffle destroys the marking. The field-axis sum includes the unmarked spins too.

Give the receiver the marked pairs with their labels and shuffle the others first. A final shuffle can still reproduce the actual experiment. Along the fixed-mean curve, the marked pairs contribute bounded information per pair, while all the other spins together contribute bounded information per tray. This is the starting point for the [sampling converse](../science/converse.md). The [matching protocol](../science/sampling.md) extracts the corresponding precision with one bit, without actually sending those labels.

Try [the four-spin calculation](TUTORIAL.md) before reading the full information bound. The chapter supplies the estimation framework. The passive record and the global rate comparison are developed in this project.
