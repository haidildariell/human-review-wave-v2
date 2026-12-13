"""Funniest One-Line Review of Being Human Wins - entry v2."""

REVIEW = "Human: you wave back at someone waving behind you, then fix your hair for a full minute to sell it"
RATING = "2 stars."
ENTRY = REVIEW + " — " + RATING


def write_entry(text):
    """Write the entry to the output directory, best effort."""
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        pass


def main():
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
