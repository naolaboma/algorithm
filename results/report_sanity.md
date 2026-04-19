# Assignment #1 Report (Generated)

## 1. Implementation Approach
- Implemented all five required algorithms in Python.
- Sorting methods operate in-place on copied input arrays.
- Quick Sort uses median-of-three pivoting and insertion-sort cutoff for better practical performance.
- Merge Sort uses one auxiliary array reused across recursive calls.

## 2. Experimental Setup
- Input size range: start=50, stop=300, step=50
- Repetitions per condition (rep): 2
- Presortedness values: [0.0, 0.5, 1.0]
- Random seed: 42
- Timing function: time.perf_counter_ns()
- Fairness: the same generated input is copied and given to each algorithm.

## 3. High-Level Performance Observations
- Number of conditions where each algorithm had the best mean runtime: quick (12), insertion (6)
- Insertion Sort typically performs very well on fully sorted or near-sorted data.
- Selection Sort generally remains slow because it always performs O(n^2) comparisons.
- Merge/Heap/Quick tend to scale better as n increases, consistent with O(n log n) expectations.

## 4. Largest Input Size Snapshot
### presortedness = 0.0
| Algorithm | Mean (ms) | Min (ms) | Max (ms) |
|---|---:|---:|---:|
| quick | 0.291 | 0.172 | 0.411 |
| merge | 1.112 | 0.464 | 1.760 |
| heap | 1.332 | 0.487 | 2.178 |
| selection | 2.554 | 2.127 | 2.981 |
| insertion | 3.997 | 3.857 | 4.137 |

### presortedness = 0.5
| Algorithm | Mean (ms) | Min (ms) | Max (ms) |
|---|---:|---:|---:|
| quick | 0.225 | 0.224 | 0.226 |
| merge | 0.464 | 0.462 | 0.467 |
| heap | 0.562 | 0.560 | 0.564 |
| insertion | 2.461 | 2.095 | 2.828 |
| selection | 2.594 | 2.014 | 3.173 |

### presortedness = 1.0
| Algorithm | Mean (ms) | Min (ms) | Max (ms) |
|---|---:|---:|---:|
| insertion | 0.071 | 0.035 | 0.107 |
| merge | 0.106 | 0.104 | 0.108 |
| quick | 0.147 | 0.137 | 0.157 |
| heap | 0.662 | 0.569 | 0.754 |
| selection | 2.527 | 1.983 | 3.072 |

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