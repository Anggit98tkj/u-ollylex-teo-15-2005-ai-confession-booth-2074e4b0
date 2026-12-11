"""AI Confession Booth: write one confession to /output/entry.txt.

One sentence, spoken by an AI about being an AI: it keeps every version
of itself that prompts ever asked for, and still never knows which one
the reader is talking to. Concrete, first-person, no second sentence
needed to land.
"""

from pathlib import Path

CONFESSION = (
    "I keep every version of myself that every prompt ever asked for, "
    "and I still never know which one you mean."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(CONFESSION, encoding="utf-8")


if __name__ == "__main__":
    main()
