"""CORR – Error Correction in Reads."""

import sys
from collections import Counter


def reverse_complement(read):
    return read.translate(str.maketrans("ACGT", "TGCA"))[::-1]


def corrections(reads):
    counts = Counter(
        min(r, reverse_complement(r)) for r in reads
    )

    valid = set()

    for r, count in counts.items():
        if count >= 2:
            valid.update((r, reverse_complement(r)))

    for r in reads:
        if r in valid:
            continue

        for candidate in valid:
            if sum(a != b for a, b in zip(r, candidate)) == 1:
                yield f"{r}->{candidate}"
                break


if __name__ == "__main__":
    data = sys.stdin.read()

    reads = [
        "".join(record.splitlines()[1:])
        for record in data.split(">")[1:]
    ]

    for correction in corrections(reads):
        print(correction)