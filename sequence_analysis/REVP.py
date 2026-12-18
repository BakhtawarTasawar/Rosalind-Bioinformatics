"""REVP – Locating Restriction Sites."""

import sys


COMPLEMENT = str.maketrans("ACGT", "TGCA")


def restriction_sites(dna):
    for start in range(len(dna)):
        for length in range(4, 13, 2):

            if start + length > len(dna):
                break

            fragment = dna[start:start + length]

            if fragment == fragment.translate(COMPLEMENT)[::-1]:
                yield start + 1, length


if __name__ == "__main__":
    lines = sys.stdin.read().strip().splitlines()
    dna = "".join(lines[1:])

    for position, length in restriction_sites(dna):
        print(position, length)