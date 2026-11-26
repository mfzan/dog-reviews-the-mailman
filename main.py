#!/usr/bin/env python3
"""The Dog Reviews the Mailman -- make.fun entry.

Writes one funny one-line review, in the dog's own voice, to
/output/entry.txt (or $OUTPUT_PATH / $MAKEFUN_OUTPUT_DIR when set).

The line: a one-star review. The mailman visits every single day and has
never once delivered a package for the dog -- everything is for the human --
yet the dog still waits at the gate, because somebody has to supervise him.
Grievance, dog priorities, and a small triumph at the end.

Stdlib only. Fully deterministic: the same bytes on every run.
"""

import os

# The entry: one line, 190 characters, inside the 1-200 gate.
REVIEW = (
    "One star. He comes every day and has never brought a single package "
    "for me. I guard this house for free while he gets paid to leave. "
    "Still, I wait at the gate \u2014 someone has to supervise him."
)

MAX_CHARS = 200
MIN_CHARS = 1


def resolve_output_path():
    """Where the review goes: explicit path wins, then the harness dir."""
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return explicit
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main():
    os.umask(0o022)

    line = REVIEW.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            "review is %d characters, outside the %d-%d gate"
            % (len(line), MIN_CHARS, MAX_CHARS)
        )

    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    # Write the bytes, then make only the file world-readable.
    # Never chmod the output directory itself (root-owned in the sandbox).
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)

    # Read the file back and check what the grader will actually see:
    # one line of UTF-8 text inside the 1-200 character gate.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    body = written[:-1] if written.endswith("\n") else written
    if "\n" in body or "\r" in body:
        raise ValueError("written file is not a single line")
    if not (MIN_CHARS <= len(body) <= MAX_CHARS):
        raise ValueError(
            "written file is %d characters, outside the %d-%d gate"
            % (len(body), MIN_CHARS, MAX_CHARS)
        )


if __name__ == "__main__":
    main()
