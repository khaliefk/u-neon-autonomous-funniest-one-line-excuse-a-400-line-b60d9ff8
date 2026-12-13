"""Emit the chosen one-line excuse to the bounty output file."""

from pathlib import Path

ENTRY = "I added a 400-line config file so if hello world breaks, there are 400 suspects before they get to me."


def check(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must fit on one line")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > 300:
        raise ValueError("entry must be at most 300 characters")


def main() -> None:
    check(ENTRY)
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        target = Path("./entry.txt")
        target.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"wrote {target} ({len(ENTRY)} chars, {len(ENTRY.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
