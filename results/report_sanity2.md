# Assignment #1 Report (Generated)

## 1. Implementation Approach
- Implemented all five required algorithms in Python.
- Sorting methods operate in-place on copied input arrays.
- Quick Sort uses median-of-three pivoting and insertion-sort cutoff for better practical performance.
- Merge Sort uses one auxiliary array reused across recursive calls.

## 2. Experimental Setup
- Input size range: start=50, stop=200, step=50
- Repetitions per condition (rep): 2
- Presortedness values: [0.0, 0.5, 1.0]
- Random seed: 42
- Timing function: time.perf_counter_ns()
- Fairness: the same generated input is copied and given to each algorithm.

## 3. High-Level Performance Observations
- Number of conditions where each algorithm had the best mean runtime: quick (8), insertion (4)
- Insertion Sort typically performs very well on fully sorted or near-sorted data.
- Selection Sort generally remains slow because it always performs O(n^2) comparisons.
- Merge/Heap/Quick tend to scale better as n increases, consistent with O(n log n) expectations.

## 4. Largest Input Size Snapshot
### presortedness = 0.0
| Algorithm | Mean (ms) | Min (ms) | Max (ms) |
|---|---:|---:|---:|
| quick | 0.073 | 0.072 | 0.075 |
| merge | 0.284 | 0.278 | 0.290 |
| heap | 0.289 | 0.283 | 0.296 |
| selection | 0.881 | 0.881 | 0.881 |
| insertion | 1.735 | 1.661 | 1.808 |

### presortedness = 0.5
| Algorithm | Mean (ms) | Min (ms) | Max (ms) |
|---|---:|---:|---:|
| quick | 0.172 | 0.142 | 0.202 |
| merge | 0.351 | 0.279 | 0.422 |
| heap | 0.585 | 0.318 | 0.852 |
| insertion | 0.850 | 0.819 | 0.881 |
| selection | 1.183 | 0.824 | 1.543 |

### presortedness = 1.0
| Algorithm | Mean (ms) | Min (ms) | Max (ms) |
|---|---:|---:|---:|
| insertion | 0.028 | 0.020 | 0.037 |
| merge | 0.070 | 0.066 | 0.074 |
| quick | 0.197 | 0.067 | 0.328 |
| heap | 0.559 | 0.334 | 0.785 |
| selection | 1.283 | 0.918 | 1.648 |

## 5. Comparison with Theory
- Expected complexities:
  - Insertion Sort: O(n^2), but O(n) on already sorted input
  - Selection Sort: O(n^2) in all cases
  - Merge Sort: O(n log n)
  - Heap Sort: O(n log n)
  - Quick Sort: average O(n log n), worst-case O(n^2)
- Measured behavior should broadly follow these trends, with Python runtime overhead causing small deviations.

## 6. Assumptions
- Input arrays contain distinct integers in the range [0, n-1].
- For presortedness values other than {0, 0.5, 1}, a swap-based perturbation model is used.
- Benchmarking was run on a general-purpose machine with potential background OS interference.

## 7. Files Produced
- `raw_results_*.csv`: one row per execution
- `summary_results_*.csv`: aggregated statistics by condition
- This report file