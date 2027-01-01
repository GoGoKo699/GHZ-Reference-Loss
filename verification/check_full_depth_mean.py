"""What survives loss at full reference depth?"""
from itertools import product
from math import sqrt, isclose

b = .01
for n in (2, 3, 5):
    eta = .5
    coherence = 0.
    for mask in product((0, 1), repeat=n):
        vacuum = sqrt(1-b) if not any(mask) else 0.
        bright = sqrt(b)
        for lost in mask:
            bright *= sqrt(1-eta) if lost else sqrt(eta)
        coherence += vacuum*bright
    assert isclose(coherence, sqrt(b*(1-b))*eta**(n/2), rel_tol=1e-12)
    print(n, "sites", coherence)
print("OK")
