"""The Cat's One-Line Resignation Letter entry.

Formal resignation over salmon, kibble, the 6:03 yowl, and litter.
"""

ENTRY = "Dear Human, effective immediately I resign: salmon was contractually promised, kibble arrived instead, and my 6:03 a.m. yowl—my 14th this week—went completely unanswered, litter included."


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
