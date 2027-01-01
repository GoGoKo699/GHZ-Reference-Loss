# Reading the GHZ sign with lossy distributed references

**How much of a phase standard must reach each laboratory to read the sign of an n-qubit GHZ state? Reference entanglement can reduce the lossless photon cap to a constant.** Fixed nonzero attenuation restores a linear cost even at full entanglement depth.

With b≥1 photons per site allowed in the reference, depth d across sites and reference transmissivity η bounded away from zero, optimal visibility V satisfies

```math
-\log V=\Theta\!\left(\frac{n}{db^2}+\frac{n(1-\eta)}{\eta b}\right).
```

Visibility is twice the probability of correctly reading the sign minus one. The signal travels intact. Each laboratory experiences an independent unknown phase shared by its signal and local reference. A joint detector on the phase-averaged input cannot beat the local protocol.

## How it works

Prepare groups of up to d sites with matched number amplitudes. The optimal amplitudes come from a tridiagonal matrix involving the overlap of neighboring loss distributions. Local interference within equal-charge sectors and one parity suffice.

## If only one noisy count reaches the receiver

[GHZ-Readout-Resolution](https://github.com/GoGoKo699/GHZ-Readout-Resolution) supplies a bound on what disjoint blocks can encode in one blurred count. The same optical reference and local sign measurements used here attain the limiting fraction of visibility allowed by that bound, even when the reference links different readout blocks. With many complete blocks of k stations and Gaussian blur k/2, the fraction is about 37.08%.

[Measurement protocol and photon budget](science/coarse-count.md) · [Worked example](learning/README.md#one-noisy-sum)

## What survives loss at full reference depth?

With unrestricted reference depth and mean b photons per site, optimal GHZ sign visibility has order min(1,η^(n/2)√b + b/(1+n(1−η)/η)).

[Derivation](science/full-depth-mean.md) · [Worked connection](learning/README.md) · [Finite check](verification/check_full_depth_mean.py)

## Read and reproduce

- [Model and main result](science/result.md)
- [Loss scales and the transition between them](science/attenuation.md)
- [Learning guide and 30 milestones](learning/README.md) · [Scientific context](references/README.md)
- [Verification guide](verification/README.md) · [Reader map](llms.txt)

Run `python3 verification/check.py` from the repository root with Python 3.10 or later and NumPy.

## Mean photons and rare bright references

For depth at most half the site count, a mean photon constraint replaces the exponential visibility penalty by a linear small-budget law in the ratio to the fixed-contrast photon scale.

[Derivation and scope](science/average-budget.md) · [Worked example](learning/README.md#average-budget) · [Finite check](verification/check_average_budget.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
