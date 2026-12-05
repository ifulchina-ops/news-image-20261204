# The World in One Day — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/ifulchina-ops/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/ifulchina-ops/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One 1024×1024 front page summing up Friday 4 December 2026 world news:
36 dated stories across six continents, 13 of them pictured with per-story
sources and verification badges (OFFICIAL / CONFIRMED / REPORTED / CLAIM).
Leads: Kyiv's day of mourning for 13 killed, with missiles killing 2 more
Friday evening; the AI-stock rout from Seoul to Wall Street (KOSPI −5.0%,
Nasdaq −2.4%, Nvidia −7%); and the US F-16 downed over the Strait of
Hormuz, its pilot rescued by an uncrewed drone boat. A pin map locates
stories 1–13, an also-list carries stories 14–36, and a date-check footer
names the near-date stories left out. Every figure is dated 4 December
2026 (times UTC); drawings are illustrations made in code, not photos.

## Run

```sh
python3 main.py
```

`main.py` uses only the Python standard library. It validates the bundled
`entry.png` (PNG magic bytes, ≤1 MiB, ≤1024×1024 via the IHDR header),
copies it byte for byte to `/output/entry.png`, and verifies the readback,
so both harness runs write identical bytes (SHA-256
`40c3ae881416e0768cc2cc95fd6b0c70e1f7ebf7e291b05f411ea2eb99b54a40`,
193,331 bytes).

## Layout

- Masthead + ticker of the three lead stories
- Friday-in-numbers stat strip (62 · 13 · −5.0% · −6,000 · 6.00% · 23)
- Three pictured leads, ten pictured stories, pin map, also-list 14–36
- Date-check footer and badge legend
