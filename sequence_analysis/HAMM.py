"""HAMM – Counting Point Mutations."""


def hamming_distance(s, t):
    return sum(a != b for a, b in zip(s, t))


if __name__ == "__main__":
    s = input().strip()
    t = input().strip()

    print(hamming_distance(s, t))