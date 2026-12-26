"""Independent finite checks of sampled-pair thermometry. Requires NumPy."""
from itertools import combinations, permutations, product
from math import comb

import numpy as np

from check import pair_operators
from sampled import correction, residual
from thermometer import PHASES, statistic

TOL = 1e-10


def direct(n, k, beta, w):
    """Enumerate both signs, four settings, H and projections at every K."""
    probs = np.exp(beta * np.array([-1, 0, 1]))
    probs /= probs.sum()
    law = np.ones(1)
    errors = []
    for total in range(n + 1):
        m = np.arange(-total, total + 1)
        y = 0j
        for h in range(max(0, k + total - n), min(k, total) + 1):
            ph = comb(total, h) * comb(n - total, k - h) / comb(n, k)
            for phase, bit in product(PHASES, (-1, 1)):
                weight = (1 + bit * (phase * np.exp(1j * w * h)).real) / 8
                y += ph * weight * (law @ statistic(beta, w * k / n, phase, bit, m))
        g = law @ correction(n, k, beta, w, m)
        errors.append(abs(y - g))
        if (n, k, total) == (12, 3, 5):
            np.testing.assert_allclose(y, 0.973460998089856 + 0.000261738116770j,
                                       atol=TOL, rtol=0)
            print(f"12 pairs, 3 sampled, 5 triplets    mean Y = {y:.12f}")
        law = np.convolve(law, probs)
    np.testing.assert_allclose(errors, 0, atol=TOL, rtol=0)
    return max(errors)


def coefficients(n, k, beta, w):
    """Compare individual G(M) with a contour sum of direct population products.

    For each subset of j distinct entries average the centered product.
    Extract the jth Taylor coefficient by integration on a small circle.
    This avoids both scaled recurrences used by the decoder.
    """
    r = k / n
    a = np.exp(1j * w * r)
    v = a * np.expm1(-1j * w)
    s = 0.05 * np.exp(2j * np.pi * np.arange(512) / 512)
    population = np.array([1 - r] * k + [-r] * (n - k))
    weights = np.zeros_like(s)
    for j in range(n + 1):
        mean = sum(np.prod(q) for q in combinations(population, j)) / comb(n, j)
        weights += mean * (v / s)**j
    d = (1 + 2 * np.cosh(beta)) * (a + r * v + s) - 1
    z = (d + np.sqrt(d * d - 4)) / (2 * np.exp(beta))
    m = np.arange(-n, n + 1)
    reference = (z**m[:, None] * weights).mean(axis=1)
    actual = correction(n, k, beta, w, m)
    np.testing.assert_allclose(actual, reference, atol=TOL, rtol=0)
    return max(abs(reference - actual))


def physical():
    """Use two Gibbs dimers, one actual phase interaction and all 24 shuffles."""
    beta, w = 0.8, 0.24
    _, triplet, rho, _, _ = pair_operators(beta, 0.6)
    state = np.kron(rho, rho)
    gate = np.eye(4) + np.expm1(1j * w) * triplet
    idx = np.arange(16).reshape((2,) * 4)
    perms = [idx.transpose(p).ravel() for p in permutations(range(4))]

    def twirl(mat):
        return sum(mat[np.ix_(p, p)] for p in perms) / len(perms)

    mixed = twirl(state)
    m = 2 - np.array([bin(i).count("1") for i in range(16)])
    mean = 0j
    for phase in PHASES:
        branches = []
        for bit in (-1, 1):
            answers = []
            for op in (np.kron(gate, np.eye(4)), np.kron(np.eye(4), gate)):
                kraus = (np.eye(16) + bit * phase * op) / 2
                answers.append(twirl(kraus @ state @ kraus.conj().T))
            np.testing.assert_allclose(*answers, atol=TOL, rtol=0)
            branches.append(answers[0])
            mean += answers[0].diagonal() @ residual(2, 1, beta, w, phase, bit, m) / 4
        np.testing.assert_allclose(sum(branches), mixed, atol=TOL, rtol=0)
    np.testing.assert_allclose(mean, 0, atol=TOL, rtol=0)
    return abs(mean)


def main():
    tests = [(1, 1, 0.8, 0.2), (2, 1, 0.7, 0.2), (12, 3, 0.7, 0.3),
             (17, 1, 0.5, 0.15), (24, 12, 1.0, 0.04), (24, 23, 1.5, 0.03),
             (24, 24, 0.8, 0.06), (64, 7, 0.55, 0.09)]
    maximum = max(direct(*row) for row in tests)
    print(f"Maximum conditional residual     {maximum:.3e}")
    peak = max(coefficients(8, k, 0.9, 0.06) for k in range(1, 9))
    print(f"Maximum correction discrepancy   {peak:.3e}")
    print(f"Four-spin physical residual      {physical():.3e}")


if __name__ == "__main__":
    main()
