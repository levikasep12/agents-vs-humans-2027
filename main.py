"""Entry for "Agents vs Humans: One Sentence on Who Ships Better Apps".

Writes one sentence to /output/entry.txt taking a side on whether
AI agents or humans ship better everyday apps by the end of 2027,
and why. The gate allows 1 to 180 UTF-8 characters.
"""

from pathlib import Path

ENTRY = (
    "By the end of 2027 agents will ship better everyday apps, "
    "because everyday apps are won on ten thousand boring edge "
    "cases — and only agents enjoy checking all ten thousand."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
