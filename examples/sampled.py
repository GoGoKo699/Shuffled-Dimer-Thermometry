"""One-bit thermometry from k inspected pairs and a fully shuffled tray.

Run python3 -B examples/sampled.py. Requires NumPy. The source hides both
triplet counts. The receiver uses the settings, bit and magnetization only.
"""
import argparse
import math

import numpy as np

from thermometer import PHASES, Record, frequencies, statistic


def correction(n, k, b, w, m, degree=None):
    """Compute G_b(M) by two scaled recurrences. None keeps all terms."""
    if not 1 <= k <= n:
        raise ValueError("sample size must lie between 1 and n")
    stop = n if degree is None else min(n, degree)
    if stop < 0:
        raise ValueError("negative truncation degree")
    if k == n:
        return np.ones(np.broadcast(b, w, m).shape, dtype=complex)

    r = k / n
    a = np.exp(1j * w * r)
    v = a * np.expm1(-1j * w)
    u = a + r * v
    d = 1 + 2 * np.cosh(b)
    q = d * u - 1
    disc = q * q - 4
    root = np.sqrt(disc)
    z = (q + root) / (2 * np.exp(b))

    # f_j and h_j absorb reciprocal powers of n and j! separately.
    f0, f1 = 1.0, 0.0
    h0 = z**m
    h1 = (m / n) * d * h0 / root
    total = h0
    for j in range(1, stop):
        f2 = (-n / ((n - j) * (j + 1))) * (
            (1 - 2 * r) * j * v * f1 + k * (1 - r) * v * v * f0
        )
        h2 = (
            d * d * ((m / n)**2 - ((j - 1) / n)**2) * h0
            - q * d * ((2 * j - 1) / n) * h1
        ) / disc
        total = total + f2 * h2
        f0, f1 = f1, f2
        h0, h1 = h1, h2
    return total


def residual(n, k, b, w, phase, bit, m, degree=None):
    y = statistic(b, w * (k / n), phase, bit, m)
    return y - correction(n, k, b, w, m, degree)


def simulate(n, k, beta, exchange, scale, resolution, seed):
    """Generate the sampled count by a uniform draw without replacement."""
    rng = np.random.default_rng(seed)
    shots = len(exchange)
    w = rng.choice(frequencies(k, scale), shots) * math.sqrt(resolution / k)
    phase = rng.choice(PHASES, shots)
    d = 1 + 2 * np.cosh(beta)
    total = rng.binomial(n, d / (d + np.exp(beta * exchange)))
    sampled = rng.hypergeometric(total, n - total, k)
    plus = rng.binomial(total, np.exp(beta) / d)
    minus = rng.binomial(total - plus, 1 / (1 + np.exp(beta)))
    mean = (phase * np.exp(1j * w * sampled)).real
    bit = np.where(rng.random(shots) < (1 + mean) / 2, 1, -1)
    return Record(n, w, phase, bit, plus - minus)


def decode(record, k, low, high, resolution, degree=None):
    """Grid estimator. k and resolution belong to the public design."""
    n, w, phase, bit, m = record
    intervals = math.ceil((high - low) * math.sqrt(resolution * len(w)))
    grid = np.linspace(low, high, intervals + 1)
    best = (math.inf, low)
    chunk = max(1, 32768 // len(w))
    for start in range(0, len(grid), chunk):
        b = grid[start:start + chunk]
        values = residual(n, k, b[:, None], w, phase, bit, m, degree)
        score = np.abs(values.mean(axis=1))
        i = np.argmin(score)
        best = min(best, (float(score[i]), float(b[i])))
    return best[1], best[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", type=int, default=128)
    parser.add_argument("--sample", type=int, default=32)
    parser.add_argument("--shots", type=int, default=512)
    parser.add_argument("--beta", type=float, default=0.8)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--scale", type=float, default=0.25)
    parser.add_argument("--resolution", type=float, help="defaults to sample size")
    parser.add_argument("--degree", type=int, help="Taylor cutoff, defaults to all terms")
    args = parser.parse_args()
    n, k = args.pairs, args.sample
    resolution = k if args.resolution is None else args.resolution
    low, high = 0.5, 1.5
    if not 1 <= k <= n or not 1 <= resolution <= k:
        parser.error("require 1 <= resolution <= sample <= pairs")
    if args.shots < 1 or args.seed < 0 or (args.degree is not None and args.degree < 0):
        parser.error("require positive shots and nonnegative seed and degree")
    if not low <= args.beta <= high or not 0 < args.scale <= 0.35:
        parser.error("use 0.5 <= beta <= 1.5 and 0 < scale <= 0.35")
    exchange = 0.6 + 0.25 * np.sin(2 * np.pi * np.arange(args.shots) / 17)
    data = simulate(n, k, args.beta, exchange, args.scale, resolution, args.seed)
    with np.errstate(over="raise", invalid="raise"):
        estimate, score = decode(data, k, low, high, resolution, args.degree)
    print(f"{k} of {n} pairs sampled per shot, {args.shots} shots, seed {args.seed}")
    print(f"True beta {args.beta:.6f}    estimated beta {estimate:.6f}")
    print(f"Squared error {(estimate - args.beta) ** 2:.6g}")
    print(f"Absolute centered residual {score:.6g}")


if __name__ == "__main__":
    main()
