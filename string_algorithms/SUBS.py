"""SUBS – Finding a Motif in DNA."""


def find_motif(dna, motif):
    positions = []

    for i in range(len(dna) - len(motif) + 1):
        if dna.startswith(motif, i):
            positions.append(i + 1)

    return positions


if __name__ == "__main__":
    dna = input().strip()
    motif = input().strip()

    print(*find_motif(dna, motif))