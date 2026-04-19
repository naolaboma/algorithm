# Algorithm Analysis and Design - Assignment #1 Report

Prepared by: [Your Name]

Submission Date: [Date]

## 1. Objective

This report presents the implementation and performance comparison of five sorting algorithms:

1. Insertion Sort
2. Merge Sort
3. Heap Sort
4. Quick Sort
5. Selection Sort

## 2. Implementation Approach

- Language used: Python
- All algorithms are implemented in `sorting_benchmark.py`.
- Each algorithm sorts an in-memory array copy to guarantee fair comparison.
- Correctness is checked by comparing each algorithm's output with Python's sorted reference.

## 3. Experimental Setup

- Input size range:
  - start = [value]
  - stop = [value]
  - step = [value]
- Repetition parameter:
  - rep = [value]
- Presortedness values tested:
  - 0.0 (reverse ordered)
  - 0.5 (random)
  - 1.0 (fully sorted)
- Timing function:
  - `time.perf_counter_ns()`

Fairness controls:

- For each trial, one original array is generated.
- Each sorting algorithm receives a copy of that same array.

## 4. Results

Attach or paste:

- Summary table(s) from `summary_results_*.csv`
- Graphs (recommended):
  - Runtime vs input size for each presortedness value

## 5. Analysis

### 5.1 Observed Trends

- [Discuss which algorithms were fastest/slowest and where]

### 5.2 Comparison with Theoretical Complexity

- Insertion Sort: O(n^2), best-case O(n)
- Selection Sort: O(n^2)
- Merge Sort: O(n log n)
- Heap Sort: O(n log n)
- Quick Sort: average O(n log n), worst-case O(n^2)

- [Explain whether measured trends matched these expectations]

### 5.3 Discrepancies and Possible Reasons

Possible sources:

- Python interpreter overhead
- CPU cache behavior
- Branch prediction effects
- Background OS processes
- Implementation details (pivot strategy, cutoff thresholds)

## 6. Conclusion

- [Summarize key findings]
- [State which algorithms are preferable under different input conditions]

## 7. Assumptions

- Input data consists of distinct integers in range [0, n-1].
- Timing noise is reduced by repetitions (`rep`) and averaged metrics.
