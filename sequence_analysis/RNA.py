"""RNA – Transcribing DNA into RNA."""


def transcribe(dna):
    return dna.replace("T", "U")


if __name__ == "__main__":
    print(transcribe(input().strip().upper()))
