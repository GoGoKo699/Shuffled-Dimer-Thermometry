"""Simulate and decode a one-bit thermal measurement. Requires Python 3 and NumPy.

Run python3 examples/thermometer.py from the repository root. The simulator
uses the triplet count internally. Only the public settings, a binary outcome
and the total magnetization enter the decoder. The example uses ideal controls.
"""

import argparse
import math
from typing import NamedTuple

import numpy as np


PHASES = np.array([1, 1j, -1, -1j])  # exp(i phi)


class Record(NamedTuple):
    n: int
    w: np.ndarray
    phase: np.ndarray
    bit: np.ndarray
    magnetization: np.ndarray


def frequencies(n, c):
    """Uniform midpoint grid for S, multiplied by c / sqrt(n)."""
    size = math.ceil(16 * math.sqrt(n))
    # For a fixed bit budget, round size up with 1 << (size - 1).bit_length().
    return c * (np.arange(size) + 0.5) / (size * math.sqrt(n))


def simulate(n, beta, exchange, c, seed):
    """Generate one record for a preassigned array of exchange strengths."""
    rng = np.random.default_rng(seed)
    shots = len(exchange)
    w = rng.choice(frequencies(n, c), shots)
    phase = rng.choice(PHASES, shots)
    # The field is one. A singlet has zero magnetization.
    d = 1 + 2 * np.cosh(beta)
    k = rng.binomial(n, d / (d + np.exp(beta * exchange)))
    plus = rng.binomial(k, np.exp(beta) / d)
    minus = rng.binomial(k - plus, 1 / (1 + np.exp(beta)))
    # A shuffle preserves total magnetization. The phase probe reads K
    # without changing the conditional distribution of magnetization.
    mean_bit = (phase * np.exp(1j * w * k)).real
    bit = np.where(rng.random(shots) < (1 + mean_bit) / 2, 1, -1)
    return Record(n, w, phase, bit, plus - minus)


def inverse_root(b, w):
    """Solve F_b(z) = exp(i w) on the branch with z_b(0) = 1."""
    d = 1 + 2 * np.cosh(b)
    u = d * np.exp(1j * w) - 1
    return (u + np.sqrt(u * u - 4)) / (2 * np.exp(b))


def statistic(b, w, phase, bit, m):
    """Complex observation for trial inverse temperature b."""
    return 2 * bit * phase * inverse_root(b, w)**m


def decode(record, low, high):
    """Minimize the absolute complex moment residual on a fixed search grid."""
    n, w, phase, bit, m = record
    intervals = math.ceil((high - low) * math.sqrt(n * len(w)))
    grid = np.linspace(low, high, intervals + 1)
    best = (math.inf, low)
    # Process candidates in chunks to limit peak memory.
    chunk = max(1, 131072 // len(w))
    for start in range(0, len(grid), chunk):
        b = grid[start : start + chunk]
        values = statistic(b[:, None], w, phase, bit, m)
        residual = np.abs(np.mean(values, axis=1) - 1)
        i = np.argmin(residual)
        best = min(best, (float(residual[i]), float(b[i])))
    return best[1], best[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", type=int, default=1024)
    parser.add_argument("--shots", type=int, default=512)
    parser.add_argument("--beta", type=float, default=0.8)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--scale", type=float, default=0.35, help="frequency scale c")
    args = parser.parse_args()
    low, high = 0.5, 1.5
    if args.pairs < 1 or args.shots < 1 or args.seed < 0:
        parser.error("pairs and shots must be positive, and seed must be nonnegative")
    if not low <= args.beta <= high or not 0 < args.scale <= 0.5:
        parser.error("use 0.5 <= beta <= 1.5 and 0 < scale <= 0.5")

    # The decoder never sees this exchange schedule.
    exchange = 0.6 + 0.25 * np.sin(2 * np.pi * np.arange(args.shots) / 17)
    record = simulate(args.pairs, args.beta, exchange, args.scale, args.seed)
    estimate, residual = decode(record, low, high)
    print(f"{args.pairs} pairs per shot, {args.shots} shots, seed {args.seed}")
    print(f"True beta {args.beta:.6f}    estimated beta {estimate:.6f}")
    print(f"Squared error {(estimate - args.beta) ** 2:.6g}")
    print(f"Absolute moment residual {residual:.6g}")


if __name__ == "__main__":
    main()
