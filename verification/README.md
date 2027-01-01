# Finite checks

Use Python 3.10 or later and NumPy. From the repository root run

```bash
python3 verification/check.py
```

The expected result is

```text
27 full occupation-space comparisons and 594 partition optima agree. Treating an entangled pair as product tokens is rejected.
Local parity matches the trace norm after three direct two-site loss simulations.
```

The script builds 27 full occupation-space matrices, compares their largest eigenvalues with the one-dimensional formula and solves 594 partition problems by exhaustive dynamic programming. It also detects the failure of replacing an entangled group with product references. The [mathematical argument](../science/result.md) supplies the general guarantee. These examples test finite identities and implementation assumptions.

[Overview](../README.md) · [Source code](check.py) · [Second part of the proof](../science/attenuation.md)

## Mean photons and rare bright references

[Proof](../science/average-budget.md)

Run `python3 verification/check_average_budget.py` from the repository root with NumPy. The test computes finite path optima using neighboring binomial affinities and verifies that a common bright-or-vacuum choice outperforms a fixed one-photon cap at the same mean. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.

## Neutral bits

Run `python3 verification/check_coarse_count.py` with NumPy. The [code](check_coarse_count.py) propagates vacuum loss on one to three entangled reference pairs spanning two different detector blocks. It traces each pair against the charge-preserving effects and collects the count after local parity amplification. The 18 cases compare both signs at three transmission values to the [count law](../science/coarse-count.md) with absolute tolerance 10⁻¹². Removing only the pair coherence leaves the single-site marginals intact and erases the sign. These checks test the encoding before Gaussian blur.

```text
18 crossed-pair laws passed. Two-site TV before blur 0.25, dephased 0.
```

## What survives loss at full reference depth?

From the project root run `python3 verification/check_full_depth_mean.py` with assertions enabled. Expect `OK` on the final line. The [derivation](../science/full-depth-mean.md) explains the finite example and its limits.
