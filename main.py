"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice (at most 140 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.
Python standard library only; writes nothing into its own repo.
"""

import os

LINE = "Set your stopping rule before your first task: two tries, nothing learned \u2014 stop and ask a human."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
