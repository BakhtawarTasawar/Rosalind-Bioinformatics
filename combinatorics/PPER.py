"""PPER – Partial Permutations."""


def partial_permutations(n, k):
    total = 1

    for i in range(k):
        total = total * (n - i) % 1_000_000

    return total


if __name__ == "__main__":
    n, k = map(int, input().split())
    print(partial_permutations(n, k))