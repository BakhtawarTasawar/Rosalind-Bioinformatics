"""LONG – Genome Assembly as Shortest Superstring."""

import sys


def parse_fasta(data):
    return [
        "".join(record.splitlines()[1:])
        for record in data.split(">")[1:]
    ]


def overlap(a, b):
    limit = max(len(a), len(b)) // 2

    for k in range(min(len(a), len(b)), limit, -1):
        if a.endswith(b[:k]):
            return k

    return 0


def assemble(reads):
    reads = set(reads)

    # Remove reads contained within other reads
    reads = {
        r for r in reads
        if not any(r in s for s in reads if s != r)
    }

    links = {}

    # Identify the longest outgoing overlaps
    for a in reads:
        for b in reads:
            if a == b:
                continue

            k = overlap(a, b)

            if k and (a not in links or k > links[a][1]):
                links[a] = (b, k)

    # Identify the starting read
    start, = reads - {b for b, k in links.values()}

    parts = [start]
    current = start

    while current in links:
        current, k = links.pop(current)
        parts.append(current[k:])

    if len(parts) != len(reads):
        raise ValueError("Incomplete assembly")

    return "".join(parts)


if __name__ == "__main__":
    reads = parse_fasta(sys.stdin.read())
    print(assemble(reads))