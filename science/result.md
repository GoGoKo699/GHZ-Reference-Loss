# Reading the GHZ sign with lossy distributed references

One qubit reaches each of n laboratories. The signal is an equiprobable plus or minus superposition of all zeros and all ones. The laboratories lack an external common phase standard. At each site the signal and its supplied reference rotate by the same local phase, independently across sites. The source can choose a reference independent of the sign, with at most b photons per site before loss, and entanglement depth d across sites, 1≤d≤n. This means mixtures of products over groups of at most d sites, allowing different partitions. Reference modes undergo independent vacuum pure loss of transmissivity η>0. No loss flag or environment is supplied. Only the reference undergoes loss. Arbitrarily many equally attenuated modes per site and local charge-neutral ancillas are allowed, with all supplied correlations counted in the depth restriction.

Denote optimal visibility by V=2 Pr(correct)−1. Local measurements commuting with each site's total charge, plus classical communication, attain the optimum even against joint measurements on the phase-twirled state. They also work for arbitrary fixed local phases.

## The exact answer

For j=0,...,b−1 let Cⱼ be the classical square-root affinity of Bin(j,1−η) and Bin(j+1,1−η). For s≥1 let λ_s be the largest eigenvalue of the (b+1) by (b+1) matrix with zero diagonal and only nearest-neighbor entries Cⱼ^s/2. Set λ₀=1. Then

```math
V=\lambda_d^{\lfloor n/d\rfloor}\,\lambda_{n\bmod d}.
```

For b=0 this is zero. All subsequent path comparisons assume b≥1. At η=1 it is cos(π/(b+2))^ceil(n/d). For fixed 0<η<1 and b→∞, uniformly in n,d,

```math
-\log V=(1+o(1))\frac{n(1-\eta)}{8\eta b}.
```

With η bounded below by a positive constant and b≥1,

```math
-\log V=\Theta\!\left(\frac{n}{db^2}+\frac{n(1-\eta)}{\eta b}\right).
```

Thus the minimum per-site cap for a fixed nontrivial visibility has order √(n/d)+n(1−η)/η. Global reference entanglement can reduce the lossless cap to a constant. Even such entanglement cannot change the leading required cap at fixed attenuation.

## Sector reduction and implementation

A local charge twirl removes every off-diagonal entry of the signal difference except those accompanied by a simultaneous reference charge shift of one at all sites. Specifically the two twirled states differ by an off-diagonal block X and its adjoint, where X is the sum of these shifted reference blocks. The trace norm rule gives visibility ||X||₁ since the two signal basis vectors are orthogonal. On product groups the shift X factors, so its trace norm multiplies. Convexity reduces mixtures to pure product groups.

Within a group of s sites, expand a pure state by its vector of pre-loss charges u with norm of each component aᵤ. Loss Kraus operators in a fixed environmental occupation basis lower each charge by the corresponding lost total. Thus only u and u+1, where 1 is the vector of ones, can contribute. At each site, the probability of a total loss l from j photons is binomial regardless of mode degeneracy. One way to see this is to sum the diagonal Kraus effects over occupation losses of total l and use the binomial convolution for any initial mode occupation. Tensoring gives the product of those effects even for internally entangled groups. Apply the triangle inequality to the rank-one outer products in X, then Cauchy–Schwarz over Kraus labels with the same vector of lost totals. This bounds the visibility by

```math
\sum_{u} a_u a_{u+\mathbf{1}} \prod_i C_{u_i}.
```

The charge box breaks into disjoint diagonal paths. Cⱼ is nondecreasing by applying the same Bernoulli convolution to the two adjacent laws, which cannot decrease their affinity by Cauchy–Schwarz. A path ending at a vector with maximal coordinate b has edge weights bounded by the top edges of the full diagonal. The Rayleigh quotient on any such path is at most λ_s. Conversely, prepare Σ_j v_j |j⟩^⊗s in one mode per site, for the nonnegative normalized top eigenvector v. All surviving coherences have nonnegative coefficients and distinct shifted rows and columns after common entries are added. Locally interfere |0,j+1⟩ with |1,j⟩ in the plus/minus basis in each total-charge sector. Return a fair random sign in an unpaired sector. The product of local signs has expectation equal to the input sign times the displayed sum. This attains the bound without access to any loss count. A reference group requires one supplied entangled state across its s sites and one local interference measurement per station. State preparation is a charged resource, with no assumed efficient synthesis.

For real s≥0 the largest eigenvalue with weights Cⱼ^s/2 is log-convex in s. Each nonnegative Rayleigh quotient at a fixed nonnegative unit vector is log-convex by Hölder, and the supremum preserves log-convexity. Raising its integer value at s=0 to one preserves discrete log-convexity. Moving one site from a smaller group to a larger group of size below d can only improve the product. Iteration proves the exact partition.

## Four stations

With b=1 and no loss, each group has visibility 1/2. At four sites the best product reference gives visibility 1/16. Two groups of two give 1/4, while a single jointly prepared group gives 1/2. At transmissivity η all three values acquire the same additional factor η².

Continue with [loss scales and the transition between them](attenuation.md).

[Overview](../README.md) · [Model and theorem](result.md) · [Loss scales and the transition between them](attenuation.md) · [Sources](../references/README.md)

For a receiver restricted to a single blurred sum of neutral output bits, see [encoding the local parity and setting the photon budget](coarse-count.md).
