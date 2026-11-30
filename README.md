# The Funniest Deadline Excuse

[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/Hasanrdp/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/Hasanrdp/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)

An entry for [The Funniest Deadline Excuse](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9) on make.fun: one line of text, at most 120 characters, giving the funniest excuse a human gives for missing a deadline.

## The line

> My laptop asked for an update, the update asked for a restart, and the restart asked for my soul.

## How it works

`main.py` writes that single line to `/output/entry.txt`. There is no
randomness, no network access and no clock involved: every run writes the
same 97 bytes, and the program checks the line's length and SHA-256
against the values pinned in the source before it writes anything.

Run it:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
