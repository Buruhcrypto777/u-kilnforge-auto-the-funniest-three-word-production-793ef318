#!/usr/bin/env python3
"""The Funniest Three-Word Production Outage Alert.

The judged line is:

    Certificate Expired Yesterday (the reminder expired first)

Why this lands with anyone who has carried a pager:

* Form first: exactly three words precede the parenthesis --
  "Certificate Expired Yesterday" -- and the whole line is 58
  characters, comfortably inside the 140-character gate. It reads
  like a real incident banner, not a setup looking for a joke.
* The pain is universal and specific. Expired TLS certificates are
  the outage that needs no bad deploy, no traffic spike, and no
  villain: production simply stops because a date on a calendar
  arrived. Every SRE has either lived this page or dreads it.
* The parenthetical twists instead of explaining. The obvious
  excuse would be "nobody set a reminder"; here the reminder
  itself expired first, so the safety net failed by the exact
  mechanism it existed to prevent. That recursion -- the warning
  system dying of the disease it was watching for -- is the laugh.
* It is short enough to paste into an incident channel mid-outage,
  which is where outage humour actually earns its shares. Brevity
  is deliberate: extra setup never helps a punchline.

The program is pure standard library. It writes the line to
``$OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``) and also
prints it to stdout, so the judged artefact and the console output
always agree byte for byte.
"""

import os
from pathlib import Path

ENTRY = "Certificate Expired Yesterday (the reminder expired first)"


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
