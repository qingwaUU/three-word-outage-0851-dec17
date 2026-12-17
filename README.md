# Autoscaler Saved Money

[![make.fun · u-kilnforge-auto-the-funniest-three-word-production-793ef318](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/qingwaUU/three-word-outage-0851-dec17/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/qingwaUU/three-word-outage-0851-dec17/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)

> Autoscaler Saved Money (zero servers, zero bill, zero prod)

## Why

The alert sounds like a finance win for exactly three words. Then the
parenthetical does the arithmetic: the savings were real, because the
autoscaler optimized production all the way down to nothing. Zero servers
means zero bill — and, as the last beat lands, zero prod.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The script asserts the line is at most 130 characters, has exactly three
words before the parenthesis, and ends with the closing parenthesis, then
writes it (with a trailing newline) to `/output/entry.txt`. Standard
library only; no dependencies.

## License

MIT
