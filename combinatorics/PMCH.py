"""PMCH – Perfect Matchings and RNA Secondary Structures."""

import sys
from math import factorial


def perfect_matchings(rna):
    return factorial(rna.count("A")) * factorial(rna.count("C"))


if __name__ == "__main__":
    lines = sys.stdin.read().strip().splitlines()
    rna = "".join(lines[1:])

    print(perfect_matchings(rna))