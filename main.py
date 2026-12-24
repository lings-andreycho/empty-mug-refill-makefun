"""Empty Mug, 3 PM: The Refill Text.

One witty text, under 159 characters, from an empty desk mug at
3 PM begging its owner for an afternoon refill. The program writes
that single line to /output/entry.txt when the grader's output
directory exists, and to ./entry.txt otherwise.
"""

import os

# Voice first: lowercase, tired, and keeping receipts. Four beats
# carry it — the hour, the ring as evidence, a grievance with a
# plea, and an office threat nobody wants tested.
TEXT = (
    "hey. it's 3pm. i held your whole morning together and all i have "
    "left is a coffee ring and trust issues. refill me before i "
    "unionize with the printer."
)

REQUIRED_BEATS = ("3pm", "coffee ring", "trust issues", "refill me", "printer")


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def validate(line):
    if "\n" in line or "\r" in line:
        raise ValueError("the refill text must be a single line")
    if not 1 <= len(line) < 159:
        raise ValueError(f"text is {len(line)} characters; limit is under 159")
    missing = [beat for beat in REQUIRED_BEATS if beat not in line]
    if missing:
        raise ValueError(f"missing joke beats: {', '.join(missing)}")
    return line


def main():
    line = validate(TEXT.strip())
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(f"{len(line)} chars -> {path}")
    print(line)


if __name__ == "__main__":
    main()
