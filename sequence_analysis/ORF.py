"""ORF – Open Reading Frames."""

import sys
from itertools import product


CODON_TABLE = dict(zip(
    map("".join, product("UCAG", repeat=3)),
    "FFLLSSSSYY**CC*W"
    "LLLLPPPPHHQQRRRR"
    "IIIMTTTTNNKKSSRR"
    "VVVVAAAADDEEGGGG"
))


def find_proteins(dna):
    reverse = dna.translate(str.maketrans("ACGT", "TGCA"))[::-1]
    proteins = set()

    for strand in (dna, reverse):
        rna = strand.replace("T", "U")

        for frame in range(3):
            translation = "".join(
                CODON_TABLE[rna[i:i + 3]]
                for i in range(frame, len(rna) - 2, 3)
            )

            for segment in translation.split("*")[:-1]:
                for i, amino_acid in enumerate(segment):
                    if amino_acid == "M":
                        proteins.add(segment[i:])

    return proteins


if __name__ == "__main__":
    lines = sys.stdin.read().strip().splitlines()
    dna = "".join(lines[1:])

    for protein in sorted(find_proteins(dna)):
        print(protein)