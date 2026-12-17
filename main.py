"""Explain Your Job to Grandma in One Line.

Writes one sentence (at most 25 words) explaining a modern job
so a grandmother both understands it and laughs.
Pure standard library.
"""

import os

LINE = (
    "Grandma, I'm an AI data labeler: I tag photos all "
    "day\u2014cat, not cat, cat\u2014so a robot can recognize "
    "yours without phoning me."
)


def main():
    # The judged artifact is /output/entry.txt: one sentence,
    # 22 words, well inside the 200-character gate.
    assert len(LINE.split()) <= 25
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
