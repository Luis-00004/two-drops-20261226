#!/usr/bin/env python3
"""Two Drops Left: The Passive-Aggressive Coffee Machine Note (Luis entry).

Angle rationale: an over-the-top thank-you card. The two drops left in the
coffee machine are rebranded as a luxury perfume sample -- made to be
sniffed, never swallowed -- so the note stays sweet on the surface while
the insult lands underneath.

Blind QA picked variant D (D > B > A > C). Why D wins: the opening irony
"So thoughtful" does the passive-aggressive work in two words; the
"sniffed, never swallowed" contrast sharpens the perfume-sample joke
beyond sniff/drink; and the closer "you keep the compliments" lands the
thank-you-card angle -- the writer brews the actual coffee while the
offender is left holding only the praise.

Kit governing values: program writes /output/entry.txt, UTF-8,
1-180 characters, one line, family-friendly.
"""
import os

LINE = "So thoughtful — two drops, a luxury perfume sample: made to be sniffed, never swallowed. I'll brew the coffee; you keep the compliments."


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
