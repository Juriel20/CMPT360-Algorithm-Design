# count the occurrences of each character
def count_frequency(S):

    frequency = {}

    for character in S:

        if character in frequency:
            frequency[character] += 1
        else:
            frequency[character] = 1

    return frequency

# remove characters that occur fewer than three times
def filter_sequence(S):

    frequency = count_frequency(S)

    filtered = []

    for character in S:

        if frequency[character] >= 3:
            filtered.append(character)

    return "".join(filtered)


# calculate the frequency upper bound of a partition
def frequency_bound(A, B, C):

    freq_A = count_frequency(A)
    freq_B = count_frequency(B)
    freq_C = count_frequency(C)

    upper_bound = 0

    for character in freq_A:

        upper_bound += min(
            freq_A[character],
            freq_B.get(character, 0),
            freq_C.get(character, 0)
        )

    return upper_bound

def lcs_three(A, B, C):

    a = len(A)
    b = len(B)
    c = len(C)

    #Init the 3D dynamic programming table
    dp = [
        [
            [0 for k in range(c + 1)]
            for j in range(b + 1)
        ]
        for i in range(a + 1)
    ]

    for i in range(1, a + 1):
        for j in range(1, b + 1):
            for k in range(1, c + 1):


                # check if all three char match each other
                if A[i - 1] == B[j - 1] == C[k - 1]:
                    dp[i][j][k] = 1 + dp[i - 1][j - 1][k - 1]

                # else exclude one of the char
                else:
                    dp[i][j][k] = max(
                        dp[i - 1][j][k],
                        dp[i][j - 1][k],
                        dp[i][j][k - 1]
                    )

    i = a
    j = b
    k = c

    result = []

    #backtrack throught the table
    while i > 0 and j > 0 and k > 0:
        if A[i - 1] == B[j - 1] == C[k - 1]:
            result.append(A[i-1])
            i -= 1
            j -= 1
            k -= 1 
        
        #find a previous state
        elif dp[i - 1][j][k] == dp[i][j][k]:
            i -= 1

        elif dp[i][j - 1][k] == dp[i][j][k]:
            j -= 1

        else:
            k -= 1

    # reverse and convert the result to a string
    result.reverse()
    return "".join(result)



# find the longest cubic subsequence
def longest_cubic(S, return_stats=False):

    original_length = len(S)

    # remove unnecessary characters
    S = filter_sequence(S)

    n = len(S)

    # initialize performance statistics
    stats = {
        "original_length": original_length,
        "filtered_length": n,
        "characters_removed": original_length - n,
        "total_partitions": 0,
        "length_pruned": 0,
        "frequency_pruned": 0,
        "dp_calls": 0,
        "dp_cells": 0
    }

    best = ""

    # iterate through all possible split positions
    for i in range(1, n - 1):
        for j in range(i + 1, n):

            stats["total_partitions"] += 1

            # calculate partition lengths
            a = i
            b = j - i
            c = n - j

            # partition length pruning
            if min(a, b, c) <= len(best):

                stats["length_pruned"] += 1
                continue

            # divide the sequence into three sections
            A = S[:i]
            B = S[i:j]
            C = S[j:]

            # partition frequency pruning
            if frequency_bound(A, B, C) <= len(best):

                stats["frequency_pruned"] += 1
                continue

            # record dynamic programming work
            stats["dp_calls"] += 1
            stats["dp_cells"] += a * b * c

            # find the common subsequence
            X = lcs_three(A, B, C)

            # update the best solution
            if len(X) > len(best):
                best = X

    result = best * 3

    if return_stats:
        return result, stats

    return result

def test_statistics():

    S = "axbcyabczabc"

    result, stats = faster(S, return_stats=True)

    assert len(result) == 9

    assert stats["original_length"] == 12
    assert stats["filtered_length"] == 9
    assert stats["characters_removed"] == 3

    assert stats["total_partitions"] == (
        stats["length_pruned"]
        + stats["frequency_pruned"]
        + stats["dp_calls"]
    )

    print("PASS: Performance statistics")
    
if __name__ == "__main__":

    S = input("Enter a sequence: ")

    result, stats = longest_cubic(S, return_stats=True)

    print("Longest cubic subseq:", repr(result))
    print("Length:", len(result))

    print("\nPerformance statistics:")

    for name, value in stats.items():
        print(f"{name}: {value}")