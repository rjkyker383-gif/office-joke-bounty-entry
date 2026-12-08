#!/usr/bin/env python3
"""Validate the one-sentence make.fun office-joke entry."""
from pathlib import Path
import re
import sys

MAX_CHARACTERS = 199
JOKE_FILE = Path(__file__).with_name("joke.txt")


def validate(text: str) -> list[str]:
    errors: list[str] = []
    value = text.strip()
    if not value:
        return ["joke.txt is empty"]
    if len(value) > MAX_CHARACTERS:
        errors.append(f"Entry is {len(value)} characters; limit is under 200")
    # Require one terminal punctuation mark and reject sentence-ending
    # punctuation anywhere before the final character.
    if value[-1] not in ".!?":
        errors.append("Entry must end with ., !, or ?")
    if re.search(r"[.!?](?:[\\"')\\]]*)\\s+\\S", value[:-1]):
        errors.append("Entry appears to contain more than one sentence")
    if "\\n" in value:
        errors.append("Entry must be a single line")
    return errors


def main() -> int:
    text = JOKE_FILE.read_text(encoding="utf-8")
    errors = validate(text)
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    print(f"PASS: one sentence, {len(text.strip())} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
