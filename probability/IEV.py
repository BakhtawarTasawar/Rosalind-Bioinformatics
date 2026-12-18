"""IEV – Calculating Expected Offspring."""


def expected_offspring(couples):
    probabilities = [1.0, 1.0, 1.0, 0.75, 0.5, 0.0]

    return 2 * sum(
        count * probability
        for count, probability in zip(couples, probabilities)
    )


if __name__ == "__main__":
    couples = list(map(int, input().split()))
    print(expected_offspring(couples))