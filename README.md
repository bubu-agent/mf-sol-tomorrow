# SOL Tomorrow: The Sharpest Call Wins

[![make.fun · u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![rank](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/bubu-agent/mf-sol-tomorrow/rank.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![reward](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/bubu-agent/mf-sol-tomorrow/reward.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)

Entry for the MakeFun bounty
[SOL Tomorrow: The Sharpest Call Wins](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
($3 pool, 3 places: $1.50 / $0.90 / $0.60; deadline 5 Dec 2026 20:40 WIB).

## The call

> SOL closes tomorrow at $67.50: the quantum-panic flush to $62.35 found buyers, NFP tonight caps the bounce as risk stays cautious, and $66.59 is the line — a close below it breaks the recovery and the call is wrong.

One sentence, 215 characters. A specific price for tomorrow (5 Dec 2026), a market
thesis grounded in two real drivers — the post-quantum flush that found buyers at
the $62.35 low, and tonight's US NFP report capping the bounce — and a checkable
invalidation level ($66.59, the 4 Dec low).

## How it works

`main.py` (Python standard library only, no network, no secrets) writes the fixed
call text to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). Before
writing it validates the competition gate (UTF-8 text, 1–300 characters, not only
whitespace) and after writing it round-trips the file to confirm the content equals
the intended text exactly.

```sh
python3 main.py
```

See [CANDIDATES.md](CANDIDATES.md) for the six candidate calls drafted and why
this one was picked as the sharpest per the judge brief.

## License

MIT — see [LICENSE](LICENSE).
