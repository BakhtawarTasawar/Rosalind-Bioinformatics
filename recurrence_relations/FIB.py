"""FIB – Rabbits and Recurrence Relations."""


def rabbit_pairs(n, k):
    """Count pairs in month n with k new pairs per mature pair."""
    a, b = 1, 1
    for month in range(2, n):
        a, b = b, b + k * a
    return b


if __name__ == "__main__":
    n, k = map(int, input().split())
    print(rabbit_pairs(n, k))
