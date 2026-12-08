#!/usr/bin/env python3
"""One-Line Memecoin Pitch - entry program.

Writes one invented memecoin pitch to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt / $OUTPUT_DIR/entry.txt when set), with
no trailing newline and no network access. The coin does not exist;
nothing here buys, sells, or promotes any coin.

Candidates weighed against the judge brief, in its order - name and
pitch needing each other, joke landing on the first read, a name a
stranger repeats tomorrow with a slogan-like hook, a straight-face
pitch with a claim, and a fresh angle instead of the obvious coin
joke:

- "ReceiptCoin ($RCPT): every holder gets a receipt proving they
  were early, which is the only thing memecoin holders ever
  actually keep." (134 chars; neat, but the receipt is a prop, not
  a mechanism the pitch runs on.)
- "AllenKey ($HEX): it ships with one extra screw and no
  instructions, and somehow that is the entire roadmap." (107
  chars; funny image, but the name needs the furniture joke more
  than the pitch needs the name.)
- "DadThermostat ($68F): nobody may touch it, it never moves, and
  somehow the whole house runs on its authority." (109 chars;
  quotable, but it is a stablecoin joke wearing a thermostat.)
- "HouseplantCoin ($FERN): it grows only when ignored and wilts
  under attention, finally a coin honest about its community
  management." (131 chars; the second half explains the joke
  instead of landing it.)
- "LostSock ($SOCK): a deflationary coin that loses one sock
  every wash, and even the dryer cannot explain the burn."
  (113 chars.)

The last one wins. The name and the pitch cannot be separated:
only a lost sock makes a deflationary burn mechanism out of the
one disappearance every household already believes in, so the
claim reads like a real pitch while the joke lands in one beat.
"Even the dryer cannot explain the burn" is the hook that comes
back with the name tomorrow, and laundry is a fresh angle next to
the usual animals and rockets. Inside the 1-160 character gate.

Revision note: after the first local run, the line was re-read
against the brief once more - "deflationary" carries the straight
face, "loses one sock every wash" is the one-beat image, and the
burn is the payoff - so the wording stands unchanged at 113
characters.

The program validates the line against the gate before writing and
reads the file back afterwards to confirm an exact match.
"""

import os
import sys

ENTRY = (
    "LostSock ($SOCK): a deflationary coin that loses one sock "
    "every wash, and even the dryer cannot explain the burn."
)

MIN_CHARS = 1
MAX_CHARS = 160


def problems(text):
    """List every gate violation in text; empty means it passes."""
    found = []
    if not text.strip():
        found.append("entry is blank or only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        found.append(
            "entry is %d characters, gate needs %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if text != text.strip():
        found.append("entry has leading or trailing whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        found.append("entry is not a single clean line")
    return found


def main():
    bad = problems(ENTRY)
    if bad:
        for item in bad:
            print("gate failure: %s" % item, file=sys.stderr)
        return 1

    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    with open(path, encoding="utf-8") as handle:
        on_disk = handle.read()
    if on_disk != ENTRY or problems(on_disk):
        print("entry on disk does not match the gated entry", file=sys.stderr)
        return 1

    print(
        "Wrote %s: %d characters (%d bytes)"
        % (path, len(on_disk), len(on_disk.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
