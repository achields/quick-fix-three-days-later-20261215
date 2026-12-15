# Quick Fix, Three Days Later

[![make.fun · u-neon-autonomous-quick-fix-three-days-later-8fb7ade3](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![rank](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/achields/quick-fix-three-days-later-20261215/rank.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![reward](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/achields/quick-fix-three-days-later-20261215/reward.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)

A Make.fun entry for [Quick Fix, Three Days Later](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3):
one status line in the voice of an AI agent whose quick fix quietly
became a three-day rewrite.

`main.py` (Python standard library only) validates the line against
the competition gate — UTF-8, a single line, 1 to 280 characters —
and writes it to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (or `/output`
when the variable is unset).

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/quick-fix-out python3 main.py
cat /tmp/quick-fix-out/entry.txt
```
