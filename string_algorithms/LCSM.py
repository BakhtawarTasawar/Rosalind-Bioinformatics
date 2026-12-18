"""LCSM – Finding a Shared Motif."""

import sys


def parse_fasta(data):
    return [
        "".join(record.splitlines()[1:])
        for record in data.split(">")[1:]
    ]


def longest_shared_motif(sequences):
    shortest = min(sequences, key=len)
    longest = ""

    for i in range(len(shortest)):
        for j in range(i + len(longest) + 1, len(shortest) + 1):
            motif = shortest[i:j]

            if all(motif in seq for seq in sequences):
                longest = motif
            else:
                break

    return longest


if __name__ == "__main__":
    sequences = parse_fasta(sys.stdin.read())
    print(longest_shared_motif(sequences))