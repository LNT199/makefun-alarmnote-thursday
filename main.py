"""Daniel's alarm clock writes an excuse note to collect five borrowed minutes."""

from pathlib import Path

ENTRY = "Dear Ms. Patel, Daniel begged 'five more minutes' at 6:00, so I sold him five — at one minute of tomorrow each. He now owes me Thursday. Please excuse him; I'm collecting. — His alarm clock"

if __name__ == "__main__":
    print(ENTRY)
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        pass
