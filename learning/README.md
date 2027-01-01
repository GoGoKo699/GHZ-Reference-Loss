# Learning guide

## Source bridge

[S. D. Bartlett, T. Rudolph and R. W. Spekkens, Reference frames, superselection rules, and quantum information, arXiv v3 (2007)](https://arxiv.org/pdf/quant-ph/0610030)

Sections II.B and IV.A explain the photon-number rule and relational phase. Apply their phase average independently at every station. A coherence between the two GHZ branches then needs an opposite one-photon shift in every reference. The analysis below tracks that coherence through loss.

The first 11 milestones develop the background needed to answer “What must a distributed reference preserve?” The last 19 connect the mechanism and its limits to the question “Which resource supports a chosen visibility?”

## Background

| Step and dependency | Question | Understanding target and source |
|---|---|---|
| M01 · start | What distinguishes the two GHZ signs? | The two density matrices differ in the cross terms between the vacuum and fully excited signals. [Model](../science/result.md) |
| M02 · M01 | Why is a local phase standard needed? | A rotation changes these cross terms while leaving the two signal populations unchanged. [Source](https://arxiv.org/pdf/quant-ph/0610030) |
| M03 · M02 | How does averaging remove inaccessible information? | The local phase average preserves matrix elements of equal local total charge. [Source](https://arxiv.org/pdf/quant-ph/0610030) |
| M04 · M03 | How can a reference restore a cross term? | Match one gained signal excitation to one lost reference excitation at the same site. [Source](https://arxiv.org/pdf/quant-ph/0610030) |
| M05 · M04 | What is counted in the photon cap? | Sum reference photons across all modes at each site before attenuation. [Model](../science/result.md) |
| M06 · M05 | How does loss act on a number state? | The total number lost is binomial even if many modes share the photons. [Model](../science/result.md) |
| M07 · M06 | What correlations are allowed? | A depth-d reference can be mixed over groupings with at most d laboratories in each pure group. [Model](../science/result.md) |
| M08 · M07 | What does visibility measure? | Subtract one from twice the probability of a correct binary answer with equal priors. [Model](../science/result.md) |
| M09 · M08 | Why use a trace norm? | A binary quantum test on the twirled states bounds every allowed local procedure. [Model](../science/result.md) |
| M10 · M09 | Which single-site quantity is inherited from interferometry? | Neighboring loss distributions contribute their square-root affinity. [Context](../references/README.md) |
| M11 · M10 | What must a distributed reference preserve? | One coherent neighboring number shift must survive at every station simultaneously. [Model](../science/result.md) |

## Research argument

| Step and dependency | Question | Understanding target and source |
|---|---|---|
| M12 · M11 | Where does the singular-value sum enter? | A Hermitian off-diagonal block matrix has paired positive and negative singular values. [Model](../science/result.md) |
| M13 · M12 | How does the group structure simplify the problem? | The shifted operator factors across groups and trace norms multiply. [Model](../science/result.md) |
| M14 · M13 | Why are pure group references enough? | Convexity prevents mixtures over states or partitions from beating the best pure choice. [Model](../science/result.md) |
| M15 · M14 | How do hidden loss counts enter a bound? | Group Kraus labels by total losses and apply Cauchy–Schwarz to each group. [Model](../science/result.md) |
| M16 · M15 | Why do off-path charge pairs disappear? | The twirl demands a unit shift along all coordinates of the charge box. [Model](../science/result.md) |
| M17 · M16 | Which path has the largest weight? | Bernoulli convolution increases neighboring affinity so every path is dominated by the full diagonal. [Model](../science/result.md) |
| M18 · M17 | What are the optimal number amplitudes? | Use a nonnegative top eigenvector of the diagonally weighted path matrix. [Model](../science/result.md) |
| M19 · M18 | How do the labs extract these amplitudes? | Interfere the two equal-charge alternatives and randomize any unpaired sector. [Model](../science/result.md) |
| M20 · M19 | Which classical operation recovers the sign? | The product of reported signs sums the surviving coherences with their positive coefficients. [Model](../science/result.md) |
| M21 · M20 | How should reference groups be allocated? | Use log-convexity of the optimal Rayleigh quotient to fill groups of size d first. [Model](../science/result.md) |
| M22 · M21 | Does the one-dimensional matrix reproduce the full box? | Compare the diagonal formula against finite occupation matrices and independent partition optimization. [Check](../verification/README.md) |
| M23 · M22 | What happens with perfect transmission? | A sine vector on the full path gives the cosine visibility factor for each group. [Model](../science/result.md) |
| M24 · M23 | How can the affinity be expanded uniformly? | Express it as the expected square root of a normalized number of surviving photons. [Proof](../science/attenuation.md) |
| M25 · M24 | Which moments set the leading coefficient? | Control the remainder relative to the variance with the binomial fourth moment. [Proof](../science/attenuation.md) |
| M26 · M25 | Why favor the highest occupations under loss? | Their adjacent environment distributions are closest and the truncated path has low boundary cost. [Proof](../science/attenuation.md) |
| M27 · M26 | How does fixed loss remove the depth advantage? | The per-site log penalty adds over all n sites and dominates the path-length penalty. [Proof](../science/attenuation.md) |
| M28 · M27 | When do both penalties compete? | Scale the group count against the square of the charge span and the total attenuation against b. [Proof](../science/attenuation.md) |
| M29 · M28 | Why does an inverse-position potential emerge? | Interpolate the discrete difference energy and track the affinity term away from the singular endpoint. [Proof](../science/attenuation.md) |
| M30 · M29 | Which resource supports a chosen visibility? | Combine the depth and attenuation scales with the fraction retained by a blurred neutral count. Separate the reference grouping from the readout blocks. [Count protocol](../science/coarse-count.md) |

[Overview](../README.md) · [Scientific context](../references/README.md)

<a name="average-budget"></a>

## Mean photons and rare bright references

At fixed attenuation and product depth, can a mean budget of one photon per site avoid exponentially small visibility?

**Solution.** Use the same classical lottery at every site. On a fraction of order 1/n of all trials supply a reference with order n photons per site, otherwise supply vacuum. The bright trials have constant contrast and the rest score as fair guesses. All trials and all photons enter the averages.

[Full argument](../science/average-budget.md) · [Check the calculation](../verification/check_average_budget.py)

## One noisy sum

Use the equal-charge alternatives of Bartlett, Rudolph and Spekkens, §II.B, Eq. (2.9), and §IV.A.1, Eqs. (4.3–4.4). A simultaneous phase rotation cannot change the relative sign of |0,1⟩ and |1,0⟩. A local comparison of these alternatives can therefore write a neutral bit.

Take two stations with one shared reference proportional to |00⟩ + |11⟩. Let b = k = 1, d = 2 and η = 1/2. Why can the count reveal a sign even though neither site's reference has any off-diagonal element?

**Calculation.** Both photons must survive on the excited side of the cross term. The two amplitude factors of √η leave a joint coherence η/2 = 1/4. The probabilities for counts 0, 1 and 2 are (5, 6, 5)/16 for plus and (3, 10, 3)/16 for minus. Both sites have fair individual signs. With Gaussian blur 1/2, the best decision on the count retains visibility about 0.1414. This finite value differs from the many-block prediction.

[Follow the joint count distribution](../science/coarse-count.md) · [Try the crossed pairs](../verification/check_coarse_count.py)

## What survives loss at full reference depth?

Separate the vacuum component of a coherent reference from the branch that populates every site. An amplitude cross term can have square-root dependence on energy even when a rare bright pulse contributes only linearly.

[Follow the argument](../science/full-depth-mean.md) · [Check the example](../verification/check_full_depth_mean.py)
