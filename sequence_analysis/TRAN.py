"""TRAN – Transitions and Transversions."""

import sys


def parse_fasta(data):
    return [
        "".join(record.splitlines()[1:])
        for record in data.split(">")[1:]
    ]


def mutation_ratio(s, t):
    transitions = 0
    transversions = 0

    for a, b in zip(s, t):
        if a == b:
            continue

        if a + b in {"AG", "GA", "CT", "TC"}:
            transitions += 1
        else:
            transversions += 1

    return transitions / transversions


if __name__ == "__main__":
    s, t = parse_fasta(sys.stdin.read())

    print(f"{mutation_ratio(s, t):.11f}")