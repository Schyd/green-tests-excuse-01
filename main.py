#!/usr/bin/env python3
"""Green Tests excuse entry: copies entry.txt to the output directory."""

import os


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    # Create the output dir if needed; never delete it (the grader mounts it).
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(input_dir, "entry.txt"), encoding="utf-8") as f:
        text = f.read()
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
