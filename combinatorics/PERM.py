"""PERM – Enumerating Gene Orders."""

from itertools import permutations
from math import factorial


def generate_permutations(n):
    return permutations(range(1, n + 1))


if __name__ == "__main__":
    n = int(input().strip())

    print(factorial(n))

    for permutation in generate_permutations(n):
        print(*permutation)