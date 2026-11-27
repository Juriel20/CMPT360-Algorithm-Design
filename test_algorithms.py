from baseline import longest_cubic, is_cubic


def is_subsequence(T, S):
    index = 0

    for character in S:
        if index < len(T) and T[index] == character:
            index += 1

    return index == len(T)


def test_baseline():

    test_cases = [
        ("", 0),
        ("a", 0),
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
        result = longest_cubic(S)

        assert is_cubic(result)
        assert is_subsequence(result, S)
        assert len(result) == expected_length

        print(f"PASS: {S!r} -> {result!r}")

    print("All baseline tests passed.")


if __name__ == "__main__":
    test_baseline()