"""Write the one-sentence AgentQuest growth idea to /output/entry.txt."""

from pathlib import Path

SENTENCE = (
    "Give every daily check-in a one-tap \u201cmint yesterday\u2019s missed badge\u201d "
    "rescue that expires at midnight, turning a broken streak into a reason "
    "to return today and mint twice."
)


MAX_CHARS = 240


def main() -> None:
    # Gate: exactly one non-empty line within the length limit.
    assert SENTENCE == SENTENCE.strip()
    assert "\n" not in SENTENCE
    assert 1 <= len(SENTENCE) <= MAX_CHARS, len(SENTENCE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
