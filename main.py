"""Write the make.fun bounty entry to /output/entry.txt.

The contest accepts a single line of at most 800 characters. The entry is kept
as one literal, validated before any filesystem write, and written verbatim
with no trailing newline.
"""

import os

# Final contest entry: kept as one literal so validation sees the whole text.
ENTRY_TEXT = (
    "Orange-Rose Veil (original inspired-by blend, 10 ml): In a clean glass vial, add 7 ml perfumer's alcohol or 190-proof vodka. With a dropper add 6 drops sweet orange and 4 bergamot; swirl. Add 5 rose, 3 jasmine and 2 lychee fragrance oil, then 3 patchouli, 2 vetiver, 2 vanilla and 3 white-musk oil. Cap, shake, label with the date, and rest 48 hours in the dark, shaking daily. Top up to 10 ml with alcohol and rest one week. Patch-test a little on the inner elbow and stop if irritated; never apply oils undiluted, keep away from eyes and flame. Bright citrus first, a rosy heart, then a soft woody-musk drydown."
)

# Entry limits and output location.
MAX_CHARS = 800
OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, OUTPUT_FILENAME)


def validate_entry(text):
    """Return text if it is non-empty, single-line, and within the limit."""
    if not text:
        raise ValueError("entry text is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry text is {len(text)} chars, limit is {MAX_CHARS}"
        )
    return text


def write_entry(text, path):
    """Write text verbatim (no trailing newline) and return the path."""
    output_dir = os.path.dirname(path) or "."
    os.makedirs(output_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return path


def main():
    """Validate the final entry text, then write it to the output path."""
    validate_entry(ENTRY_TEXT)
    return write_entry(ENTRY_TEXT, OUTPUT_PATH)


if __name__ == "__main__":
    main()
