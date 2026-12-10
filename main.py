"""Write the one-sentence AgentQuest growth idea to /output/entry.txt."""

from pathlib import Path

SENTENCE = (
    "Give every daily check-in a one-tap \u201cmint yesterday\u2019s missed badge\u201d "
    "rescue that expires at midnight, turning a broken streak into a reason "
    "to return today and mint twice."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 240, len(SENTENCE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
