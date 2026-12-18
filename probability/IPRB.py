"""IPRB – Mendel's First Law."""


def dominant_probability(k, m, n):
    total = k + m + n

    # Probability of homozygous recessive offspring
    recessive = (
        n * (n - 1)
        + m * n
        + 0.25 * m * (m - 1)
    ) / (total * (total - 1))

    return 1 - recessive


if __name__ == "__main__":
    k, m, n = map(int, input().split())

    print(f"{dominant_probability(k, m, n):.6f}")