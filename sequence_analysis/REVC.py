"""REVC – Complementing a Strand of DNA."""


def reverse_complement(dna):
    return dna.translate(str.maketrans("ATCG", "TAGC"))[::-1]


if __name__ == "__main__":
    print(reverse_complement(input().strip().upper()))
