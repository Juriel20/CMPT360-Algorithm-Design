import random
import time
import csv
import os
import multiprocessing

from experiments import generate_sequence

from standardDP import longest_cubic as standard
from fasterAlgo import longest_cubic as faster

# execute an algorithm in a separate process
def worker(algorithm, S, connection):

    try:

        start = time.perf_counter()

        result = algorithm(S)

        runtime = time.perf_counter() - start

        connection.send(
            ("completed", runtime, len(result))
        )

    except Exception as error:

        connection.send(
            ("error", str(error), None)
        )

    finally:

        connection.close()

# execute an algorithm with a time limit
def run_with_timeout(algorithm, S, timeout=60):

    receiver, sender = multiprocessing.Pipe(
        duplex=False
    )

    process = multiprocessing.Process(
        target=worker,
        args=(algorithm, S, sender)
    )

    process.start()

    sender.close()

    process.join(timeout)

    if process.is_alive():

        process.terminate()
        process.join()

        receiver.close()

        return "timeout", None, None

    try:

        if receiver.poll():

            return receiver.recv()

        return "error", None, None

    except EOFError:

        return "error", None, None

    finally:

        receiver.close()

# determine the largest practically solvable input
def experiment_max_scalability():

    algorithms = {
        "Standard DP": standard,
        "Optimized DP": faster
    }

    alphabet_sizes = [4, 26]

    timeout = 60

    os.makedirs("results", exist_ok=True)

    with open(
        "results/max_scalability.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "algorithm",
            "alphabet_size",
            "input_length",
            "status",
            "runtime_seconds",
            "solution_length"
        ])

        for alphabet_size in alphabet_sizes:

            # generate identical inputs for both algorithms
            random.seed(42)

            sequences = {
                n: generate_sequence(n, alphabet_size)
                for n in range(20, 501, 20)
            }

            for name, algorithm in algorithms.items():

                largest_completed = 0

                print(
                    f"\nTesting {name}, "
                    f"alphabet size {alphabet_size}"
                )

                for n, S in sequences.items():

                    print(
                        f"Testing n={n}...",
                        flush=True
                    )

                    status, runtime, length = run_with_timeout(
                        algorithm,
                        S,
                        timeout
                    )

                    writer.writerow([
                        name,
                        alphabet_size,
                        n,
                        status,
                        runtime,
                        length
                    ])

                    file.flush()

                    if status != "completed":

                        print(
                            f"Stopped at n={n}: {status}"
                        )

                        break

                    largest_completed = n

                    print(
                        f"Completed in {runtime:.6f}s, "
                        f"solution length={length}"
                    )

                print(
                    f"Largest completed input: "
                    f"{largest_completed}"
                )

if __name__ == "__main__":

    experiment_max_scalability()

    print("\nMaximum scalability experiment finished.")