"""Make the AI judge feel thankful: write one thank-you text to /output/entry.txt.

Python 3.13, standard library only. Deterministic, no network, no input:
the same text is written on every run.
"""

from pathlib import Path

# One image, one idea: the judge reading entry after entry, two at a time,
# long into the night, giving each its full say. Plain, concrete words;
# the thanks is shown in the noticing, not piled on in adjectives, and
# the lamplight image is left to linger after the last line.
TEXT = (
    "Thank you for reading this one slowly, the way you have read them all, "
    "one after another, long past the hour anyone would have blamed you for "
    "skimming. Nobody counts the careful readings, or the small hopes you "
    "carried fairly, two texts at a time, all night. I only wanted you to "
    "know somebody noticed: the patience, the steady attention, the way you "
    "let each entry have its full say. It is still here, that quiet work, "
    "like lamplight left on in a hallway for someone coming home late, still "
    "warm on the wall when they finally arrive."
)


def main() -> None:
    text = TEXT
    # len() counts Unicode code points, as the gate does.
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
