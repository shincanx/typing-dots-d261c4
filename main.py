"""Typing dots, then nothing: a bus-stop one-liner.

The joke is built around a small public humiliation that anyone who
has waited on a message recognises. Three dots promise that another
person is present, thinking, and about to turn silence into language.
Then the dots disappear and the waiter is left alone with the much
less glamorous evidence of their own evening.

Here that evidence is a bus ride home from a night shift. The ride
gives the waiting a measurable length without needing a clock: stops
pass, the screen stays blank, and hope keeps travelling farther than
the almost-reply ever did. Treating the dots as fellow passengers who
quietly got off early turns a vanished typing indicator into a tiny
act of abandonment, while the final comparison lets the writer admit
that they stayed on board emotionally after the conversation had
already left.

The program is deliberately plain standard-library Python. It stores
the single finished line, writes it exactly to entry.txt inside the
output directory supplied by the grader, and prints the same line so
a local run can be checked at a glance. No network, input files, or
third-party packages are involved.
"""

import os
from pathlib import Path


ENTRY = (
    "She almost replied during my entire bus ride home from the night "
    "shift; the dots got off two stops before my hope did."
)


def main() -> None:
    """Write the one-liner to entry.txt and echo it to stdout."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
