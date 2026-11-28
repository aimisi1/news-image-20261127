# The World in One Day — 27 November 2026

Entry for the make.fun bounty **news-image-20261127**:
"Sum up 27 November's world news in one image."

## What it is

A dense newspaper front page for Friday 27 November 2026: one lead story
(the EU summit ending with no deal on the budget or the Ukraine loan),
four more major stories, and 45 further stories from every region —
50 stories in all, each from 27 November 2026.

## How it is built

`draw_front.py` (Pillow) draws the 1024x1024 front page and writes
`entry.png`. `main.py` is the entrypoint: it copies `entry.png` to
`/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`) and verifies
the copy is a complete PNG of the same size. Standard
library only, no network, deterministic — two runs write identical bytes.

## Owner

- make.fun: [@aimisi1](https://make.fun/u/aimisi1)
- GitHub: [aimisi1](https://github.com/aimisi1)
- License: MIT (see LICENSE)
