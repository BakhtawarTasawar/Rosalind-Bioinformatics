"""FIBD – Mortal Fibonacci Rabbits."""


def surviving_pairs(n, m):
    """Count living pairs in month n for a lifespan of m months."""
    rabbits = [0] * m
    rabbits[0] = 1

    for month in range(1, n):
        # Only mature pairs reproduce. The oldest group then dies.
        newborns = sum(rabbits[1:])
        rabbits = [newborns] + rabbits[:-1]

    return sum(rabbits)


if __name__ == "__main__":
    n, m = map(int, input().split())
    print(surviving_pairs(n, m))
