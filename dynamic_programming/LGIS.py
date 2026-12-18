"""LGIS – Longest Increasing Subsequence."""

import sys
from bisect import bisect_left


def longest_subsequence(values, decreasing=False):
    tails = []
    ends = []
    previous = [-1] * len(values)

    for i, value in enumerate(values):
        key = -value if decreasing else value
        pos = bisect_left(tails, key)

        if pos:
            previous[i] = ends[pos - 1]

        if pos == len(tails):
            tails.append(key)
            ends.append(i)
        else:
            tails[pos] = key
            ends[pos] = i

    # Reconstruct the longest subsequence
    result = []
    i = ends[-1]

    while i != -1:
        result.append(values[i])
        i = previous[i]

    return result[::-1]


if __name__ == "__main__":
    data = list(map(int, sys.stdin.read().split()))
    n = data[0]
    permutation = data[1:]

    print(*longest_subsequence(permutation))
    print(*longest_subsequence(permutation, decreasing=True))