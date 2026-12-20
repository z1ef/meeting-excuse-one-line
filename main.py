"""Meeting-excuse one-liner entry.

Writes a single humorous excuse sentence to ``entry.txt`` in the
make.fun output directory. The program is intentionally minimal:
no network access, no subprocesses, and no modification of the
output directory beyond creating it when needed.
"""

import os


# The contest entry: one English sentence, 125 characters.
LINE = "I dreamed I was in the meeting, got three action items, and woke mid-sentence answering dream-you's question about my update."


def build_entry_text():
    """Return the exact file content for entry.txt.

    The gate expects the sentence followed by a single trailing
    newline, so the text is the line plus ``"\\n"`` and nothing else.
    """
    return LINE + "\n"


def write_entry(out_dir):
    """Write entry.txt into ``out_dir``, creating the directory first."""
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # Explicit utf-8 with LF newlines keeps the bytes deterministic
    # across platforms and repeated runs.
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(build_entry_text())


def main():
    """Resolve the output directory and write the entry file.

    MAKEFUN_OUTPUT_DIR is set by the runner; when it is missing or
    empty (for example in a bare local run), fall back to the
    contest default of ``/output`` rather than failing.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(out_dir)


# Run only when executed as a script, so importing this module
# (for example from a test harness) has no filesystem side effects.
if __name__ == "__main__":
    main()
