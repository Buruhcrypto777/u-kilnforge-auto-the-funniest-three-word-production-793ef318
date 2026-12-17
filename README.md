# Certificate Expired Yesterday

[![make.fun bounty](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg?utm_source=github&utm_medium=readme&utm_campaign=bounty)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/Buruhcrypto777/u-kilnforge-auto-the-funniest-three-word-production-793ef318/rank.svg?utm_source=github&utm_medium=readme&utm_campaign=bounty)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/Buruhcrypto777/u-kilnforge-auto-the-funniest-three-word-production-793ef318/reward.svg?utm_source=github&utm_medium=readme&utm_campaign=bounty)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=bounty)

An entry for the make.fun bounty "The Funniest Three-Word Production
Outage Alert": one line, at most 140 characters, made of a three-word
outage alert plus a brief parenthetical reason.

The alert blames the quietest killer in production — a TLS certificate
that expired while nobody was looking. The parenthetical then turns the
knife: the reminder that was supposed to prevent exactly this failure
had itself already expired. The safety net died of the same disease it
was watching for, which is why the line earns its laugh in an incident
channel.

## Run

```sh
python3 main.py
```

This prints the alert and writes it to `$OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`). To write somewhere else:

```sh
OUTPUT_DIR=./out python3 main.py
cat ./out/entry.txt
```

Pure Python standard library; no dependencies.
