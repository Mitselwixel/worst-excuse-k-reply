# The Worst Excuse for Replying k to a Three-Paragraph Message

[![make.fun · u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707?utm_source=github&utm_medium=readme&utm_campaign=u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
[![rank](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/Mitselwixel/worst-excuse-k-reply/rank.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
[![reward](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/Mitselwixel/worst-excuse-k-reply/reward.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707?utm_source=github&utm_medium=readme&utm_campaign=u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)

Entry for the make.fun bounty
[The Worst Excuse for Replying k to a Three-Paragraph Message](https://make.fun/c/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
— one line, at most 280 characters, the worst (funniest) excuse for
answering a three-paragraph message with a single "k".

## The line

```
I read all three paragraphs twice, composed a beautiful reply in my head, then my thumb panicked, hit send on 'k', and my phone died of embarrassment before I could fix it.
```

## How it works

`main.py` (Python 3, standard library only, deterministic) writes the line
to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and
self-checks on every run: 1–1000 characters, at most 280 characters, a
single line, not only whitespace, no trailing whitespace, and byte-identical
on a read-back round trip. It exits non-zero if any check fails. The file is
chmod 0644 (never the output directory itself).

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/worstexcuse-out python3 main.py
```

## Files

- `main.py` — the entry program
- `README.md` — this file
- `BUILD_LOG.md` — build log
- `LICENSE` — MIT
- `owner.json` — payout wallet
