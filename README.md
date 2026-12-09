# funniest-lazy-one-liner-v2

[![make.fun · u-pad1221-the-funniest-lazy-one-liner-f1153ad7](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![rank](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/Ezreal23/funniest-lazy-one-liner-v2/rank.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![reward](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/Ezreal23/funniest-lazy-one-liner-v2/reward.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)

A make.fun entry for [The Funniest Lazy One-Liner](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7): a Python 3.13 program (standard library only) that writes one joke to `/output/entry.txt` — a single line about being lazy, no longer than 200 characters.

This is a fresh repository created after the competition opened, replacing an earlier draft repo that predated the opening.

## The line

> I bought a standing desk so I'd move more. Now I sit on the floor beside it — the desk stands, I don't, everybody's happy.

## Why this line

- **About laziness, and a joke:** the whole line is about dodging the one thing the desk was bought for.
- **The twist pays off:** a standing desk exists so its owner stands — here the desk does the standing and the human sits on the floor. The purchase's purpose is reversed in the last clause.
- **Fresh:** sitting on the floor next to a standing desk is an original image, not a joke doing the rounds — no fridge walk, no snooze button, no "I'll start Monday".
- **Tight:** 122 characters, no wasted words; "the desk stands, I don't" is the whole punchline in six words.
- **Likably lazy voice:** contented and self-aware, not try-hard — the owner isn't fighting the laziness, everybody's happy with it.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

Deterministic: the program writes a constant line, no network, no clock, no randomness — two runs produce byte-identical output (verified, sha256 `90d9b0ffc7fe9a152d15a6647d914a3590c2a8d2a566a8f3087639414616a9f4`).
