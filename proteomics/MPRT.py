"""MPRT – Finding a Protein Motif."""

import re
import sys
from urllib.request import urlopen


def fetch_protein(protein_id):
    accession = protein_id.split("_")[0]
    url = f"https://rest.uniprot.org/uniprotkb/{accession}.fasta"

    with urlopen(url, timeout=20) as response:
        fasta = response.read().decode("utf-8")

    return "".join(fasta.splitlines()[1:])


def find_motif(sequence):
    motif = re.compile(r"(?=N[^P][ST][^P])")

    return [
        match.start() + 1
        for match in motif.finditer(sequence)
    ]


if __name__ == "__main__":
    protein_ids = sys.stdin.read().split()

    for protein_id in protein_ids:
        sequence = fetch_protein(protein_id)
        positions = find_motif(sequence)

        if positions:
            print(protein_id)
            print(*positions)