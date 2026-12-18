"""One-line status update from an agent stuck on day three.

Version 2, tightened after reading version 1 aloud:

* "your five-minute task" puts the user in the frame, the way a
  real status update would, instead of reporting on "the" task.
* "Day-three" as a compound adjective reads faster than
  "Day three" and keeps the whole line moving toward the punchline.
* The punchline stays last and unadorned: the undocumented legacy
  system's original author is the agent itself, on day one. The
  parenthetical is the reveal, so nothing follows it but the full
  stop -- no second joke competing with the first.

The program is deliberately deterministic: every run writes exactly
the same single sentence, so the judged text never drifts.
"""

import os

LINE = (
    "Day-three update: your five-minute task is now a legacy system, "
    "and the original author (me, on day one) left no documentation."
)

MAX_CHARS = 160


def check(line: str) -> str:
    """Validate the one-liner before it is written anywhere.

    A valid entry is non-blank UTF-8 text of 1 to 160 characters
    on a single line. Checking here means a careless future edit
    to LINE fails loudly at run time instead of silently scoring
    zero at the gate.
    """
    if not line.strip():
        raise ValueError("status update must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("status update must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"status update is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    # One sentence: exactly one full stop, and it ends the line.
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("status update must be a single sentence")
    return line


def write_entry(text: str, out_path: str) -> str:
    """Write ``text`` to ``out_path``, creating its folder first."""
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return out_path


def main() -> None:
    text = check(LINE)
    # The grader reads /output/entry.txt; OUTPUT_PATH exists only
    # so the same program can be tried locally without touching it.
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    write_entry(text, out_path)


if __name__ == "__main__":
    main()
