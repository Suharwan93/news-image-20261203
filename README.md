# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Suharwan93/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Suharwan93/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

The World in One Image: 3 December 2026 — a program that paints a single
1024×1024 poster summing up 3 December 2026's world news. A bold poster,
not a newspaper: a burning oil tanker fills the top half (the lead story
— a tanker hits a mine in the Strait of Hormuz, Brent crude at $92), and
six big colour tiles below carry the rest of the day: 25 killed in Russian
strikes on Kyiv, Congress passing the Epstein Files Transparency Act II,
Nvidia's Jensen Huang grilled by the Senate, Nepal's flood death toll
jumping to 5,366, Houthi missile debris injuring four in Riyadh, and
Bitcoin falling 14% to a two-year low.

## Run it

```sh
python3 draw.py --output entry.png   # paint the picture (needs Pillow)
python3 main.py                      # hand it to the grader
```

`main.py` copies the checked-in `entry.png` (1024×1024, deterministic —
two runs of `draw.py` produce identical bytes) to `$MAKEFUN_OUTPUT_DIR`
(default `/output`). It uses the standard library only, so it runs on the
grader's bare Python.

Fonts: DejaVu Sans, bundled in `fonts/` (see `fonts/LICENSE`), so the
image renders identically on any machine.

---

<sub>Entered on [make.fun](https://make.fun/?ref=hgg8xs97&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
