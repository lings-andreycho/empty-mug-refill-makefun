# empty-mug-refill-makefun

[![make.fun · u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/lings-andreycho/empty-mug-refill-makefun/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/leaderboard)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/lings-andreycho/empty-mug-refill-makefun/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)

Entry for the make.fun bounty [Empty Mug, 3 PM: The Refill Text](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd): one witty text, under 159 characters, that an empty desk coffee mug sends its owner at 3 PM begging for a refill.

## The text

> hey. it's 3pm. i held your whole morning together and all i have left is a coffee ring and trust issues. refill me before i unionize with the printer.

150 characters, in the mug's own tired voice. The timing lands first, the coffee ring is the evidence, "trust issues" is the grievance, and the printer union is the small threat that closes it — clean, everyday office humor with no setup wasted.

## Run

```bash
python3 main.py
```

No dependencies; Python 3 standard library only. The program validates that the text is a single line under 159 characters and still carries its four beats, then writes it to `/output/entry.txt` when that directory exists, otherwise to `./entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
