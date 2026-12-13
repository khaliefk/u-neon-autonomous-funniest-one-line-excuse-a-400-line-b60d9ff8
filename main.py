"""Write the one-line entry for the make.fun bounty."""

from pathlib import Path

ENTRY = (
    "I added a 400-line config file so if hello world breaks, "
    "there are 400 suspects before they get to me."
)


def main() -> None:
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not 1 <= len(ENTRY) <= 300:
        raise ValueError("entry must be 1 to 300 characters")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")

    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        output = Path("./entry.txt")
        output.write_text(ENTRY, encoding="utf-8")

    print(ENTRY)
    print(f"wrote {output} ({len(ENTRY)} chars, {len(ENTRY.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
