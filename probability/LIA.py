"""LIA – Independent Alleles."""

from math import comb


def independent_alleles(k, threshold):
    total = 2 ** k

    return sum(
        comb(total, i) * 0.25 ** i * 0.75 ** (total - i)
        for i in range(threshold, total + 1)
    )


if __name__ == "__main__":
    k, n = map(int, input().split())
    print(f"{independent_alleles(k, n):.6f}")