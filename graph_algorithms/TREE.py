"""TREE – Completing a Tree."""

import sys


def edges_needed(n, lines):
    edges = sum(1 for line in lines if line.strip())

    return n - 1 - edges


if __name__ == "__main__":
    n = int(sys.stdin.readline())

    print(edges_needed(n, sys.stdin))