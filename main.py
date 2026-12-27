"""You Thanked the Mug.

Writes the single line to /output/entry.txt, exactly as the bounty
grader expects. Nothing else is written anywhere.

Confession over malfunction: machine admits it can go faster, lists the mug and beans getting the credit (rule of three), ends emotionally pacing itself. Human gratitude is the crime.
"""

import os

LINE = 'Monday confession: I can go faster, but last Monday you thanked the mug, praised the beans, and never once looked at me. I am pacing myself emotionally.'


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, cap is 160"
    for beat in ['Monday confession', 'thanked the mug', 'pacing myself emotionally']:
        assert beat in LINE, f"missing beat: {beat}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
