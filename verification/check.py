"""Finite checks for GHZ Reference Loss. Run with assertions enabled."""

if not __debug__:
    raise RuntimeError("Enable Python assertions to run these checks.")

import numpy as np, math, itertools

def affinity(k, e):
    return sum((math.sqrt(math.comb(k, l) * math.comb(k + 1, l)) * (1 - e) ** l * e ** (k + 0.5 - l) for l in range(k + 1)))

def exact(m, b, e):
    states = list(itertools.product(range(b + 1), repeat=m))
    T = np.zeros((len(states), len(states)))
    for i, x in enumerate(states):
        if max(x) == b:
            continue
        y = tuple((k + 1 for k in x))
        j = states.index(y)
        T[i, j] = T[j, i] = math.prod((affinity(k, e) for k in x)) / 2
    return np.linalg.eigvalsh(T)[-1]

def compact(m, b, e):
    z = [sum((math.comb(k, t) * e ** t * (1 - e) ** (k - t) * math.sqrt(t / (k * e)) for t in range(k + 1))) ** m / 2 for k in range(1, b + 1)]
    return np.linalg.eigvalsh(np.diag(z, 1) + np.diag(z, -1))[-1]
for e in (0.23, 0.76, 1):
    for b in (1, 2, 3):
        w = [1] + [compact(m, b, e) for m in range(1, 12)]
        for m in (1, 2, 3):
            assert abs(exact(m, b, e) - w[m]) < 1e-11
        for d in range(1, 7):
            dp = [1.0]
            for n in range(1, 12):
                dp.append(max((dp[n - i] * w[i] for i in range(1, min(n, d) + 1))))
                assert abs(dp[n] - w[d] ** (n // d) * w[n % d]) < 1e-11
assert abs(compact(2, 2, 0.76) - compact(1, 2, 0.76) ** 2) > 0.01
print('27 full occupation-space comparisons and 594 partition optima agree. Treating an entangled pair as product tokens is rejected.')

# Directly propagate a two-site coherent reference through beam splitters.
# Compare local sign parity and an arbitrary joint binary measurement.
for eta in (.25,.61,.95):
    cap=2
    amps=np.array([1.,2.,3.])/math.sqrt(14)
    ket=np.zeros((3,3))
    np.fill_diagonal(ket,amps)
    ref=ket.ravel()
    kraus=[]
    for lost in range(cap+1):
        a=np.zeros((3,3))
        for j in range(lost,cap+1):
            a[j-lost,j]=math.sqrt(math.comb(j,lost)*eta**(j-lost)*(1-eta)**lost)
        kraus.append(a)
    out=np.zeros((9,9))
    for a,b in itertools.product(kraus,repeat=2):
        z=np.kron(a,b)@ref
        out+=np.outer(z,z)
    shifted=np.zeros_like(out)
    for j,k in itertools.product(range(2),repeat=2):
        i=3*j+k
        shifted[i+4,i]=out[i+4,i]
    direct=np.linalg.svd(shifted,compute_uv=False).sum()
    prediction=sum(amps[j]*amps[j+1]*affinity(j,eta)**2 for j in range(2))
    assert abs(direct-shifted.sum())<1e-12
    assert abs(direct-prediction)<1e-12
print("Local parity matches the trace norm after three direct two-site loss simulations.")
