"""The Fridge Texts at 3AM: one text from a fridge that saw everything.

The line is built as a single escalating arc, not a stack of fridge jokes:
a specific late-night crime (the roommate's last slice, at 2:47), the
owner's alibi (the dog), the fridge's correction (there is no dog), and
the twist that makes the fridge needy as well as observant: its silence
has a price, and the price is one new light bulb.
"""

from pathlib import Path

# The crime, the alibi, the correction, and the price of silence.
CRIME = "You ate your roommate's last slice of pizza at 2:47 and blamed the dog."
CORRECTION = "We don't have a dog."
PRICE = "My silence costs one new light bulb."

ENTRY = f"{CRIME} {CORRECTION} {PRICE}"

MAX_CHARS = 160


def validate(text: str) -> str:
    """Return the entry unchanged, or raise if it would fail the gate."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not carry padding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows {MAX_CHARS}")
    text.encode("utf-8")  # the gate reads UTF-8; fail here, not there
    return text


def output_path() -> Path:
    """The harness collects /output/entry.txt; fall back for local runs."""
    harness_dir = Path("/output")
    if harness_dir.is_dir():
        return harness_dir / "entry.txt"
    local_dir = Path("output")
    local_dir.mkdir(exist_ok=True)
    return local_dir / "entry.txt"


def main() -> None:
    line = validate(ENTRY)
    target = output_path()
    target.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
