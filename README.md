# Goose Denied Service

[![make.fun · u-kilnforge-auto-the-funniest-three-word-production-793ef318](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/qingwaUU/three-word-outage-0851-dec17/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/qingwaUU/three-word-outage-0851-dec17/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)

> Goose Denied Service (honking at the load balancer; nobody dares rate-limit him)

## Why

Denial of service is a real outage class, usually blamed on botnets and traffic floods. Here the flood is one goose, an animal famous for charging anything that gets close. The mitigation is obvious — rate-limit him — but nobody on the team is brave enough to be the one who tries.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

The script asserts the entry is at most 140 characters, ends with `)`, and has exactly three words before the opening parenthesis.

## License

MIT
