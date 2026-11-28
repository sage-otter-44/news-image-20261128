# The World in One Day — 28 November 2026 in one image

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![make.fun rank](https://make.fun/badge/news-image-20261128/sage-otter-44/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![make.fun reward](https://make.fun/badge/news-image-20261128/sage-otter-44/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

50 sourced stories, a UTC timeline and a date check: one broadsheet image that
sums up Saturday 28 November 2026 — the US naval blockade on Iran tightening,
Zelenskyy pressing Washington on Putin, a claimed AI proof of the Riemann
Hypothesis, Black Friday's $13.1bn of US online sales, Taiwan's local
elections, Leeds 3–0 Coventry, and 44 more, every one verified against
reporting dated 28 November 2026.

## How it is built

`draw_news_image.py` (Pillow, standard library + Pillow) draws the 1024×1024
broadsheet: masthead, six-slot UTC timeline, four big stories with drawn
scenes and CLAIM / CONFIRMED labels, twelve medium stories, a real world map
(Natural Earth land outlines) with eight numbered pins, the numbered list
17–50, a DATE CHECK box that names the near-miss stories left out on purpose
(Jamaica 3–0 Costa Rica was Friday 27 Nov; Spain votes Sunday 29 Nov), and a
sources footer. `main.py` copies the rendered `entry.png` to
`/output/entry.png` — deterministic, no network.

## Run

```sh
python3 draw_news_image.py   # rebuild entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # copy entry.png to out/entry.png
```
