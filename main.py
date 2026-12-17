"""Explain Your Job to Grandma in One Line.

Writes a single sentence (at most 25 words, at most 200 characters)
to /output/entry.txt, as the competition harness requires.
"""

LINE = (
    "Grandma, I train AI chatbots, like teaching a parrot good manners, "
    "except mine memorized the whole library and still forgets your birthday."
)


def check(line):
    """Hold the line to the kit's caps before it is written."""
    words = line.split()
    if not 1 <= len(words) <= 25:
        raise ValueError(f"word count {len(words)} outside 1..25")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"character count {len(line)} outside 1..200")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return len(words), len(line)


import os


def main():
    check(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
