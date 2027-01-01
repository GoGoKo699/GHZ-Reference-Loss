"""The test computes finite path optima using neighboring binomial affinities and verifies that a common bright-or-vacuum choice outperforms a fixed one-photon cap at the same mean."""
from math import comb, sqrt, ceil
import numpy as np

def value(k, eta):
    path = np.zeros((k+1,k+1))
    for j in range(k):
        c = sum(sqrt(comb(j,l)*comb(j+1,l))*(1-eta)**l*
                eta**(j+.5-l) for l in range(j+1))
        path[j,j+1] = path[j+1,j] = c/2
    return np.linalg.eigvalsh(path)[-1]

for n in (8,16,32):
    eta = .8
    k = ceil(sqrt(n)+n*(1-eta)/eta)
    lottery = value(k,eta)**n/k
    fixed = value(1,eta)**n
    print(n,lottery,fixed)
    assert lottery > fixed
    assert abs(fixed-(sqrt(eta)/2)**n)<1e-12
print("OK")
