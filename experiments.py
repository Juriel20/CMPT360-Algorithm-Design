import random
import time
import csv
import os
import string

from baseline import longest_cubic as baseline
from standardDP import longest_cubic as standard
from fasterAlgo import longest_cubic as faster

#generates a random sequence
def generate_sequence(n, alphabet_size):

    alphabet = string.ascii_lowercase[:alphabet_size]

    S = "".join(
        random.choice(alphabet)
        for i in range(n)
    )

    return S


# measure the execution time of an algorithm
def measure_runtime(algorithm, S):

    start = time.perf_counter()

    result = algorithm(S)

    end = time.perf_counter()

    runtime = end - start

    return result, runtime

# run an experiment with a given configuration
def run_experiment(
    experiment_name,
    lengths,
    alphabet_sizes,
    algorithms,
    trials=5
):

    rows = []

    for n in lengths:

        for alphabet_size in alphabet_sizes:

            print(
                f"\n{experiment_name}: "
                f"n={n}, alphabet={alphabet_size}",
                flush=True
            )

            for trial in range(1, trials + 1):

                # use the same sequence for every algorithm
                S = generate_sequence(n, alphabet_size)

                expected_length = None

                for name, algorithm in algorithms.items():

                    result, runtime = measure_runtime(
                        algorithm, S
                    )

                    # verify equal solution lengths
                    if expected_length is None:
                        expected_length = len(result)

                    assert len(result) == expected_length

                    # collect optimization statistics separately
                    stats = {}

                    if name == "Optimized DP":

                        stats_result, stats = faster(
                            S, return_stats=True
                        )

                        assert len(stats_result) == len(result)

                    # store experimental results
                    row = {
                        "experiment": experiment_name,
                        "algorithm": name,
                        "input_length": n,
                        "alphabet_size": alphabet_size,
                        "trial": trial,
                        "sequence": S,
                        "runtime_seconds": runtime,
                        "solution_length": len(result),
                        "filtered_length": stats.get(
                            "filtered_length", ""
                        ),
                        "characters_removed": stats.get(
                            "characters_removed", ""
                        ),
                        "total_partitions": stats.get(
                            "total_partitions", ""
                        ),
                        "length_pruned": stats.get(
                            "length_pruned", ""
                        ),
                        "frequency_pruned": stats.get(
                            "frequency_pruned", ""
                        ),
                        "dp_calls": stats.get(
                            "dp_calls", ""
                        ),
                        "dp_cells": stats.get(
                            "dp_cells", ""
                        )
                    }

                    rows.append(row)

                    print(
                        f"Trial {trial}: "
                        f"{name} = {runtime:.6f}s",
                        flush=True
                    )

    return rows


# save experimental results to a CSV file
def save_results(filename, rows):

    if not rows:
        return

    os.makedirs("results", exist_ok=True)

    path = os.path.join("results", filename)

    with open(path, "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=rows[0].keys()
        )

        writer.writeheader()
        writer.writerows(rows)

    print(f"\nResults saved to {path}")


def experiment_runtime():

    algorithms = {
        "Baseline": baseline,
        "Standard DP": standard,
        "Optimized DP": faster
    }

    rows = run_experiment(
        experiment_name="Runtime Comparison",
        lengths=[3, 6, 9, 12, 15, 18, 21],
        alphabet_sizes=[4],
        algorithms=algorithms,
        trials=5
    )

    save_results("runtime_comparison.csv", rows)

def experiment_scalability():

    algorithms = {
        "Standard DP": standard,
        "Optimized DP": faster
    }

    rows = run_experiment(
        experiment_name="Scalability",
        lengths=[10, 20, 30, 40, 50, 60, 70, 80],
        alphabet_sizes=[4],
        algorithms=algorithms,
        trials=5
    )

    save_results("scalability.csv", rows)



def experiment_alphabet():

    algorithms = {
        "Standard DP": standard,
        "Optimized DP": faster
    }

    rows = run_experiment(
        experiment_name="Alphabet Size",
        lengths=[50],
        alphabet_sizes=[1, 2, 4, 8, 16, 26],
        algorithms=algorithms,
        trials=5
    )

    save_results("alphabet_comparison.csv", rows)

if __name__ == "__main__":

    random.seed(42)

    print("LCubS Experimental Testing")
    print("1. Runtime comparison")
    print("2. Scalability")
    print("3. Alphabet size")
    print("4. Run all experiments")

    choice = input("Select an experiment: ")

    if choice == "1":

        experiment_runtime()

    elif choice == "2":

        experiment_scalability()

    elif choice == "3":

        experiment_alphabet()

    elif choice == "4":

        experiment_runtime()
        experiment_scalability()
        experiment_alphabet()

    else:

        print("Invalid selection")