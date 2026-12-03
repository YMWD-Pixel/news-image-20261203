# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/YMWD-Pixel/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/YMWD-Pixel/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A program that draws one image summing up the world news of Thursday 3 December 2026 — a newspaper front page. The lead story is the Russian drone strikes that killed at least 24 people across Ukraine and damaged the German embassy in Kyiv, alongside Kim Jong Un heading home after his historic state visit to China, the US Senate sending the second Epstein files bill to Trump, Trump clearing Syria for US military aid, India's vote to expand its parliament, the Supreme Court's split hearing on AR-15 bans, and Mitchell Marsh's second straight T20I hundred for Australia.

## Stories and sources (checked 3 Dec 2026)

- **Ukraine** — Russian drone strikes kill at least 24 across Ukraine on Wednesday; German embassy damaged in central Kyiv, 6 killed at a Kharkiv bus station; interior minister: 24 dead, 90 injured (AFP via Arab News; Reuters).
- **China–North Korea** — Kim heads home after a historic state visit, the first by a North Korean leader since 1982; Xi and Kim agree to deepen ties (AP; Yonhap via Free Malaysia Today).
- **United States** — Senate unanimously passes the second Epstein Files Transparency Act; House passed it 419–4; lets survivors, states and Congress sue over withheld files (AP; USA Today).
- **Syria** — Trump clears Syria to receive US military assistance; determination dated 20 Nov, published in the Federal Register on Wednesday (Reuters; AFP).
- **India** — Lok Sabha votes 363–166 to expand parliament from 543 seats to as many as 850, with a third reserved for women; Rajya Sabha must still pass it (AFP; The Wall Street Journal).
- **United States** — Supreme Court hears 2+ hours of argument over AR-15 bans in Connecticut and Cook County, Illinois; Barrett and Roberts look pivotal; bans in about a dozen states at stake (AP; CNN).
- **Sport** — Mitchell Marsh hits 105 off 58, a second straight T20I hundred; Australia beat England by 33 runs in Canberra; England take the series 3–2 (Reuters; ESPNcricinfo).

## Run it

```sh
python3 draw_image.py && mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`draw_image.py` draws the front page with Pillow (no photos, no network) and writes `entry.png` (1024×1024, deterministic — two runs produce byte-identical output). `main.ts` copies it to `$MAKEFUN_OUTPUT_DIR/entry.png`.

---

Entered on [make.fun](https://make.fun/?ref=fxcrjdqj&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards
