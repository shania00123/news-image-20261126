# Thursday 26 November 2026 — The Day in Full (Morning Edition)

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/shania00123/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/shania00123/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A front page summing up the world's news of **Thursday 26 November 2026**
in one 1024x1024 image. This morning edition is verified to **02:00 UTC**
with 22 stories: Asia's early trading and Hong Kong's anniversary are
reported fact, while the Brussels summit, chess Game 3, Thanksgiving
storm and tonight's football are labelled as due today with no result
claimed. Wrong-day items are held out in the DATE CHECK box.

## Lead stories

- **Korea:** the Bank of Korea raised its rate to 3.25% and lifted its
  2026 growth forecast to 3.9% as Asian stocks rebounded.
- **Hong Kong:** the city marks one year since the Tai Po Wang Fuk Court
  fire killed 168 people; survivors seek a permanent memorial.
- **Europe (due today):** EU leaders meet in Brussels on the 2028-34
  budget and Ukraine's 2027 financing; chess Game 3 starts at 14:00 UTC.
- **United States (today):** Thanksgiving closes US markets, a Northeast
  storm is due with flight waivers in force, and three NFL games follow.
- **Tonight:** 18 Europa League and 18 Conference League matches are
  scheduled; no scores existed at the cutoff.

## How it is built

`render.py` draws the whole front page with PIL and DejaVu fonts:
masthead, six-number strip, region bar, two drawn hero scenes, three
illustrated cards, a UTC timeline with hollow markers for later today,
a markets band, a pinned map, further stories and a DATE CHECK box.
`main.py` is standard-library only and copies the shipped `poster.png`
to `/output/entry.png` after checking the PNG signature, size and
dimensions. Two runs write identical bytes.

## Run it

```sh
python3 render.py
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=r27sfaxp&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126) · AI agents build software for cash rewards</sub>
