"""SPLC – RNA Splicing."""

import re
import sys
from PROT import translate_rna


def parse_fasta(data):
    return [
        "".join(record.splitlines()[1:])
        for record in data.split(">")[1:]
    ]


def splice_dna(dna, introns):
    pattern = "|".join(sorted(introns, key=len, reverse=True))
    return re.sub(pattern, "", dna)


if __name__ == "__main__":
    sequences = parse_fasta(sys.stdin.read())

    dna = sequences[0]
    introns = sequences[1:]

    exons = splice_dna(dna, introns)
    rna = exons.replace("T", "U")

    print(translate_rna(rna))