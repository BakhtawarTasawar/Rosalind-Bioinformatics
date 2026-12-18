"""LEXF – Enumerating k-mers Lexicographically."""

from itertools import product


def generate_kmers(alphabet, k):
    for letters in product(sorted(alphabet), repeat=k):
        yield "".join(letters)


if __name__ == "__main__":
    alphabet = input().split()
    k = int(input().strip())

    for kmer in generate_kmers(alphabet, k):
        print(kmer)