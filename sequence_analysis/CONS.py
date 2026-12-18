"""CONS – Consensus and Profile."""

import sys


def consensus_profile(sequences):
    profile = {base: [] for base in "ACGT"}
    consensus = []

    for column in zip(*sequences):
        counts = {base: column.count(base) for base in "ACGT"}

        consensus.append(max(counts, key=counts.get))

        for base in "ACGT":
            profile[base].append(counts[base])

    return "".join(consensus), profile


if __name__ == "__main__":
    data = sys.stdin.read()

    sequences = [
        "".join(record.splitlines()[1:])
        for record in data.split(">")[1:]
    ]

    consensus, profile = consensus_profile(sequences)

    print(consensus)

    for base in "ACGT":
        print(f"{base}:", *profile[base])