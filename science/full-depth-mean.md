# What survives loss at full reference depth?

**With unrestricted reference depth and mean b photons per site, optimal GHZ sign visibility has order min(1,η^(n/2)√b + b/(1+n(1−η)/η)).**

Let the n laboratories share any full-depth reference under the [GHZ sign model](result.md). Average photon number before independent pure loss is at most b per site. Transmission η is bounded below by a fixed positive constant. The same upper bound holds under just a total mean nb. Use visibility equal to twice the success probability minus one. No loss flag, extra phase standard or discarded trial is allowed.

Put r = (1−η)/η and B = 1+nr. A [depth at most n/2](average-budget.md) led to linear behavior at small budgets. At full depth there is a second contribution from coherence between vacuum and one photon at every site. Below saturation the two terms cross at b = B²η^n. Even fixed attenuation permits the square-root regime at sufficiently small b, though that range can be exponentially narrow.

## Two preparations

Use the [hard-cap construction](attenuation.md) with cap ⌈B⌉ and one group of all sites. Its visibility is bounded below by a constant. Send this preparation with probability min(1,b/⌈B⌉) and vacuum otherwise. The local parity decoder receives proportional visibility and needs no branch label.

For 0 < b ≤ 1/2 prepare a superposition of vacuum and one photon at each site with amplitudes √(1−b) and √b. Only the no-loss amplitude contributes to the adjacent charge block. This gives visibility η^(n/2)√(b(1−b)). For b > 1/2 the missing square-root term is bounded by a constant times b/B, since Bη^(n/2) is uniformly bounded when η stays above the stated floor. Taking the better preparation proves the lower order, including saturation. Vacuum alone covers zero budget.

## Separate very low charge from the rest

For a pure reference write aᵤ for the norm of its component at local charges u. Let zᵤ be their mean across sites, and x the average of zᵤ under probabilities aᵤ². By the [sector bound](result.md) the visibility is at most the sum over u of

> aᵤ aᵤ₊₁ Wᵤ, Wᵤ = ∏ⱼ C(uⱼ),

where the shift raises every charge by one and C is the adjacent binomial affinity. Infinite series follow by Cauchy–Schwarz. Two different estimates on W matter.

For zᵤ ≤ 1/B at least n(1−zᵤ) sites have zero charge. Each contributes √η. Since ln(1/η) ≤ r,

> Wᵤ ≤ η^(n/2) exp(n zᵤ r/2) ≤ √e η^(n/2).

The squared mass of the shifted terms summed over this set is at most x, as every shifted vector costs at least one photon per site on average. Cauchy–Schwarz bounds the contribution by √e η^(n/2)√x.

For zᵤ > 1/B the [attenuation estimate](attenuation.md) and Jensen give

> Wᵤ ≤ exp(−c nr/(1+zᵤ)) ≤ C zᵤ/B.

Indeed below zᵤ = 1 use exp(−c nr/2) ≤ C/B². Above it use exp(−c nr/(1+zᵤ)) ≤ C(1+zᵤ)/B. Apply twice a product bounded by the sum of squares. Each resulting z-weighted sum is at most x, since after shifting the original cost is smaller than the new one. This part costs O(x/B).

Average over pure components of the reference. Convexity of visibility and concavity of the square root give the result with b in place of x. In particular a joint receiver acting after local phase averaging cannot remove the loss factor multiplying the vacuum coherence.

## A reproducible check

Sum the off-diagonal contribution separately over all loss masks for two, three and five sites. At two sites and half transmission the coherence retains half its lossless value. Run `python3 verification/check_full_depth_mean.py` from the repository root with Python 3.10 or later. The last line should be `OK`. The finite calculation illustrates the mechanism. The proof above supplies the general guarantee.

[Project overview](../README.md) · [Check the computation](../verification/check_full_depth_mean.py)
