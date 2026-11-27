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

if __name__ == "__main__":
    print(repr(lcs_three("atcgt", "atgc", "atgca")))
    print(repr(lcs_three("abc", "abc", "abc")))
    print(repr(lcs_three("abc", "axc", "ayc")))
    print(repr(lcs_three("abc", "def", "ghi")))
    print(repr(lcs_three("", "abc", "abc")))