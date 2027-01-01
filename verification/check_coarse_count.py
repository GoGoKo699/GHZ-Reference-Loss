"""Propagate entangled reference pairs crossing the readout partition."""
from itertools import product
from math import comb, sqrt
import numpy as np


def pair_after_loss(eta):
    # Reference state (|00> + |11>)/sqrt(2), hard cap 1.
    ket = np.array([1., 0., 0., 1.]) / sqrt(2)
    loss = [np.diag([1., sqrt(eta)]), np.array([[0., sqrt(1-eta)], [0., 0.]])]
    rho = np.zeros((4, 4))
    for left, right in product(loss, repeat=2):
        branch = np.kron(left, right) @ ket
        rho += np.outer(branch, branch)
    return rho


def count_law(eta, k, z, dephase=False):
    # Two readout blocks, crossed by k independent entangled pairs.
    # Reference modes ordered by pair, signals all equal in either branch.
    pair = pair_after_loss(eta)
    if dephase:
        pair = np.diag(np.diag(pair))
    flip = np.zeros((4, 4))
    flip[1, 2] = flip[2, 1] = 1.
    effects = [(np.eye(4) + sign * flip) / 2 for sign in (1, -1)]
    # These effects preserve local total charge, so the phase average is implicit.
    for e in effects:
        charge = np.diag([0., 1., 1., 2.])
        np.testing.assert_allclose(charge @ e, e @ charge)
    law = np.zeros(3)
    for bits in product((0, 1), repeat=2*k):
        # Trace out reference pairs separately, keeping both GHZ cross terms.
        count = sum(bits[0::2]) % 2 + sum(bits[1::2]) % 2
        for a, b in product((0, 1), repeat=2):
            v = (1. if a == b else z) / 2
            for j in range(0, 2*k, 2):
                x, y = [effects[i][2*b:2*b+2, 2*a:2*a+2] for i in bits[j:j+2]]
                v *= np.trace(pair @ np.kron(x, y))
            law[count] += v
    return law


def check():
    n = 0
    for eta, k, z in product((0.25, 0.5, 1.), (1, 2, 3), (1, -1)):
        law = count_law(eta, k, z)
        r = (eta / 2)**k
        expected = [comb(2, j) * (1 + z*r*(-1)**j) / 4 for j in range(3)]
        np.testing.assert_allclose(law, expected, rtol=0, atol=1e-12)
        n += 1
    a, b = [count_law(0.5, 1, z) for z in (1, -1)]
    np.testing.assert_allclose(a, [0.3125, 0.375, 0.3125])
    np.testing.assert_allclose(b, [0.1875, 0.625, 0.1875])
    # Preserve single-mode marginals but delete the joint reference coherence.
    c, d = [count_law(0.5, 1, z, dephase=True) for z in (1, -1)]
    np.testing.assert_allclose(c, d, rtol=0, atol=1e-12)
    if np.abs(a-b).sum() / 2 < 0.24:
        raise ValueError("The coherent reference must give a distinguishable count")
    print(f"{n} crossed-pair laws passed. Two-site TV before blur 0.25, dephased 0.")


if __name__ == "__main__":
    check()
