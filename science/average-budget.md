# Mean photons and rare bright references

In the [distributed sign problem](result.md) replace the hard per-site cap by an expectation at most b ≥ 0 at each site. Keep entanglement depth d ≤ n/2 and independent transmission η bounded away from zero. Set r = (1−η)/η. Optimal visibility satisfies

```math
V=\Theta\!\left(\min\left\{1,\frac b{\sqrt{n/d}+nr}\right\}\right).
```

The upper bound needs only the total expectation nb. The lower bound obeys each individual mean constraint. Mixtures of product groups, including a shared classical decision to send light or vacuum, are allowed as in the original model. No trial is discarded.

For achievability let B = √(n/d)+nr. At cap ceil(B) the [hard-cap estimate](attenuation.md) gives a constant contrast. Send this state with probability min(1,b/ceil(B)), vacuum otherwise. The same local parity measurement works on both branches, since the vacuum contributes zero contrast. A bright pulse need not be flagged.

## Two bounds on one component

By convexity analyze pure products of groups first. Write x for the component's total mean divided by n, and xᵢ for each group's mean per site. For any union of s sites forming an aggregate of whole groups, let y be its mean per site. The [sector bound](result.md#sector-reduction-and-implementation) gives visibility at most

```math
\sum_u a_u a_{u+\mathbf 1}\prod_{j=1}^s C_{u_j}.
```

Here a is the nonnegative vector of charge amplitudes. The series converges by Cauchy–Schwarz. The squared mass of the shifted factor is at most min(1,y), because every site must have at least one photon. In particular the visibility is at most √y.

Dropping all loss factors also gives an upper bound exp(−c/(1+y)²). Indeed the amplitudes split into paths indexed by their minimum charge t and a fixed vector of offsets. Pad each path by zero at t = −1. The deficit of the shift overlap from one is half the sum of squared first differences over the paths. At least half the mass lies at t ≤ ceil(2y) by Markov's inequality. Telescoping from −1 and using Cauchy–Schwarz bounds that mass by (ceil(2y)+2)² times the sum of squared differences. This proves the asserted estimate.

Put k = n/d ≥ 2. Multiplying across groups and using Jensen with weights sᵢ/n gives

```math
V_{\rm component}\le e^{-ck/(1+x)^2}.
```

Indeed every sᵢ/d ≤ 1. For x ≥ 1/2 this is O(x/√k). For x below 1/2 multiply the bounds min(1,√xᵢ), weaken each exponent by sᵢ/d and apply weighted arithmetic-geometric mean. This gives at most x to power k/2, also O(x/√k).

## Loss charges the whole aggregate

For r > 0, let z denote the average of the entries of a charge vector u. The [affinity estimate](attenuation.md) and Jensen give

```math
\prod_j C_{u_j}\le e^{-csr/(1+z)}\le C(1+z)/(sr).
```

Using twice the product of amplitudes bounded by the sum of their squares gives O((1+y)/(sr)) for the aggregate. In the shifted sum the original mean only decreases under relabeling and dropping terms. On the full system this gives O(x/(nr)) for x ≥ 1.

For x < 1 split whole groups into two aggregates each of size at least n/4 by adding groups until first reaching n/4. The last addition has size at most n/2. Each mean y is at most 4x. Cauchy–Schwarz bounds the squared visibility in each aggregate by the shifted mass at most y times the expectation of the squared affinity product under unshifted amplitudes, at most C(1+y)/(sr). Multiplying the two bounds on visibility gives O(x/(nr)). Averaging the two component estimates over mixtures with mean x at most b proves the theorem.

The depth restriction matters. At d = n and no loss the coherent superposition of joint vacuum with amplitude √(1−b) and one photon at every site with amplitude √b gives contrast √(b(1−b)) for 0 < b < 1. A linear small-budget upper bound would fail there.

## Check the example

Run `python3 verification/check_average_budget.py` from the repository root with NumPy. The test computes finite path optima using neighboring binomial affinities and verifies that a common bright-or-vacuum choice outperforms a fixed one-photon cap at the same mean. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.

[Overview](../README.md) · [Worked example](../learning/README.md#average-budget) · [Code](../verification/check_average_budget.py)
