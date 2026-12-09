"""Wi-Fi Password Punchline Sprint entry.

Writes a single one-line joke about Wi-Fi passwords to /output/entry.txt,
the artifact the house gate scores (UTF-8, 1-140 characters).
"""

from pathlib import Path

LINE = "My Wi-Fi password is 24 characters long, and I'm the only person it has ever kept out."

# The house gate requires 1 to 140 characters of UTF-8 text, not only
# whitespace. Guard the line here so a future edit cannot silently
# invalidate the entry.
assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters, gate needs 1-140"


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
