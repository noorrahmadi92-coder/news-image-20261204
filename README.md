[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/noorrahmadi92-coder/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/noorrahmadi92-coder/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

# The World in One Page — Friday, 4 December 2026

An entry for the [make.fun bounty "Sum up 4 December's world news in one image"](https://make.fun/bounty/news-image-20261204): one 1024×1024 image summing up the world's news of Friday 4 December 2026.

## What is on the page

32 unique stories across 10 real regions — 3 hero cards (the US jobs report, the Reserve Bank of India's surprise 50 bp hike, the UN alarm over Gaza's floods), 10 grid cards, and 19 more stories in ALSO ON. A compact regional map panel ("WHERE THE NEWS IS") anchors the grid's third row, keying each region to its story count. Every story happened, or was first reported, on 4 December 2026 (UTC). Market figures are labelled closes — Asia's 4 December closes and Thursday 3 December closes for Europe and the US (their markets had not closed at build time) — plus timed snapshots for gold, Brent and Bitcoin, never presented as closes. Each story carries a confidence tag — OFFICIAL, CONFIRMED, REPORTED or CLAIM — explained in the HOW SURE legend, and the compact DATE CHECK footer line names the big stories left out because they happened on other days.

## How it is built

`draw.py` (Python 3 + Pillow, DejaVu fonts) renders `entry.png` deterministically from the verified round-2 research spec. `main.ts` (Node 22) only copies the committed `entry.png` to `MAKEFUN_OUTPUT_DIR` — it draws nothing and reads nothing else, so the grader runs it twice and gets identical bytes.

```sh
python3 draw.py        # renders entry.png (1024x1024, deterministic)
MAKEFUN_OUTPUT_DIR=out node main.ts   # copies entry.png to out/entry.png
```

## Referral

Built with [make.fun](https://make.fun/r/ch0mnr4w) — referral code `ch0mnr4w`.

## License

MIT — see [LICENSE](LICENSE).
