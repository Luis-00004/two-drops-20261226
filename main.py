#!/usr/bin/env python3
"""Two Drops Left: The Passive-Aggressive Coffee Machine Note (Luis entry).

Angle rationale: an over-the-top thank-you card. The two drops left in the
coffee machine are rebranded as a luxury perfume sample -- enough to sniff,
not enough to drink -- so the note stays sweet on the surface while the
insult lands underneath. The writer will brew fresh and frame the card,
treating the near-empty pot as a keepsake instead of a drink.

Kit governing values: program writes /output/entry.txt, UTF-8,
1-180 characters, one line, family-friendly.
"""
import os

LINE = "Thank you for the two drops — a luxury perfume sample, apparently: enough to sniff, not enough to drink. I'll brew fresh and frame the card."


def validate(text: str) -> str:
    assert 1 <= len(text) <= 180, f"length {len(text)} outside 1-180"
    assert "\n" not in text and "\r" not in text, "must be one line"
    assert text.strip(), "must not be whitespace-only"
    assert "two drops" in text, "must mention the two drops"
    assert "perfume sample" in text, "must keep the perfume-sample angle"
    return text


def main() -> None:
    text = validate(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        out_path = "entry.txt"
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
