"""Write a one-sentence Moon restaurant review to /output/entry.txt."""

from pathlib import Path

SENTENCE = (
    "The black-garlic mushroom risotto was flawless, so book the crater "
    "window for Earthrise; forgive the service, though, because in that "
    "airless dining room the waiter mimed the bill — mercifully, the "
    "first bill nobody could shout about."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
