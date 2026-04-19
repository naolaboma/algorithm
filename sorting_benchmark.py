#!/usr/bin/env python3
"""Assignment #1 benchmark for classic sorting algorithms.

Implements:
- Insertion Sort
- Merge Sort
- Heap Sort
- Quick Sort
- Selection Sort

Then benchmarks each algorithm across input size and presortedness values.
"""

from __future__ import annotations

import argparse
import csv
import random
import statistics
import time
from collections import defaultdict
from pathlib import Path
from typing import Callable

SortFn = Callable[[list[int]], None]
INSERTION_CUTOFF = 16


def insertion_sort(arr: list[int]) -> None:
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key


def selection_sort(arr: list[int]) -> None:
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]


def merge_sort(arr: list[int]) -> None:
    n = len(arr)
    if n < 2:
        return

    aux = [0] * n

    def _sort(lo: int, hi: int) -> None:
        if hi - lo <= 1:
            return

        mid = (lo + hi) // 2
        _sort(lo, mid)
        _sort(mid, hi)

        # Skip merging if already in order.
        if arr[mid - 1] <= arr[mid]:
            return

        i, j, k = lo, mid, lo
        while i < mid and j < hi:
            if arr[i] <= arr[j]:
                aux[k] = arr[i]
                i += 1
            else:
                aux[k] = arr[j]
                j += 1
            k += 1

        while i < mid:
            aux[k] = arr[i]
            i += 1
            k += 1

        while j < hi:
            aux[k] = arr[j]
            j += 1
            k += 1

        arr[lo:hi] = aux[lo:hi]

    _sort(0, n)


def _sift_down(arr: list[int], start: int, end: int) -> None:
    root = start
    while True:
        child = 2 * root + 1
        if child > end:
            return

        swap_idx = root
        if arr[swap_idx] < arr[child]:
            swap_idx = child

        right = child + 1
        if right <= end and arr[swap_idx] < arr[right]:
            swap_idx = right

        if swap_idx == root:
            return

        arr[root], arr[swap_idx] = arr[swap_idx], arr[root]
        root = swap_idx


def heap_sort(arr: list[int]) -> None:
    n = len(arr)
    if n < 2:
        return

    for start in range((n - 2) // 2, -1, -1):
        _sift_down(arr, start, n - 1)

    for end in range(n - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        _sift_down(arr, 0, end - 1)


def _insertion_sort_range(arr: list[int], lo: int, hi: int) -> None:
    for i in range(lo + 1, hi + 1):
        key = arr[i]
        j = i - 1
        while j >= lo and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key


def quick_sort(arr: list[int]) -> None:
    n = len(arr)
    if n < 2:
        return

    stack: list[tuple[int, int]] = [(0, n - 1)]

    while stack:
        lo, hi = stack.pop()

        while hi - lo > INSERTION_CUTOFF:
            mid = (lo + hi) // 2

            # Median-of-three pivot arrangement to reduce bad partitions.
            if arr[mid] < arr[lo]:
                arr[mid], arr[lo] = arr[lo], arr[mid]
            if arr[hi] < arr[lo]:
                arr[hi], arr[lo] = arr[lo], arr[hi]
            if arr[hi] < arr[mid]:
                arr[hi], arr[mid] = arr[mid], arr[hi]

            pivot = arr[mid]
            i, j = lo, hi

            while True:
                while arr[i] < pivot:
                    i += 1
                while arr[j] > pivot:
                    j -= 1
                if i >= j:
                    break
                arr[i], arr[j] = arr[j], arr[i]
                i += 1
                j -= 1

            left = (lo, j)
            right = (j + 1, hi)

            # Process the smaller partition first, push the larger one.
            if (left[1] - left[0]) < (right[1] - right[0]):
                if right[0] < right[1]:
                    stack.append(right)
                lo, hi = left
            else:
                if left[0] < left[1]:
                    stack.append(left)
                lo, hi = right

        if lo < hi:
            _insertion_sort_range(arr, lo, hi)


ALGORITHMS: list[tuple[str, SortFn]] = [
    ("insertion", insertion_sort),
    ("merge", merge_sort),
    ("heap", heap_sort),
    ("quick", quick_sort),
    ("selection", selection_sort),
]


def generate_input(n: int, presortedness: float, rng: random.Random) -> list[int]:
    if n < 0:
        raise ValueError("n must be non-negative")
    if not 0.0 <= presortedness <= 1.0:
        raise ValueError("presortedness must be in [0, 1]")

    arr = list(range(n))

    if presortedness == 1.0:
        return arr

    if presortedness == 0.0:
        arr.reverse()
        return arr

    if presortedness == 0.5:
        rng.shuffle(arr)
        return arr

    # For values other than {0, 0.5, 1}, perturb a sorted array.
    swaps = max(1, int((1.0 - presortedness) * n))
    for _ in range(swaps):
        i = rng.randrange(n)
        j = rng.randrange(n)
        arr[i], arr[j] = arr[j], arr[i]
    return arr


def benchmark(
    start: int,
    stop: int,
    step: int,
    rep: int,
    presortedness_values: list[float],
    seed: int,
) -> list[dict[str, object]]:
    if start <= 0:
        raise ValueError("start must be > 0")
    if stop < start:
        raise ValueError("stop must be >= start")
    if step <= 0:
        raise ValueError("step must be > 0")
    if rep <= 0:
        raise ValueError("rep must be > 0")

    rng = random.Random(seed)
    rows: list[dict[str, object]] = []

    for n in range(start, stop + 1, step):
        for presortedness in presortedness_values:
            for trial in range(1, rep + 1):
                original = generate_input(n, presortedness, rng)
                expected = sorted(original)

                for name, fn in ALGORITHMS:
                    arr = original.copy()
                    t0 = time.perf_counter_ns()
                    fn(arr)
                    elapsed_ns = time.perf_counter_ns() - t0

                    if arr != expected:
                        raise RuntimeError(
                            f"{name} sort failed correctness check for n={n}, "
                            f"presortedness={presortedness}, trial={trial}"
                        )

                    rows.append(
                        {
                            "n": n,
                            "presortedness": presortedness,
                            "trial": trial,
                            "algorithm": name,
                            "time_ns": elapsed_ns,
                            "time_ms": elapsed_ns / 1_000_000.0,
                        }
                    )

    return rows


def summarize(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    grouped: dict[tuple[int, float, str], list[float]] = defaultdict(list)

    for row in rows:
        key = (
            int(row["n"]),
            float(row["presortedness"]),
            str(row["algorithm"]),
        )
        grouped[key].append(float(row["time_ms"]))

    summary: list[dict[str, object]] = []

    for (n, presortedness, algorithm), values in sorted(grouped.items()):
        stddev = statistics.stdev(values) if len(values) > 1 else 0.0
        summary.append(
            {
                "n": n,
                "presortedness": presortedness,
                "algorithm": algorithm,
                "runs": len(values),
                "mean_ms": statistics.mean(values),
                "median_ms": statistics.median(values),
                "min_ms": min(values),
                "max_ms": max(values),
                "stdev_ms": stddev,
            }
        )

    return summary


def write_csv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def build_report_text(
    start: int,
    stop: int,
    step: int,
    rep: int,
    presortedness_values: list[float],
    seed: int,
    summary_rows: list[dict[str, object]],
) -> str:
    max_n = max(int(row["n"]) for row in summary_rows)
    fastest_counts: dict[str, int] = defaultdict(int)

    by_condition: dict[tuple[int, float], list[dict[str, object]]] = defaultdict(list)
    for row in summary_rows:
        by_condition[(int(row["n"]), float(row["presortedness"]))].append(row)

    for condition_rows in by_condition.values():
        best = min(condition_rows, key=lambda r: float(r["mean_ms"]))
        fastest_counts[str(best["algorithm"])] += 1

    lines: list[str] = []
    lines.append("# Assignment #1 Report (Generated)")
    lines.append("")
    lines.append("## 1. Implementation Approach")
    lines.append("- Implemented all five required algorithms in Python.")
    lines.append("- Sorting methods operate in-place on copied input arrays.")
    lines.append("- Quick Sort uses median-of-three pivoting and insertion-sort cutoff for better practical performance.")
    lines.append("- Merge Sort uses one auxiliary array reused across recursive calls.")
    lines.append("")
    lines.append("## 2. Experimental Setup")
    lines.append(f"- Input size range: start={start}, stop={stop}, step={step}")
    lines.append(f"- Repetitions per condition (rep): {rep}")
    lines.append(f"- Presortedness values: {presortedness_values}")
    lines.append(f"- Random seed: {seed}")
    lines.append("- Timing function: time.perf_counter_ns()")
    lines.append("- Fairness: the same generated input is copied and given to each algorithm.")
    lines.append("")
    lines.append("## 3. High-Level Performance Observations")
    if fastest_counts:
        sorted_fast = sorted(fastest_counts.items(), key=lambda p: (-p[1], p[0]))
        winners = ", ".join(f"{name} ({count})" for name, count in sorted_fast)
        lines.append(f"- Number of conditions where each algorithm had the best mean runtime: {winners}")
    lines.append("- Insertion Sort typically performs very well on fully sorted or near-sorted data.")
    lines.append("- Selection Sort generally remains slow because it always performs O(n^2) comparisons.")
    lines.append("- Merge/Heap/Quick tend to scale better as n increases, consistent with O(n log n) expectations.")
    lines.append("")
    lines.append("## 4. Largest Input Size Snapshot")

    for p in presortedness_values:
        subset = [
            row
            for row in summary_rows
            if int(row["n"]) == max_n and float(row["presortedness"]) == p
        ]
        subset.sort(key=lambda r: float(r["mean_ms"]))
        lines.append(f"### presortedness = {p}")
        lines.append("| Algorithm | Mean (ms) | Min (ms) | Max (ms) |")
        lines.append("|---|---:|---:|---:|")
        for row in subset:
            lines.append(
                "| "
                f"{row['algorithm']} | {float(row['mean_ms']):.3f} | "
                f"{float(row['min_ms']):.3f} | {float(row['max_ms']):.3f} |"
            )
        lines.append("")

    lines.append("## 5. Comparison with Theory")
    lines.append("- Expected complexities:")
    lines.append("  - Insertion Sort: O(n^2), but O(n) on already sorted input")
    lines.append("  - Selection Sort: O(n^2) in all cases")
    lines.append("  - Merge Sort: O(n log n)")
    lines.append("  - Heap Sort: O(n log n)")
    lines.append("  - Quick Sort: average O(n log n), worst-case O(n^2)")
    lines.append("- Measured behavior should broadly follow these trends, with Python runtime overhead causing small deviations.")
    lines.append("")
    lines.append("## 6. Assumptions")
    lines.append("- Input arrays contain distinct integers in the range [0, n-1].")
    lines.append("- For presortedness values other than {0, 0.5, 1}, a swap-based perturbation model is used.")
    lines.append("- Benchmarking was run on a general-purpose machine with potential background OS interference.")
    lines.append("")
    lines.append("## 7. Files Produced")
    lines.append("- `raw_results_*.csv`: one row per execution")
    lines.append("- `summary_results_*.csv`: aggregated statistics by condition")
    lines.append("- This report file")

    return "\n".join(lines)


def generate_plots(
    summary_rows: list[dict[str, object]],
    presortedness_values: list[float],
    output_dir: Path,
    tag: str,
) -> list[Path]:
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("Plot generation skipped: matplotlib is not installed.")
        print("Install it with: pip install matplotlib")
        return []

    created_plots: list[Path] = []

    for p in presortedness_values:
        subset = [
            row for row in summary_rows if float(row["presortedness"]) == float(p)
        ]
        if not subset:
            continue

        by_algorithm: dict[str, list[tuple[int, float]]] = defaultdict(list)
        for row in subset:
            by_algorithm[str(row["algorithm"])].append(
                (int(row["n"]), float(row["mean_ms"]))
            )

        plt.figure(figsize=(9, 5))
        for algorithm, points in sorted(by_algorithm.items()):
            points.sort(key=lambda item: item[0])
            x_vals = [n for n, _ in points]
            y_vals = [mean for _, mean in points]
            plt.plot(x_vals, y_vals, marker="o", linewidth=1.6, label=algorithm)

        plt.title(f"Runtime vs Input Size (presortedness={p})")
        plt.xlabel("Input Size (n)")
        plt.ylabel("Mean Time (ms)")
        plt.grid(alpha=0.3)
        plt.legend()
        plt.tight_layout()

        p_text = str(p).replace(".", "_")
        plot_path = output_dir / f"plot_p{p_text}_{tag}.png"
        plt.savefig(plot_path, dpi=140)
        plt.close()
        created_plots.append(plot_path)

    return created_plots


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Benchmark classic sorting algorithms.")
    parser.add_argument("--start", type=int, default=200, help="Minimum input size")
    parser.add_argument("--stop", type=int, default=2000, help="Maximum input size")
    parser.add_argument("--step", type=int, default=200, help="Step size")
    parser.add_argument("--rep", type=int, default=5, help="Repetitions per condition")
    parser.add_argument(
        "--presortedness",
        type=float,
        nargs="+",
        default=[0.0, 0.5, 1.0],
        help="Presortedness values in [0, 1]",
    )
    parser.add_argument("--seed", type=int, default=42, help="Random seed")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("results"),
        help="Directory where CSV/report outputs are stored",
    )
    parser.add_argument(
        "--tag",
        type=str,
        default="",
        help="Optional custom suffix for output filenames",
    )
    parser.add_argument(
        "--plot",
        action="store_true",
        help="Generate runtime-vs-size PNG plots (requires matplotlib)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    for p in args.presortedness:
        if not 0.0 <= p <= 1.0:
            raise ValueError(f"Invalid presortedness value: {p}. Must be in [0, 1].")

    output_dir: Path = args.output_dir
    output_dir.mkdir(parents=True, exist_ok=True)

    tag = args.tag.strip() or time.strftime("%Y%m%d_%H%M%S")

    raw_path = output_dir / f"raw_results_{tag}.csv"
    summary_path = output_dir / f"summary_results_{tag}.csv"
    report_path = output_dir / f"report_{tag}.md"

    rows = benchmark(
        start=args.start,
        stop=args.stop,
        step=args.step,
        rep=args.rep,
        presortedness_values=args.presortedness,
        seed=args.seed,
    )

    summary_rows = summarize(rows)

    write_csv(
        raw_path,
        rows,
        fieldnames=["n", "presortedness", "trial", "algorithm", "time_ns", "time_ms"],
    )

    write_csv(
        summary_path,
        summary_rows,
        fieldnames=[
            "n",
            "presortedness",
            "algorithm",
            "runs",
            "mean_ms",
            "median_ms",
            "min_ms",
            "max_ms",
            "stdev_ms",
        ],
    )

    report_text = build_report_text(
        start=args.start,
        stop=args.stop,
        step=args.step,
        rep=args.rep,
        presortedness_values=args.presortedness,
        seed=args.seed,
        summary_rows=summary_rows,
    )
    report_path.write_text(report_text, encoding="utf-8")

    plot_paths: list[Path] = []
    if args.plot:
        plot_paths = generate_plots(
            summary_rows=summary_rows,
            presortedness_values=args.presortedness,
            output_dir=output_dir,
            tag=tag,
        )

    print("Benchmark complete.")
    print(f"Raw results: {raw_path}")
    print(f"Summary: {summary_path}")
    print(f"Report: {report_path}")
    if plot_paths:
        print("Plots:")
        for path in plot_paths:
            print(f"- {path}")


if __name__ == "__main__":
    main()
