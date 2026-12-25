"""One-line review of my own life in 2026.

Writes the single entry line to /output/entry.txt, as the competition
harness expects. Pure standard library, no network, deterministic.
"""

import os

LINE = (
    "★★☆☆☆: a store clerk, a baby on the way, and an AI with 940 skills "
    "spent 2026 chasing free money — final earnings, $1.53."
)


def output_path():
    """Grader path when available, local fallback for development runs."""
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output/entry.txt"
    except OSError:
        pass
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main():
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
