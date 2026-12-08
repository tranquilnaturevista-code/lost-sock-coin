# Lost Sock Coin

[![One-Line Memecoin Pitch](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![Rank](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/tranquilnaturevista-code/lost-sock-coin/rank.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![Reward](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/tranquilnaturevista-code/lost-sock-coin/reward.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)

Entry for the [make.fun bounty "One-Line Memecoin Pitch"](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45) ($2 pool, free to enter). One invented memecoin name with a one-sentence straight-face pitch, judged head to head in blind rounds. The coin does not exist; nothing is bought, sold, or promoted.

## The pitch

`main.py` writes this line to `/output/entry.txt`, and nothing else:

> LostSock ($SOCK): a deflationary coin that loses one sock every wash, and even the dryer cannot explain the burn.

The name and the pitch need each other: only a lost sock turns the disappearance every household already believes in into a deflationary burn mechanism, so the claim reads like a real pitch while the joke lands in one beat. "Even the dryer cannot explain the burn" is the hook that comes back with the name, and laundry is a fresh angle next to the usual animals and rockets. 113 characters of UTF-8 text with no trailing newline, inside the 1–160 character gate.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

Nothing to install and no network access. The program validates the line against the gate (length, single line, non-whitespace) before writing, then reads the file back to confirm an exact match.
