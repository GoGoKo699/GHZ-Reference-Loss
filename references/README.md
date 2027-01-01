# Scientific context

Skotiniotis, Dür and Sekatski, [Macroscopic superpositions require tremendous measurement devices](https://arxiv.org/abs/1705.07053), motivate accounting for the apparatus as a quantum phase reference. Kołodyński and Demkowicz-Dobrzański, [Phase estimation without a priori knowledge in the presence of loss](https://arxiv.org/abs/1006.0734), derive the adjacent binomial affinities and optimal eigenvector in a single interferometer. Here the apparatus is distributed under independent local phases with bounded site entanglement depth, and the result is the exact attainable GHZ sign visibility, including multimode converse and the joint depth–loss limit.

## Background reading

[S. D. Bartlett, T. Rudolph and R. W. Spekkens, Reference frames, superselection rules, and quantum information, arXiv v3 (2007)](https://arxiv.org/pdf/quant-ph/0610030)

Sections II.B and IV.A explain the photon-number rule and relational phase. Apply their phase average independently at every station. A coherence between the two GHZ branches then needs an opposite one-photon shift in every reference. The analysis below tracks that coherence through loss.

[Overview](../README.md) · [Model](../science/result.md) · [Learning guide](../learning/README.md)

## Restricted readout

[GHZ-Readout-Resolution](https://github.com/GoGoKo699/GHZ-Readout-Resolution/blob/abb4d2714fa8fa6a1f1e6534cf441f57f43ec0f8/science/bandwidth.md) derives the calibrated count bound using Gaussian approximation. The [joint measurement](../science/coarse-count.md) uses the trace norm of the surviving charge shift to extend that bound to distributed optical references. This repository supplies the optimal reference state and its local measurements.
