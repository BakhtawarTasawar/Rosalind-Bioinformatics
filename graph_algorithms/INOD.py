"""INOD – Counting Phylogenetic Ancestors."""


def internal_nodes(n):
    return n - 2


if __name__ == "__main__":
    n = int(input().strip())

    print(internal_nodes(n))