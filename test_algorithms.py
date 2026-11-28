import random

from baseline import longest_cubic as baseline
from baseline import is_cubic
from fasterAlgo import longest_cubic as faster


def is_subsequence(T, S):
    index = 0

    for character in S:
        if index < len(T) and T[index] == character:
            index += 1

    return index == len(T)


# test both algorithms using known inputs
def test_fixed():

    test_cases = [
        ("", 0),
        ("a", 0),
        ("ab", 0),
        ("aaa", 3),
        ("aabbcc", 0),
        ("aaabbb", 3),
        ("ababab", 6),
        ("abcabcabc", 9),
        ("aaaaaaaa", 6),
        ("abcxabcyabcz", 9),
        ("atcgtatgcatgca", 9)
    ]

    for S, expected_length in test_cases:

        result_length = compare_algorithms(S)

        assert result_length == expected_length

        print(f"PASS: {S!r} -> Length: {result_length}")

    print("All fixed tests passed.")

# compare both algorithms using random inputs
def test_random():

    random.seed(42)

    alphabet = "abc"
    num_tests = 100

    for test in range(num_tests):

        # generate a random sequence length
        n = random.randint(0, 12)

        # generate a random sequence
        S = "".join(
            random.choice(alphabet)
            for i in range(n)
        )

        compare_algorithms(S)

    print(f"All {num_tests} randomized tests passed.")

# compare the results of both algorithms
def compare_algorithms(S):

    baseline_result = baseline(S)
    faster_result = faster(S)

    # verify that both results are cubic
    assert is_cubic(baseline_result)
    assert is_cubic(faster_result)

    # verify that both results are valid subsequences
    assert is_subsequence(baseline_result, S)
    assert is_subsequence(faster_result, S)

    # verify that both results have the same length
    assert len(baseline_result) == len(faster_result)

    return len(faster_result)


if __name__ == "__main__":

    print("Running fixed tests...")
    test_fixed()

    print("\nRunning randomized tests...")
    test_random()

    print("\nAll tests passed.")