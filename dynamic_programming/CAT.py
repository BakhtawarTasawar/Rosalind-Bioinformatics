"""CAT – Catalan Numbers and RNA Secondary Structures."""

import sys
from functools import cache


def count_matchings(rna):
    partner = {"A": "U", "U": "A", "C": "G", "G": "C"}

    @cache
    def count(left, right):
        if left == right:
            return 1

        total = 0

        for k in range(left + 1, right, 2):
            if rna[k] == partner[rna[left]]:
                total += count(left + 1, k) * count(k + 1, right)

        return total % 1_000_000

    return count(0, len(rna))


if __name__ == "__main__":
    lines = sys.stdin.read().strip().splitlines()
    rna = "".join(lines[1:])

    print(count_matchings(rna))