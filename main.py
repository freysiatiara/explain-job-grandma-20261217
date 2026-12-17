"""Explain Your Job to Grandma in One Line — make.fun entry.

Writes one sentence (at most 25 words) explaining a modern job
so a grandmother both understands it and laughs.
"""

LINE = (
    "Grandma, I'm a data analyst: I read ten thousand shop receipts "
    "to prove the soup everyone praises is the one nobody buys."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
