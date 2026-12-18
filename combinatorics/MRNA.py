"""MRNA – Inferring mRNA from Protein."""

import sys


CODON_COUNTS = {
    "A": 4, "C": 2, "D": 2, "E": 2, "F": 2,
    "G": 4, "H": 2, "I": 3, "K": 2, "L": 6,
    "M": 1, "N": 2, "P": 4, "Q": 2, "R": 6,
    "S": 6, "T": 4, "V": 4, "W": 1, "Y": 2,
}


def count_mrna(protein):
    total = 3  # Three possible stop codons

    for amino_acid in protein:
        total = total * CODON_COUNTS[amino_acid] % 1_000_000

    return total


if __name__ == "__main__":
    protein = "".join(sys.stdin.read().split())
    print(count_mrna(protein))