# Thirty milestones in shuffled thermometry

[Study route](README.md) · [Source bridge](BRIDGE.md) · [Scientific account](../science/README.md)

The first twelve milestones assemble the physical experiment and its statistical question. The next eighteen connect two arguments that meet only at the risk bound. One limits an arbitrary receiver. The other builds a specific receiver. The [estimation and thermal sections](BRIDGE.md) supply the background for M01–M08 and M11. The project supplies the permutation model, measurement contract and proofs.

## Background and preliminaries

### M01 · Which energy fixes the units?

Set the known Zeeman splitting to one. Explain why the exchange term still carries an unknown scale. The field separates the triplet levels.

Starting point · [Model and benchmarks](../science/model.md)

### M02 · Why four states for a pair?

Add two spins of one half and list the singlet and triplet projections. Two physically distinct states have projection zero.

Uses M01 · [Model and benchmarks](../science/model.md)

### M03 · Where does the singlet weight come from?

Subtract the common exchange offset and recover the factor exp(βJ). The Gibbs weights turn a Hamiltonian into a count model.

Uses M02 · [Model and benchmarks](../science/model.md)

### M04 · What does a triplet contribute?

Normalize its three weights and identify the slope of mean projection with its variance. A positive derivative lets the receiver invert polarization.

Uses M03 · [Model and benchmarks](../science/model.md)

### M05 · Why condition on the count?

Distinguish the binomial number K of triplets from the sum M of their projections. Conditioning removes exchange from the projection law.

Uses M03, M04 · [Model and benchmarks](../science/model.md)

### M06 · What can labels accomplish?

Explain why dividing pooled projections by pooled counts controls squared error. This fixes the rate to recover after mixing.

Uses M05 · [Model and benchmarks](../science/model.md)

### M07 · What is a nuisance direction?

Compare a derivative at fixed exchange with one at constant mean magnetization. A large response to one path cannot settle a worst-case claim.

Uses M04, M05 · [Collective bound](../science/converse.md)

### M08 · Why allow a joint measurement?

Distinguish a bound on a selected observable from one on the entire quantum experiment. The receiver may exploit fluctuations outside the mean.

Uses M06, M07 · [Collective bound](../science/converse.md)

### M09 · How does permutation averaging act?

Separate the spin space and its multiplicity, and say which factor becomes maximally mixed. The surviving spin space still needs analysis.

Uses M02, M08 · [Collective bound](../science/converse.md)

### M10 · What is a passive record?

Draw a subset of pairs. Distinguish its count H from the full count K and describe a binary kernel on H. Explain why erasing its outcome returns the sample. The bit changes available information without writing into the spins.

Uses M05, M08 · [Model and benchmarks](../science/model.md)

### M11 · How does one test a global estimate?

Relate an error radius to a testing decision and to probability mass in a short interval. The proof must handle biased estimators and distant alternatives.

Uses M06, M07 · [Collective bound](../science/converse.md)

### M12 · What is the whole experiment?

Give the order of settings, pair interaction, fresh shuffle, readout and estimation. Identify the information available at each step. This separates the three resource models before comparing them.

Uses M08, M09, M10, M11 · [Model and benchmarks](../science/model.md)

## Narrative and innovation

### M13 · Why do two integers suffice?

Apply rotational invariance before restoring the field weight. Explain the common eigenbasis. The joint quantum receiver reduces to a classical decision rule.

Uses M09, M12 · [Collective bound](../science/converse.md)

### M14 · How are sectors counted once?

Subtract the next projection mass with the correct Boltzmann factor. The difference isolates the highest projection of one sector.

Uses M13 · [Collective bound](../science/converse.md)

### M15 · Can the mixed sample still measure temperature?

Recover the odds of gaps zero and one and bound the probability of keeping a shot. An exchange-independent thermometer attains the untagged upper bound.

Uses M14 · [Collective bound](../science/converse.md)

### M16 · How can two temperatures have equal polarization?

Build a short exchange curve on which the triplet fraction compensates the triplet mean. This gives a difficult subfamily even for constant exchange across shots.

Uses M07, M12 · [Collective bound](../science/converse.md)

### M17 · Why a second difference?

Use the two conservation equations for a ternary derivative and factor the convolution. First-order fluctuations cancel on the chosen curve.

Uses M16 · [Collective bound](../science/converse.md)

### M18 · What controls the score of the sum?

Construct a centered pair kernel and count exactly which terms survive in its second moment. Projecting the pair average onto M cannot raise its variance.

Uses M17 · [Collective bound](../science/converse.md)

### M19 · Can subtraction amplify information?

Differentiate the Laurent polynomial and use unimodality to lower-bound the highest-projection mass. This prevents an unstable difference in macroscopic sectors.

Uses M14, M18 · [Collective bound](../science/converse.md)

### M20 · Where do rare sectors go?

Combine the bounded labeled score, a tail bound and the finite geometric gap moments. The full one-shot information stays bounded on the curve.

Uses M15, M19 · [Collective bound](../science/converse.md)

### M21 · How many hypotheses can a transcript separate?

Integrate the score bound and charge one possible estimate per transcript and observed spin record. Then give the receiver k labeled pairs and shuffle the remainder. Separate the floor from the transcript length and the floor from limited pair access.

Uses M10, M11, M20 · [Collective bound](../science/converse.md)

### M22 · How does a probe count without storing a count?

Track the relative phase through k controlled triplet operations. Draw a two-pair example and decide which count controls the phase.

Uses M10, M12 · [Physical implementation](../science/resources.md)

### M23 · Why randomize the quadrature?

Average the four phase settings to isolate one complex exponential from a signed real bit. Eliminating the conjugate term permits exact cancellation.

Uses M22 · [Decoding argument](../science/decoder.md)

### M24 · What must the receiver invert?

Solve the triplet generating function near one and justify the branch choice. For full access the conditional mean of the statistic equals one at truth. With partial access compute the characteristic function of the centered sampled count.

Uses M04, M05, M23 · [Decoding argument](../science/decoder.md)

### M25 · How can the total magnetization correct sampling error?

Expand products of centered indicators without replacement. Recover their expectation from coefficients of the inverse root raised to M. Bound the terms on circles of radius proportional to degree divided by tray size, including negative M.

Uses M10, M24 · [Sampling correction](../science/sampling.md)

### M26 · What detects nearby temperatures?

Bound the signed imaginary part before phases wrap and track the remainder that vanishes on the diagonal. The local slope increases with the chosen resolution.

Uses M25 · [Uniform separation](../science/sampling.md)

### M27 · How are phase ambiguities removed?

Compare the discrete random-angle average with the sinc integral for large phase differences. A real deficit rejects distant candidates across unknown exchanges.

Uses M26 · [Decoding argument](../science/decoder.md)

### M28 · How does a grid give a risk guarantee?

Compare each point with a near-true candidate, sum squared distances and reduce resolution for short records. Replace the whole-tray resolution cap n by the sampling cap k.

Uses M11, M26, M27 · [Decoding argument](../science/decoder.md)

### M29 · Which resources scale with tray size?

Count pair interactions, control information and measurement bits. Propagate phase errors and the truncation of the correction to a residual bound. Compare the cost of k visits with the cost of measuring all 2n shuffled spins.

Uses M22, M25, M28 · [Physical implementation](../science/resources.md)

### M30 · What has the bit restored?

Explain why any fixed positive sampling fraction suffices for the labeled rate after sufficiently many preparations. Identify why a vanishing fraction fails even then. State what remains open about the short-record exponent.

Uses M06, M15, M21, M28, M29 · [Model and benchmarks](../science/model.md)


**Apply the final milestone.** Find the effective visit count at γ = 1/√k and compare a full tour with a shortened tour. [Check the argument](../science/dephasing.md).
