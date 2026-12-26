# Where the result fits

[Scientific account](../science/README.md) · [Structured bibliography](references.bib)

## What is measured?

[De Pasquale and Stace](https://arxiv.org/pdf/1807.05762v1) explain quantum thermometry through a known Hamiltonian and relate the temperature information to thermal energy fluctuations. Here one energy coefficient is unknown. The same large polarization can be produced by a different combination of exchange and temperature.

[Mihailescu, Bayat, Campbell and Mitchell](https://arxiv.org/pdf/2311.16931v2) study temperature and coupling estimation with impurity probes. Section VII and the isolated-pair limit explain how a known Zeeman field restores joint sensitivity. The [labeled experiment](../science/model.md) uses this familiar singlet and triplet structure. The problem here begins when a fresh permutation erases the original pairs on every shot.

[Latune, Sinayskiy and Petruccione](https://arxiv.org/pdf/2004.00032v3) give thermal populations within collective spin sectors in equations (3)–(4) for collective dissipation. In that setting the initial state fixes sector weights. A shuffled dimer sample has parameter-dependent sector probabilities. Dropping them would understate the power of a collective receiver. The [converse](../science/converse.md) bounds the information in those weights along a curve that preserves the mean polarization.

## What does a permutation remove?

[Bacon, Chuang and Harrow](https://arxiv.org/pdf/quant-ph/0407082) describe the Schur decomposition and the commuting actions of permutations and collective rotations. We use that representation theorem. The shuffle alone leaves quantum spin spaces intact. Rotational invariance of the part of the Gibbs weight without the field makes the two-integer reduction possible.

Two related experiments illustrate the importance of the input promise. [Quantum Learning Correspondence](https://github.com/GoGoKo699/Quantum-Learning-Correspondence) hides the correspondence between two lists of quantum examples with featureless marginals. Here the marginal polarization is informative, so an information ceiling for every direction would be false. [Quantum Hidden Source Pairing](https://github.com/GoGoKo699/Quantum-Hidden-Source-Pairing) learns one persistent wiring from repeated shots. Repeated measurements of a common matching are unavailable here.

## What does one bit buy?

[Hovhannisyan et al.](https://arxiv.org/pdf/2011.10513v2) show that binary coarse graining can retain extensive thermal information, with a fraction $`2/\pi`$ in the Gaussian limit for a split at the mean. The present task uses a different resource. The encoder sees a sampled triplet count, the receiver retains the shuffled spins, and the temperature can be anywhere in a fixed interval. The encoder cannot threshold the full energy using the true exchange.

[Dorner et al.](https://doi.org/10.1103/PhysRevLett.110.230601) use a probe qubit to extract a characteristic function by Ramsey interferometry. This is the physical primitive here. The [decoder](../science/decoder.md) matches it to the conditional generating function of a second observable. At the true parameter the resulting moment is independent of every realized count.

[Cai and Wei](https://www.jmlr.org/papers/v25/21-0316.html) separate localization from refinement in distributed Gaussian mean estimation. Their communication tradeoff anticipates a logarithmic cost to localize at a small noise scale. Triplet counts alone do not even identify inverse temperature with unknown exchange. Here an unrestricted quantum observation accompanies the message, and its residual information must be bounded before counting possible bit transcripts.

## Which measurements can use a small part of a sample?

[De Pasquale and Stace](https://arxiv.org/pdf/1807.05762#page=7) discuss the temperature information available in a reduced state in Eq. (15). In the [sampling experiment](../science/sampling.md) the receiver eventually holds every spin. The limitation is how many pair identities can be used to create a single classical record before the shuffle. Discarding the unvisited spins would change the experiment and could invalidate a bound on the whole receiver.

[Mehboudi et al.](https://arxiv.org/abs/2108.05932) study global Bayesian thermometry with designed interactions and feedback. Here the Hamiltonian family is supplied, the loss is a supremum over a temperature interval and unknown exchanges, and the settings are independent of the samples. The question is how the useful sample size changes with the number of intact pairs visited at fixed record length.

The hypergeometric sampling law and elementary symmetric polynomials used in the correction follow by subset counting. The additional step here is to recover their conditional average from one observed magnetization via inverse generating functions and to bound the correction uniformly. A phase evaluated at the mean sampled count misses the fluctuations. The matching converse charges even the information in the unvisited, shuffled spins.

The result concerns this joint measurement and inference problem. It gives neither a sharp leading efficiency nor an optimal general theory of compressed thermometry.
