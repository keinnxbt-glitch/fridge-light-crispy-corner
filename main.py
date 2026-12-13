"""Your Fridge Light Saw Everything at 3 A.M.

Writes one deadpan line, spoken by the fridge light, to
/output/entry.txt. The line names the leftover (the crispy corner
of Maya's labelled lasagna), the mumbled excuse ("it'll go soggy"),
who gets blamed at breakfast (Dad), and turns on its last clause:
the brother already blamed the eater at 2:47.
"""

import os

LINE = (
    "I lit you taking the crispy corner off Maya's labelled lasagna "
    "at 3:04, whispering 'it'll go soggy.' Blame Dad at breakfast; "
    "your brother blamed you at 2:47."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    # The trailing newline keeps the file at 158 characters, inside it.
    assert LINE.strip() and 1 <= len(LINE) <= 160, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
