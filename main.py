"""One Packet, One Genius Upgrade.

Entry for the make.fun bounty of the same name: one sentence, at
most 180 characters, naming the single best upgrade that turns a
packet of instant noodles into a restaurant-grade bowl. The
program writes that sentence to /output/entry.txt.
"""

from pathlib import Path

SENTENCE = (
    "Whisk a spoon of chili crisp into the hot broth and it turns "
    "glossy, smoky and fiery, clinging to every noodle like a "
    "slow-simmered restaurant sauce."
)
MAX_CHARS = 180
OUTPUT_PATH = Path("/output/entry.txt")


def check(sentence: str) -> None:
    """Hold the entry to the gate before anything is written."""
    if sentence != sentence.strip():
        raise ValueError("entry has stray surrounding whitespace")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry must stay on one line")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be a single sentence ending in a period")
    if not 1 <= len(sentence) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(sentence)} characters, gate allows 1-{MAX_CHARS}"
        )


def main() -> None:
    check(SENTENCE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
