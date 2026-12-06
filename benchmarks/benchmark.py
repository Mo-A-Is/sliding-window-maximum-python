"""Reproducible runtime comparison. Writes measured results to results.csv."""

import csv
import random
import statistics
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.sliding_window import max_sliding_window_brute, max_sliding_window_heap


def median_runtime(function, nums, k, repeats):
    samples = []
    for _ in range(repeats):
        start = time.perf_counter()
        function(nums, k)
        samples.append(time.perf_counter() - start)
    return statistics.median(samples)


def main():
    rng = random.Random(22000)
    cases = [
        (1000, 10),
        (1000, 100),
        (5000, 10),
        (5000, 100),
        (10000, 500),
        (20000, 1000),
    ]
    repeats = 5
    output = Path(__file__).with_name("results.csv")

    rows = []
    for n, k in cases:
        nums = [rng.randint(-1_000_000, 1_000_000) for _ in range(n)]
        # Check that both algorithms produce the same answer.
        expected = max_sliding_window_brute(nums, k)
        actual = max_sliding_window_heap(nums, k)
        if actual != expected:
            raise AssertionError(f"Output mismatch for n={n}, k={k}")

        brute_seconds = median_runtime(
            max_sliding_window_brute, nums, k, repeats
        )
        heap_seconds = median_runtime(
            max_sliding_window_heap, nums, k, repeats
        )
        rows.append({
            "n": n,
            "k": k,
            "repeats": repeats,
            "brute_median_seconds": f"{brute_seconds:.9f}",
            "heap_median_seconds": f"{heap_seconds:.9f}",
            "speedup": f"{brute_seconds / heap_seconds:.2f}",
        })
        print(rows[-1])

    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nMeasured results saved to {output}")


if __name__ == "__main__":
    main()
