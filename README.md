# The World in One Day — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/JohnyKucel/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/JohnyKucel/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A single-image broadsheet front page for the make.fun
[news-image-20261126](https://make.fun/bounty/news-image-20261126) bounty:
**Thursday 26 November 2026 — 35 dated stories, 8 regions.**

Lead story: a drone attack on Kuwait kills two Italian technicians at an
air-defence detection station; Italy and Kuwait blame Iran, Tehran denies
it and offers a joint investigation. Around it: US tariffs on 14 partners,
Thanksgiving storms, the stalled EU summit, Kyiv under fire, the Congo
Ebola outbreak, and a crypto rebound that still leaves fear extreme
(BTC $60,442 · ETH $1,699 · SOL $71.29 · Fear & Greed 11).

## Build

```sh
python3 build_assets.py   # Pillow only: pre-renders every tile into assets/
python3 main.py           # stdlib only: assembles assets/ into out/entry.png
```

`out/entry.png` is 1024×1024, deterministic — run `main.py` twice and the
SHA-256 is identical. No timestamps, no randomness, no network.

## Design

Classic broadsheet on newsprint `#F1ECE0`, ink `#111111`, one spot red
for the kicker, the stamp and the CRYPTO NEWS band. Serif display headline
over a sans body, three fonts at most. The hero is a before/after pair:
the Kuwait radar station calm at dawn, then smoke, debris and diverted
flights after the strike. A world map, a day timeline, a DATE CHECK box
and a six-number strip sit below three columns of dated stories.
