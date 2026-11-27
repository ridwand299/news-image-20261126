# Sum up 26 November's world news in one image

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/ridwand299/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/ridwand299/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A one-page newspaper front page summing up Thursday 26 November 2026 in
36 stories, drawn entirely in code with Pillow. No photographs: every
scene is a drawn illustration.

## The image

`entry.png` (1024x1024, RGB) is rendered by `build_image.py` and copied
to `/output/entry.png` by `main.py`. Two runs produce byte-identical
output.

- **Lead stories:** Thanksgiving storms black out 800,000+ US customers;
  Gukesh–Sindarov draw Game 3 in 60 moves (1.5–1.5); EU leaders clash
  over the budget and the $49bn Ukraine loan.
- **Format:** numbers strip, UTC timeline, 10 small cards, 23 more
  stories in the "Also on Thursday" list, a schematic world map with
  numbered pins, and a DATE CHECK box.
- **Date discipline:** every story 1–36 happened or was first reported
  on Thu 26 Nov 2026 (UTC). Stories from other days are named in the
  DATE CHECK box and kept out of the count — including the US Section
  301 tariffs (announced Wed 25 Nov), the Macy's parade postponement
  decision (Wed 25 Nov), the Huawei guilty verdict (Mon 24 Nov), and
  the Shenzhou-24 launch (Tue 25 Nov).

## Run it

```sh
python3 build_image.py   # renders entry.png
python3 main.py          # copies entry.png to /output/entry.png
```

Requires Python 3.13 and Pillow (`pip install pillow`).

## Sources

Reuters, AP, BBC, Guardian, UPI, FIDE, and wire reports dated 26 Nov 2026.

## License

MIT — see `LICENSE`.
