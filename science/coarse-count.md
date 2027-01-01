# Sending the parity through one noisy count

[Reference optimum](result.md) · [Worked example](../learning/README.md#one-noisy-sum) · [Check](../verification/README.md#neutral-bits)

The [local interference protocol](result.md#sector-reduction-and-implementation) gives every station a sign. Suppose a receiver cannot collect those signs. Instead, each group of up to k nearby stations can write one neutral bit per station and a common detector reports only their total plus Gaussian noise. Does it still pay to entangle the optical references over much larger distances?

## Resources and result

Keep the equiprobable GHZ signs on n intact qubits, independent local phase averages, sign-independent references of depth d with at most b photons per site before loss, and common transmission η. Let R denote the optimal visibility in [the hard-cap theorem](result.md). It is the product of the top eigenvalues for full groups of size d and any remainder. It is also the largest possible trace norm of the reference operator X shifted by one photon at every station.

Partition the readout into disjoint blocks of size at most k. Each h-site block can process its local signals and surviving references jointly and emits h neutral bits. The reference groups may cross these blocks. There is no communication between readout blocks and no other shared quantum resource. The receiver sees the sum of the bits with an independent normal error of standard deviation σ. No reference photons enter this sum. There are no loss flags or other reports.

Let J denote the optimal visibility with this detector, optimizing also over reference states and the readout partition. Set V(s) = E sign(cos(πsG)) for a standard normal G.

> If n is divisible by k, n/k grows without bound and σ/k tends to s, then J/R tends to V(s). For diverging σ/k the ratio tends to zero.

This holds for every sequence with positive R, including a varying depth, cap or transmission. If R = 0 then J = 0. The [joint proof](https://github.com/GoGoKo699/GHZ-Readout-Resolution/blob/759bab97718e4c955afb262f1357ab80fef8fe86/science/distributed.md) also gives an exact finite answer at k = 1. The hard cap matters for the expression for R. The mean-budget estimates are a separate result.

## A protocol using the same supply of light

1. Prepare one mode per station. In each reference group of size m superpose equal occupations j across the group, with amplitudes given by the nonnegative top eigenvector of the weighted path for m. Fill size-d groups first.
2. After transmission, each station measures in the plus and minus basis of the equal-charge pair |0,j+1⟩ and |1,j⟩. Assign a fair random sign to unpaired sectors. These measurements require no external phase or record of lost photons.
3. In each complete readout block multiply its k signs. Write k zeros for a positive product and k ones for a negative product. Discard the signs. The count is a multiple of k, and its quotient has parity equal to the global sign product.
4. Round the noisy sum divided by k to the nearest integer. Guess plus for even, minus for odd.

For either signal sign the expected product in step 3 is that sign times R. A shift by an integer number of count steps only changes the rounded decision by its parity. The independent Gaussian error therefore multiplies the expected sign by V(σ/k). This gives contrast R V(σ/k) for any number of complete blocks.

### Why the count distribution is simple

For the chosen sector measurement the signed observable has zero diagonal blocks in the signal basis. In particular, every nonempty proper subset of station signs has zero product expectation. The diagonal signal terms vanish at a measured station and the off-diagonal ones vanish on tracing out an omitted station. This remains true when different readout blocks share entangled reference modes.

For r = n/k complete readout blocks the same argument applies to every nonempty proper subset of block products. Expanding the product of their binary outcome effects leaves just the constant term and the full product. Thus, given signal sign z, any specified block word with j negative products has probability

> (1 + z R (−1)ʲ) / 2ʳ.

The count kj has the additional multiplicity binom(r,j). This derivation uses only the vanishing partial moments. Assuming the block products were independent would remove the very correlation that carries the sign.

## Why extra reference entanglement cannot beat the fraction

For an arbitrary readout, pair the shifted operator X with the count rotation's off-diagonal block between the all-zero and all-one signal words. Each local factor acts on its whole reference space. For scaled angular frequency ω of magnitude below π its operator norm is bounded by sin(|ω|/2), by [the chord argument](https://github.com/GoGoKo699/GHZ-Readout-Resolution/blob/abb4d2714fa8fa6a1f1e6534cf441f57f43ec0f8/science/bandwidth.md) applied to orthogonal signal subspaces. The tensor product contracts at least n/k times. The trace pairing costs at most ‖X‖₁ ≤ R once, regardless of the reference partition.

The ideal count's signed half-difference also has norm at most R by data processing. Dividing by R before applying Gaussian approximation bounds the surviving fraction by V(s) in the limit. This order of operations preserves the bound even when a fixed photon cap makes R exponentially small.

## A design consequence

At σ/k approaching a finite positive s, the best limiting visibility is at most V(s), even with unlimited growth in b. For any fixed target strictly between zero and V(s) and transmission bounded away from zero, the per-site cap needed at large n still has order

> √(n/d) + n(1−η)/η.

Necessity follows from J ≤ R and the [hard-cap bounds](attenuation.md). For sufficiency choose a large enough constant multiple of that scale to make R exceed the target divided by V(s) by a fixed margin, then use the complete blocks. At σ = k/2 the ceiling is about 0.3708, so a target visibility of 0.4 eventually requires improving the detector resolution or increasing k relative to σ.
