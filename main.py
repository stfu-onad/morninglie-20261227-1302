"""One Sentence: The Lie You Tell Yourself Every Morning.

Writes one single sentence (at most 240 characters) to /output/entry.txt.
The gate: UTF-8 text, 1..240 characters, not only whitespace.
"""
import os

LINE = (
    "Every morning, phone still warm from scrolling past midnight, "
    "I hit snooze and swear I'll sleep early tonight—as if the "
    "night owl were someone else I could fire."
)


def main() -> None:
    # One sentence only: exactly one terminal period, inside the 240-char gate.
    assert LINE.endswith(".") and LINE.count(".") == 1, LINE
    assert 1 <= len(LINE) <= 240, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
