# Assignment #1: Sorting Algorithm Benchmark

This folder contains a complete solution for the Algorithm Analysis and Design assignment.

## Contents

- `sorting_benchmark.py`: source code implementing all required sorting algorithms and the experiment runner
- `results/`: output folder for generated CSV files and auto-generated report files
- `REPORT_TEMPLATE.md`: optional clean report template if you want to write your own narrative

## Implemented Algorithms

1. Insertion Sort
2. Merge Sort
3. Heap Sort
4. Quick Sort
5. Selection Sort

## Experimental Parameters Supported

- `start`: minimum input size
- `stop`: maximum input size
- `step`: interval size
- `rep`: number of repetitions per condition
- `presortedness`: one or more values in `[0, 1]` (use `0`, `0.5`, and `1` for this assignment)

Data generation mapping:

- `0.0` -> reverse ordered
- `0.5` -> random order
- `1.0` -> fully sorted

## How to Run

From this folder, run:

```bash
python sorting_benchmark.py --start 200 --stop 2000 --step 200 --rep 5 --presortedness 0 0.5 1 --output-dir results
```

For a larger experiment (slower, but better trends):

```bash
python sorting_benchmark.py --start 500 --stop 5000 --step 500 --rep 5 --presortedness 0 0.5 1 --output-dir results
```

To generate PNG runtime plots as well (requires matplotlib):

```bash
python sorting_benchmark.py --start 200 --stop 2000 --step 200 --rep 5 --presortedness 0 0.5 1 --output-dir results --plot
```

## Output Files

Each run generates:

- `raw_results_<tag>.csv`: one row per execution
- `summary_results_<tag>.csv`: aggregated stats by `(n, presortedness, algorithm)`
- `report_<tag>.md`: auto-generated report draft you can submit or refine

## Assumptions

- Input uses distinct integers from `0` to `n-1`.
- Every algorithm receives the same original input per trial (copied before sorting) to ensure fairness.
- Timings use `time.perf_counter_ns()`.
