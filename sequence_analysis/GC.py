"""GC – Computing GC Content."""

import sys


def gc_content(dna):
    return (dna.count("G") + dna.count("C")) / len(dna) * 100


def highest_gc_content(data):
    sequences = {}

    for record in data.strip().split(">"):
        if not record.strip():
            continue

        lines = record.strip().splitlines()
        sequence_id = lines[0]
        dna = "".join(lines[1:])
        sequences[sequence_id] = gc_content(dna)

    highest_id = max(sequences, key=sequences.get)

    return highest_id, sequences[highest_id]


if __name__ == "__main__":
    data = sys.stdin.read()
    sequence_id, percentage = highest_gc_content(data)

    print(sequence_id)
    print(f"{percentage:.6f}")