import csv
import os
import matplotlib.pyplot as plt

from collections import defaultdict
from statistics import mean


# read experimental results
def read_results(filename):

    path = os.path.join("results", filename)

    with open(path, newline="") as file:
        return list(csv.DictReader(file))


# calculate average runtime for each configuration
def average_runtime(rows, variable):

    groups = defaultdict(list)

    for row in rows:

        key = (
            row["algorithm"],
            int(row[variable])
        )

        groups[key].append(
            float(row["runtime_seconds"])
        )

    return {
        key: mean(values)
        for key, values in groups.items()
    }


# save a graph
def save_graph(filename):

    os.makedirs("results/graphs", exist_ok=True)

    path = os.path.join("results/graphs", filename)

    plt.tight_layout()
    plt.savefig(path, dpi=300)
    plt.close()

    print(f"Graph saved: {path}")

def plot_runtime():

    rows = read_results("runtime_comparison.csv")

    averages = average_runtime(rows, "input_length")

    algorithms = [
        "Baseline",
        "Standard DP",
        "Optimized DP"
    ]

    plt.figure(figsize=(8, 5))

    for algorithm in algorithms:

        lengths = sorted(
            n for name, n in averages
            if name == algorithm
        )

        runtimes = [
            averages[(algorithm, n)]
            for n in lengths
        ]

        plt.plot(
            lengths,
            runtimes,
            marker="o",
            label=algorithm
        )

    plt.xlabel("Input Length (n)")
    plt.ylabel("Average Runtime (seconds)")
    plt.title("Runtime Comparison of LCubS Algorithms")

    plt.yscale("log")

    plt.legend()
    plt.grid(True, alpha=0.3)

    save_graph("runtime_comparison.png")

def plot_scalability():

    rows = read_results("scalability.csv")

    averages = average_runtime(rows, "input_length")

    plt.figure(figsize=(8, 5))

    for algorithm in ["Standard DP", "Optimized DP"]:

        lengths = sorted(
            n for name, n in averages
            if name == algorithm
        )

        runtimes = [
            averages[(algorithm, n)]
            for n in lengths
        ]

        plt.plot(
            lengths,
            runtimes,
            marker="o",
            label=algorithm
        )

    plt.xlabel("Input Length (n)")
    plt.ylabel("Average Runtime (seconds)")
    plt.title("Scalability of Dynamic Programming Algorithms")

    plt.legend()
    plt.grid(True, alpha=0.3)

    save_graph("scalability.png")

def plot_alphabet():

    rows = read_results("alphabet_comparison.csv")

    averages = average_runtime(rows, "alphabet_size")

    plt.figure(figsize=(8, 5))

    for algorithm in ["Standard DP", "Optimized DP"]:

        sizes = sorted(
            size for name, size in averages
            if name == algorithm
        )

        runtimes = [
            averages[(algorithm, size)]
            for size in sizes
        ]

        plt.plot(
            sizes,
            runtimes,
            marker="o",
            label=algorithm
        )

    plt.xlabel("Alphabet Size")
    plt.ylabel("Average Runtime (seconds)")
    plt.title("Effect of Alphabet Size on Runtime (n = 50)")

    plt.legend()
    plt.grid(True, alpha=0.3)

    save_graph("alphabet_comparison.png")

def plot_pruning():

    rows = read_results("scalability.csv")

    groups = defaultdict(list)

    for row in rows:

        if row["algorithm"] == "Optimized DP":

            n = int(row["input_length"])

            groups[n].append(row)

    lengths = sorted(groups)

    length_pruned = []
    frequency_pruned = []
    dp_calls = []

    for n in lengths:

        length_pruned.append(
            mean(
                int(row["length_pruned"])
                for row in groups[n]
            )
        )

        frequency_pruned.append(
            mean(
                int(row["frequency_pruned"])
                for row in groups[n]
            )
        )

        dp_calls.append(
            mean(
                int(row["dp_calls"])
                for row in groups[n]
            )
        )

    bottom = [
        a + b
        for a, b in zip(
            length_pruned,
            frequency_pruned
        )
    ]

    plt.figure(figsize=(8, 5))

    plt.bar(
        lengths,
        length_pruned,
        width=6,
        label="Length Pruned"
    )

    plt.bar(
        lengths,
        frequency_pruned,
        bottom=length_pruned,
        width=6,
        label="Frequency Pruned"
    )

    plt.bar(
        lengths,
        dp_calls,
        bottom=bottom,
        width=6,
        label="DP Computations"
    )

    plt.xlabel("Original Input Length (n)")
    plt.ylabel("Average Number of Partitions")
    plt.title("Partition Pruning Effectiveness")

    plt.legend()
    plt.grid(True, axis="y", alpha=0.3)

    save_graph("partition_pruning.png")

def plot_filtering():

    rows = read_results("alphabet_comparison.csv")

    groups = defaultdict(list)

    for row in rows:

        if row["algorithm"] == "Optimized DP":

            size = int(row["alphabet_size"])

            groups[size].append(
                int(row["characters_removed"])
            )

    sizes = sorted(groups)

    removed = [
        mean(groups[size])
        for size in sizes
    ]

    retained = [
        50 - value
        for value in removed
    ]

    plt.figure(figsize=(8, 5))

    plt.bar(
        sizes,
        retained,
        label="Characters Retained"
    )

    plt.bar(
        sizes,
        removed,
        bottom=retained,
        label="Characters Removed"
    )

    plt.xlabel("Alphabet Size")
    plt.ylabel("Average Number of Characters")
    plt.title("Character Filtering Effectiveness (n = 50)")

    plt.legend()
    plt.grid(True, axis="y", alpha=0.3)

    save_graph("character_filtering.png")

if __name__ == "__main__":

    print("Generating experimental graphs...\n")

    plot_runtime()
    plot_scalability()
    plot_alphabet()
    plot_pruning()
    plot_filtering()

    print("\nAll graphs generated.")