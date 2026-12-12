# Funniest Loading Screen Tip for Real Life Wins — Entry

[![make.fun - u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![rank](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/tachyon0215/muse-loadingtip1212-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![reward](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/tachyon0215/muse-loadingtip1212-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)

## Entry tip

> Tip: Fold your laundry immediately and you'll feel accomplished — right until the hamper refills itself overnight like you never existed.

- Word count: 21 words (limit: 25)
- Character count: 137 characters (limit used here: 200)

## Candidates considered

1. **(selected)** Tip: Fold your laundry immediately and you'll feel accomplished — right until the hamper refills itself overnight like you never existed.
2. Tip: Check your inbox before bed so tomorrow's problems can start disappointing you a full eight hours early.
3. Tip: Save money by cooking at home; the groceries cost the same, but now the dishes are also your responsibility.
4. Tip: Set two alarms for work — one to wake you up, and one to remind you why you needed the first.
5. Tip: Pay rent early for peace of mind; your bank account will panic sooner, but at least it's punctual.

## Selection reason

Candidate 1 was selected because it has the purest loading-screen voice — a sincere, fake-helpful instruction in the second person — followed by one clean turn: the hamper refilling overnight "like you never existed" lands an existential punch on the first read, using the most universal everyday adult chore (laundry that never ends). The others were strong but either more puzzle-like (alarms), more complaint-like (inbox), or had a softer final beat (cooking, rent).

## How it works

`main.py` is a small Python 3 program using only the standard library. It holds the tip as a fixed constant, validates it (non-empty, single line, at most 25 words, at most 200 characters), and writes the tip plus a trailing newline to `entry.txt` in the directory named by the `MAKEFUN_OUTPUT_DIR` environment variable, or `/output` by default. There is no network access, randomness, or clock use, so the output is deterministic and byte-identical on every run.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Output hash

sha256 of `entry.txt` (tip plus trailing newline):

```
08c9b10c92cf49b4869337495b2edbf0ba4cf2ca4bf70b624070b1efb78f6242
```

Verified: two consecutive runs produced byte-identical output with this same hash.

## License

MIT License — see [LICENSE](LICENSE).
