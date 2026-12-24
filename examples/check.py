"""Finite-system checks using NumPy. Run python3 -B examples/check.py.

The two directional Fisher informations for the untagged quantum state
are derivatives along specified paths. They are not the result of optimizing
over the nuisance direction. The finite examples illustrate the scaling.
"""

from itertools import permutations
from math import factorial

import numpy as np

from thermometer import PHASES, frequencies, statistic


def tensor_power(a, n):
    out = np.ones((1, 1))
    for _ in range(n):
        out = np.kron(out, a)
    return out


def pair_operators(beta, exchange):
    """Start in the two-spin computational basis, with spin equal to Pauli/2."""
    x = np.array([[0, 1], [1, 0]]) / 2
    y = np.array([[0, -1j], [1j, 0]]) / 2
    z = np.diag([0.5, -0.5])
    coupling = sum(np.kron(a, a) for a in (x, y, z)).real
    m = np.kron(z, np.eye(2)) + np.kron(np.eye(2), z)
    h = exchange * coupling - m
    energies, basis = np.linalg.eigh(h)
    weights = np.exp(-beta * energies)
    root = (basis * np.sqrt(weights / weights.sum())) @ basis.T
    rho = root @ root
    # A derivative at fixed J and one in the J direction. The Hamiltonian
    # commutes with the exchange coupling operator.
    def centered(a):
        return a @ rho - np.trace(a @ rho) * rho

    db = centered(-h)
    dj = centered(-beta * coupling)
    slope = -np.trace(m @ db) / np.trace(m @ dj)
    fixed_mean = db + slope * dj
    np.testing.assert_allclose(np.trace(m @ fixed_mean), 0, atol=1e-13)
    triplet = coupling + 0.75 * np.eye(4)
    return root, triplet, rho, fixed_mean, db


def check_moment(n, beta, root, triplet):
    """Enumerate probe paths and both signs. No count probabilities are used."""
    # Computational strings have M = n minus the number of down spins.
    m = n - np.array([bin(i).count("1") for i in range(4**n)])
    # The spin shuffle cannot affect M. A square root of the initial state
    # supplies amplitudes with one column per purifying basis vector.
    idle = tensor_power(root, n)
    errors = []
    for w in frequencies(n, 0.35):
        gate = np.eye(4) + np.expm1(1j * w) * triplet
        active = tensor_power(gate @ root, n)
        moment = 0j
        for phase in PHASES:
            for bit in (-1, 1):
                amplitudes = (idle + bit * phase * active) / 2
                joint = np.sum(np.abs(amplitudes) ** 2, axis=1)
                moment += joint @ statistic(beta, w, phase, bit, m) / len(PHASES)
        errors.append(abs(moment - 1))
    np.testing.assert_allclose(errors, 0, atol=2e-11)
    return max(errors)


def raw_information(n, rho, fixed_mean, db):
    """Differentiate the tensor product, average every permutation, then use QFI."""
    state = tensor_power(rho, n)
    matrices = [state]
    for tangent in (fixed_mean, db):
        matrices.append(sum(
            np.kron(np.kron(tensor_power(rho, i), tangent), tensor_power(rho, n - 1 - i))
            for i in range(n)
        ))
    matrices = np.stack(matrices)
    twirl = np.zeros_like(matrices)
    indices = np.arange(4**n).reshape((2,) * (2 * n))
    for perm in permutations(range(2 * n)):
        order = indices.transpose(perm).ravel()
        twirl += matrices[:, order[:, None], order[None, :]]
    twirl /= factorial(2 * n)
    vals, vecs = np.linalg.eigh(twirl[0])
    np.testing.assert_allclose(vals.sum(), 1, atol=1e-12)
    np.testing.assert_array_less(0, vals)
    derivatives = vecs.T @ twirl[1:] @ vecs
    return np.sum(2 * abs(derivatives)**2 / (vals[:, None] + vals), axis=(1, 2))


def sector_information(n, beta, exchange):
    """Add one spin-0 or spin-1 representation at a time.

    Each entry q[l] is the probability at total spin l and M = l. Appending a
    triplet to spin l produces spins l+1, l and l-1, except that spin zero
    gives only spin one. The Boltzmann weight on each highest-weight vector
    changes by the factor for the corresponding change of total spin.
    """
    energies = np.array([exchange, -1, 0, 1])  # negative energies up to a shift
    p = np.exp(beta * energies)
    p /= p.sum()
    fixed_j = p * (energies - p @ energies)
    # At fixed magnetization, p_plus - p_minus is constant while
    # p_plus / p_minus = exp(2 beta) and p_zero = exp(-beta) p_plus.
    d = -2 * p[1] * p[3] / (p[3] - p[1])
    d_zero = np.exp(-beta) * d - p[2]
    fixed_mean = np.array([-2 * d - d_zero, d, d_zero, d])

    def add(q, weight):
        singlet, minus, zero, plus = weight
        out = np.zeros(len(q) + 1)
        out[:-1] += singlet * q
        out[:-2] += minus * q[1:]
        out[1:-1] += zero * q[1:]
        out[1:] += plus * q
        return out

    q = np.array([1.0])
    dq = [np.zeros(1), np.zeros(1)]
    for _ in range(n):
        dq = [add(tangent, p) + add(q, dp)
              for tangent, dp in zip(dq, (fixed_mean, fixed_j))]
        q = add(q, p)

    # Within sector l, the gap g = l - M runs from 0 to 2l.
    # Its unnormalized weight is exp(-beta g) and its score adds -g.
    gap = np.arange(2 * n + 1)
    sums = [np.cumsum(gap**k * np.exp(-beta * gap))[::2] for k in range(3)]
    np.testing.assert_allclose(q @ sums[0], 1, rtol=2e-12)
    score = np.divide(dq, q, out=np.zeros_like(dq), where=q > 0)
    return (score**2 * sums[0] - 2 * score * sums[1] + sums[2]) @ q


def main():
    beta, exchange = 0.8, 0.6
    root, triplet, rho, fixed_mean, db = pair_operators(beta, exchange)
    print("Pairs    max moment error    max information discrepancy")
    for n in (1, 2, 3):
        error = check_moment(n, beta, root, triplet)
        raw = raw_information(n, rho, fixed_mean, db)
        sectors = sector_information(n, beta, exchange)
        np.testing.assert_allclose(raw, sectors, rtol=0, atol=2e-11)
        print(f"{n:5d}    {error:16.3e}    {max(abs(raw - sectors)):27.3e}")

    print("Pairs    fixed-mean information    fixed-J information")
    for n in (4, 16, 64, 256, 1024):
        mean_info, j_info = sector_information(n, beta, exchange)
        print(f"{n:5d}    {mean_info:22.6f}    {j_info:19.6f}")


if __name__ == "__main__":
    main()
