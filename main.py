#!/usr/bin/env python3
"""Write the one-line excuse for being late to entry.txt."""

import os

LINE = (
    "Sorry I'm late — I arrived early, sat in the car scrolling, and lost "
    "twenty minutes to a video called 'How to Stop Wasting Time.'"
)


def resolve_output_dir() -> str:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured is not None:
        return configured
    else:
        return "/output"


def write_entry(output_dir: str) -> None:
    payload = LINE + "\n"
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(payload)


def main() -> None:
    os.umask(0o022)
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    write_entry(output_dir)


if __name__ == "__main__":
    main()
