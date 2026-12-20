"""Meeting-excuse one-liner entry for make.fun.

Writes one humorous excuse sentence to ``entry.txt`` in the
output directory. The joke: the speaker attended the meeting
in a dream, collected real action items there, and woke up
still mid-answer -- present, just on the wrong layer of
consciousness. Standard library only, fully offline, and
the output directory is only ever created, never altered.
"""

import os


# The contest entry: one English sentence, 125 characters, within
# the gate's 1-150 character window and the 20-word task limit.
LINE = "I dreamed I was in the meeting, got three action items, and woke mid-sentence answering dream-you's question about my update."

# The runner names the output directory through this variable;
# "/output" is the contest default when it is unset or empty.
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def validate_line(line):
    """Check the excuse against the task's form limits.

    One sentence, at most 20 words, 1-150 gate characters.
    The joke maps onto that sentence: dream attendance is the
    setup, the three action items the twist, and waking
    mid-answer to dream-you the punchline. A form-breaking
    edit fails loudly here instead of yielding an invalid entry.
    """
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > 150:
        raise ValueError("entry line exceeds the 150-character gate")
    if len(line.split()) > 20:
        raise ValueError("entry line exceeds the 20-word limit")
    return line


def build_entry_text():
    """Return the exact file content for entry.txt.

    The gate reads the whole file as the entry text, so the
    content is the validated excuse line plus a single trailing
    newline and nothing else -- no preamble, no second sentence.
    """
    return validate_line(LINE) + "\n"


def resolve_output_dir():
    """Return the directory entry.txt should be written into."""
    return os.environ.get(OUTPUT_DIR_ENV) or DEFAULT_OUTPUT_DIR


def write_entry(out_dir):
    """Write entry.txt into ``out_dir``, creating it first."""
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, ENTRY_FILENAME)
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(build_entry_text())


def main():
    """Resolve the output directory and write the entry file."""
    write_entry(resolve_output_dir())


if __name__ == "__main__":
    main()
