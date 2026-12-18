"""GRPH – Overlap Graphs."""

import sys
from collections import defaultdict


def parse_fasta(data):
    sequences = {}

    for record in data.strip().split(">"):
        if not record.strip():
            continue

        lines = record.strip().splitlines()
        sequences[lines[0]] = "".join(lines[1:])

    return sequences


def overlap_graph(sequences, k=3):
    prefixes = defaultdict(list)

    for seq_id, dna in sequences.items():
        prefixes[dna[:k]].append(seq_id)

    for seq_id, dna in sequences.items():
        suffix = dna[-k:]

        for match_id in prefixes.get(suffix, []):
            if seq_id != match_id:
                yield seq_id, match_id


if __name__ == "__main__":
    sequences = parse_fasta(sys.stdin.read())

    for source, target in overlap_graph(sequences):
        print(source, target)