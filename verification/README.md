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
