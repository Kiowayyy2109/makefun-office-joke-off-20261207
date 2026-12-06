# The One-Sentence Office Joke-Off — make.fun entry
# Writes a single one-sentence office joke to /output/entry.txt.
import os

LINE = "The office printer only ever jams on urgent documents, so technically it has the best prioritization skills in the whole company."

assert 1 <= len(LINE) <= 199, "joke must fit the 199-character gate"
assert LINE.count(".") == 1 and LINE.endswith("."), "exactly one sentence"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
