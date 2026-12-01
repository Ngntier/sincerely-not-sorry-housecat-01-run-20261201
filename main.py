"""Housecat's one-line apology: a single sentence, written to entry.txt.

The line is the cat's apology for knocking a full cup of coffee onto a
keyboard, with no genuine regret anywhere in it: the spill is the mug's
fault for squatting in the sunbeam, the keys looked thirsty, and the cat
has decided the whole thing counts as rent.
"""

import os

LINE = (
    "Sorry the coffee drowned your keyboard, but the mug was squatting "
    "in my sunbeam, the keys looked thirsty, and I have decided the "
    "spill counts as rent."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
