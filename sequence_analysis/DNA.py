"""DNA – Counting DNA Nucleotides."""


def count_bases(dna):
    return [dna.count(base) for base in "ACGT"]


if __name__ == "__main__":
    print(*count_bases(input().strip().upper()))
