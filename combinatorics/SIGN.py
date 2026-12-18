"""SIGN – Enumerating Oriented Gene Orderings."""

from itertools import permutations, product
from math import factorial


def signed_permutations(n):
    for order in permutations(range(1, n + 1)):
        for signs in product((-1, 1), repeat=n):
            yield tuple(
                x * sign for x, sign in zip(order, signs)
            )


if __name__ == "__main__":
    n = int(input().strip())

    print(factorial(n) * 2 ** n)

    for permutation in signed_permutations(n):
        print(*permutation)