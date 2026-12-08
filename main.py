ENTRY = "Sometime today, a stranger will hold a door for you, you will do the little half-jog and the grateful nod, and for three seconds the whole world will feel beautifully well run."


def validate(text: str) -> None:
    """Check the entry fits the 1-280 character gate and is not blank."""
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"


def write_entry(text: str) -> None:
    """Write the entry to /output/entry.txt, falling back to ./entry.txt."""
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(text)


def main() -> None:
    validate(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
