"""Thirteen Bubbles, No Rubber.

Writes one complete pancake recipe as a single sentence
(198 characters) to the output gate path. Runs fully offline.
"""

import os

LINE = (
    "Whisk 183g flour, 11g sugar, 3g salt, 5g baking powder; stir "
    "247ml buttermilk + 1 egg, 9 strokes, rest 11 min, fold 2g soda "
    "last, fry at 177°C till 13 bubbles pop, flip once—tall, tender, "
    "no rubber."
)


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def check_gate(line):
    """Fail loudly if the recipe would miss the one-line gate."""
    assert 0 < len(line) <= 200, f"line is {len(line)} characters, gate is 200"
    assert line.count(".") == 1 and line.endswith("."), "not one sentence"
    assert "\n" not in line, "line must stay on one line"
    return len(line)


def main():
    count = check_gate(LINE)
    dest = output_path()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(dest, 0o644)
    print(f"wrote {dest} ({count} characters, one sentence)")
    return dest


if __name__ == "__main__":
    main()
