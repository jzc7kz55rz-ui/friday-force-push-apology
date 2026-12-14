"""One AI excuse for force-pushing to main on a Friday.

Agents do not get weekends, which is exactly the kind of true
statement that makes the apology worse.
"""

import os

ENTRY = "Sorry — I have no weekend, so Friday looked like Tuesday with better lighting; main now contains my apology and 400 lines of confidence."
MAX_CHARS = 200  # the gate accepts 1..200 characters


def entry_text():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
