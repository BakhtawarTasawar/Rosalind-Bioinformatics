"""PROB – Introduction to Random Strings."""

from math import log10


def log_probabilities(dna, gc_values):
    gc = dna.count("G") + dna.count("C")
    at = len(dna) - gc

    for p in gc_values:
        yield gc * log10(p / 2) + at * log10((1 - p) / 2)


if __name__ == "__main__":
    dna = input().strip()
    gc_values = list(map(float, input().split()))

    results = log_probabilities(dna, gc_values)

    print(*(f"{value:.3f}" for value in results))