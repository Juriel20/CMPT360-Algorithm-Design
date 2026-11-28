# CMPT 360 – Longest Cubic Subsequence

## Overview

This project implements and compares three exact algorithms for solving the Longest Cubic Subsequence (LCubS) problem.

The objective is to find the longest subsequence consisting of three identical consecutive blocks.

## Algorithms

- **baseline.py:** Exhaustive recursive subsequence search.
- **standardDP.py:** Partition-based three-sequence LCS dynamic programming.
- **fasterAlgo.py:** Optimized dynamic programming using character filtering, partition length pruning, and frequency pruning.

## Requirements

- Python 3
- Matplotlib (required only for graph generation)

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Algorithms

Baseline algorithm:

```bash
python3 baseline.py
```

Standard dynamic programming:

```bash
python3 standardDP.py
```

Optimized dynamic programming:

```bash
python3 fasterAlgo.py
```

Enter an input sequence when prompted.

Example input:

```text
atcgtatgcatgca
```

Expected optimal solution:

```text
atgatgatg
Length: 9
```

## Correctness Testing

```bash
python3 test_algorithms.py
```

Tests compare solution lengths and validate the correctness of all three algorithms.

## Experimental Evaluation

```bash
python3 experiments.py
```

Select an experiment:

1. Runtime comparison
2. Scalability
3. Alphabet size comparison
4. Run all experiments

Maximum scalability testing:

```bash
python3 max_scalability.py
```

This experiment uses a 60-second execution limit per input.

## Graph Generation

After running the experiments, execute:

```bash
python3 plot_results.py
```

Experimental CSV files are stored in `results/`, and generated graphs are stored in `results/graphs/`.

## Documentation

- `proofs.txt`: Algorithm correctness proofs.
- `complexity.txt`: Time and space complexity analysis.
- `requirements.txt`: Python dependencies.

## AI Assistance

ChatGPT assisted with algorithm development, implementation, testing, documentation, and visualization. Further details are provided in the final report.

## Repository

https://github.com/Juriel20/CMPT360-Algorithm-Design