# How long should the probe visit the tray?

For known dephasing γ per pair, the effective number of visits is b = min{k, 1+1/γ}. Once the budget reaches that scale, longer coherent tours cannot improve the minimax order.

Use the [passive setting](model.md) with the following specific noisy interface. The public choice of j ≤ k visits precedes the independent uniform subset draw. For j > 0 the Ramsey bit has conditional mean exp(−γj) cos(wH+φ), with known γ ≥ 0. Independent phase damping commutes with the controlled phase and preserves the spin populations. We allow an ignored bit. Only the sampled count enters this interface. Readout noise that also disturbs the tray requires a different analysis.

Set b = k at γ = 0. At all γ the risk is at least c/(Rb), and for R ≥ C log(2b) it is at most C′/(Rb), uniformly over the allowed deterministic exchange sequence.

## Revealing a noise flag

Generate the noisy bit by retaining the ideal bit with probability v = exp(−γj), otherwise using an independent fair sign. The joint law with the shuffled tray is exact because the sampled-count operation is passive and forgetting its outcome restores the original state. Give the receiver the selector. In the retained branch even labeled access to the j sampled pairs with the rest shuffled has information at most C(1+j) along the [fixed magnetization curve](converse.md). In the replacement branch the whole shuffled tray has bounded information there. Settings carry no information. The weighted information is at most C(1+jv) ≤ C′ b by maximizing x exp(−γx) and by j ≤ k. The two experiments used in this bound reduce to classical records on the curve, so information adds over independent trays even for final joint measurements. Two parameters separated by a small multiple of 1/√(Rb) have bounded testing distance by integrating the derivative of their square-root densities. Squared error gives the claim.

## A stable signal

If γ > 1 ignore the bit and use the [shuffled estimator](converse.md). Otherwise use j = min{k, floor(1/γ)} with j = k at zero noise. Then j ≥ b/4 and v ≥ exp(−1). In the [sampled decoder](sampling.md) replace k by j and B by B/v. The corrected signal is affine in B, so averaging over the bit restores every original conditional mean, including the magnetization correction. Every bound on the bit term and its parameter derivatives costs at most e in absolute value. Second moments cost at most e². The concentration and localization estimates therefore apply with changed numerical constants. For example γ = 1/√k permits order √k informative visits while the visibility of a full tour is exp(−√k). The proof does not optimize the constant or the short-record exponent.

[Overview](../README.md) · [Study route](../learning/MILESTONES.md) · [Finite check](../verification/check_dephasing.py)

Run `python3 -B verification/check_dephasing.py` from the root.
