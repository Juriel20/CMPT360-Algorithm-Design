# determine whether a sequence is cubic
def is_cubic(T):
    n = len(T)

    # Check whether the length is divisible by three
    if n % 3 != 0:
        return False

    # calc the len of each block
    block_size = n // 3

    # divide the sequence into three blocks
    first = T[0:block_size]
    second = T[block_size:2 * block_size]
    third = T[2 * block_size:n]

    # Check whether all three blocks are identical
    if first == second and second == third:
        return True
    else:
        return False


# generate subsequences and find the longest valid one
def longest_cubic(S):
    pass

def generate_subsequences(S, index, current):

    #base
    if index == len(S):
        if is_cubic(current):
            return current
        else:
            return ""

    # include current char
    include = generate_subsequences(S, index + 1, current + S[index])

    #exclude current
    exclude = generate_subsequences(S, index + 1, current)

    #returns the cubic subseq
    if len(include) >= len(exclude):
        return include
    else:
        return exclude

def longest_cubic(S):
    return generate_subsequences(S, 0, "")


if __name__ == "__main__":
    S = input("Enter a sequence: ")

    result = longest_cubic(S)

    print("Longest cubic subsequence:", repr(result))
    print("Length:", len(result))