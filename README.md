# World in One Page — 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/c/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/funtoons/news-image-20261205-world/rank.svg)](https://make.fun/c/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/funtoons/news-image-20261205-world/reward.svg)](https://make.fun/c/news-image-20261205)

A Python standard-library-only program that draws a one-page newspaper
summarising world news for Saturday 5 December 2026 — 45 stories across
11 regions and 20 fields — into a deterministic 1024x1024 `entry.png`.
No Pillow, no network, no external fonts or assets; the PNG encoder and
bitmap type are implemented in `main.py` with `struct` and `zlib`.

Each card carries an honest date label: 5 DEC for stories first reported
on Saturday morning in Asia-Pacific or the European early hours, and
4 DEC for Friday stories (including Americas evening) reaching Saturday
morning papers.

## Run locally

```sh
MAKEFUN_OUTPUT_DIR=/tmp/news-out python3 -P -s main.py
# writes /tmp/news-out/entry.png
```

Competition: https://make.fun/c/news-image-20261205
