# Loss scales and the transition between them

[Overview](../README.md) · [Model and theorem](result.md) · [Loss scales and the transition between them](attenuation.md) · [Sources](../references/README.md)

## Loss estimates

Write p=1−η, k=j+1 and Z=T/(kη) for T distributed as Bin(k,η). The likelihood ratio gives Cⱼ=E√Z. Thus

```math
1-C_j=\frac12\,\mathbb E\!\left[\frac{(Z-1)^2}{(1+\sqrt Z)^2}\right].
```

For η≥η₀>0 this is comparable to p/(ηk), and −log Cⱼ has the same order since Cⱼ≥C₀=√η. Moreover 1−Cⱼ=(1+o(1))p/(8ηk) as k→∞ uniformly for p>0. Indeed the denominator factor differs from 1/4 by at most a constant times |Z−1|. By Cauchy–Schwarz the third absolute centered moment divided by the variance is O(√(p/k)+1/k), from E(T−kη)^4 ≤ 3(kηp)²+kηp. For p=0 all affinities are one.

Bounding the whole path by its largest weight gives λ_s≤C_(b−1)^s cos(π/(b+2)). Using the sine eigenvector on the highest w+1 charges yields λ_s≥C_(b−w)^s cos(π/(w+2)) for 1≤w≤b. First take w=ceil(b/2) for the uniform order. For fixed attenuation take w=ceil(b^(3/4)) to obtain the sharp coefficient, since each group loses O(1/w²)=o(1/b) from its path length.

## When depth and loss both matter

Suppose b→∞, n/(db²)→A in (0,∞), and np/(ηb)→B finite. Then V→exp(−A E(B/A)), where E(μ) is the bottom Dirichlet energy on (0,1) with quadratic form

```math
\int_0^1\!\left[\frac{|f'|^2}{2}+\frac{\mu|f(x)|^2}{8x}\right]dx,\qquad \|f\|_2=1.
```

To verify, set μ_b=dbp/η. For a nonnegative unit vector v on charges 0 through b, padded by zero on both ends, b² times one minus the Rayleigh quotient is

```math
\frac{b^2}{2}\sum_{j=-1}^b(v_{j+1}-v_j)^2+\sum_{j=0}^{b-1} b^2(1-C_j^d)v_jv_{j+1}.
```

Here the second sum is over internal edges. With mesh 1/(b+2), place v_j times √(b+2) at (j+1)/(b+2), interpolate linearly and set both boundary values to zero. The first term is the derivative energy times (b/(b+2))². On every compact subinterval away from zero the potential coefficients converge uniformly to μ/(8x) by the affinity expansion and μ_b→B/A. Smooth compactly supported trial functions give the upper limit by Riemann sums. They approximate the full form since |f(x)|²≤x||f'||₂² for zero boundary data, controlling its singular term. Nonnegative eigenvectors have bounded derivative energy by that trial bound. Equicontinuity and weak derivative compactness give a uniformly convergent subsequence, whose limit has unit norm by the mesh normalization. Restrict the nonnegative potential sum to x≥δ and then let δ decrease to zero. Weak lower semicontinuity for the derivative term proves the lower limit. The leftover group's log penalty is O(1/b²) by the finite path bounds. Raising λ_d to the number of full groups proves the limit.

[Reproduction and finite checks](../verification/README.md)
