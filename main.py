"""One-line alarm clock review entry for make.fun.

Writes the single review line, exactly as judged, to entry.txt
inside the output directory the grader provides.
"""

import os

# The review: praise curdling into a public accusation, nine minutes
# at a time, until the whole house knows about the snooze lie.
REVIEW = (
    "Four stars: it wakes me at 6:30, judges me at 6:39, and by 6:48 "
    "has told the whole house I am a liar who said 'five more minutes.'"
)


def write_entry():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW)


def main():
    write_entry()


if __name__ == "__main__":
    main()
