"""SSEQ – Finding a Spliced Motif."""

import sys


def parse_fasta(data):
    return [
        "".join(record.splitlines()[1:])
        for record in data.split(">")[1:]
    ]


def spliced_motif(dna, motif):
    positions = []
    start = 0

    for base in motif:
        start = dna.index(base, start) + 1
        positions.append(start)

    return positions


if __name__ == "__main__":
    dna, motif = parse_fasta(sys.stdin.read())

    print(*spliced_motif(dna, motif))