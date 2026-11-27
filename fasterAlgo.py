def lcs_three(A, B, C):

    a = len(A)
    b = len(B)
    c = len(C)

    # Initialize the 3D dynamic programming table
    dp = [
        [
            [0 for k in range(c + 1)]
            for j in range(b + 1)
        ]
        for i in range(a + 1)
    ]

    print("DP dimensions:",
          len(dp),
          len(dp[0]),
          len(dp[0][0]))


if __name__ == "__main__":
    lcs_three("atcgt", "atgc", "atgca")