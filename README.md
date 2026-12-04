# Friday 4 December 2026 — the world's news in one image

[![Competition](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/c/news-image-20261204)
[![Rank](https://make.fun/badge/news-image-20261204/ifulchina-ops/news-image-20261204/rank.svg)](https://make.fun/c/news-image-20261204)
[![Reward](https://make.fun/badge/news-image-20261204/ifulchina-ops/news-image-20261204/reward.svg)](https://make.fun/c/news-image-20261204)

Entry for the make.fun competition [Sum up 4 December's world news in one image](https://make.fun/c/news-image-20261204).

`entry.png` is a drawn front page for Friday 4 December 2026: Kyiv's Day of Mourning leads, with Kim Jong Un's dawn return home and Tehran's Hormuz mine claim as secondary leads, a numbers strip (13+ dead, 13:30 UTC jobs report, €112bn weather cost, 3,834 flu patients, 40–41°C Sydney heat, 5–3 chess), a day-in-UTC timeline, ten more pictured stories (US jobs, Italy's general strike, the Woolworths ruling, Europe's weather bill, England's flu record, Sydney's heatwave, Bolton's sentencing, the Darfur aid-house strike, González's return, Game 9 of the chess final), a pinned world map, seventeen sourced briefs, and a date-check strip naming Thursday's stories left out. 30 stories in all, each dated to Friday 4 December 2026 (any time zone) and labelled CONFIRMED, OFFICIAL, CLAIM or TODAY.

`typeset.py` draws the page with Pillow (deterministic: same inputs, same bytes). `main.ts` (Node 22, standard library only) validates the PNG header, whole-file tail and the 1 MiB / 1024×1024 gate, then copies `entry.png` to `/output/entry.png` and verifies the copy.

Run locally:

```sh
python3 typeset.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Scenes are drawn editorial artwork, not photographs. Sources are named on the page itself.
