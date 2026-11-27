# news-26-b191-numbers — The World in One Day: Thursday 26 November 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![make.fun rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b191-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![make.fun reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b191-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

A newspaper front page summing up Thursday 26 November 2026 in one
1024x1024 image: a giant serif date title, a strip of six big numbers,
a region bar with counts, a "THE DAY IN UTC" strip, three equal hero
columns, ten illustrated cards, a dotted tan world map with numbered
pins, 25 more stories in ALSO TODAY, a red-bordered DATE CHECK box of
stories deliberately left out, and a HOW SURE legend.

## Heroes (Trio B) — verified 26 November 2026

1. **100th Macy's Thanksgiving Parade put off by storm** — delayed by
   high winds for the first time ever; restaged Saturday 28 Nov, 08:30 ET.
   Sources: Reuters, CNN. The 60 mph gusts and the 10:00 NYC high wind
   warning are in the numbers strip above the heroes.
2. **IRGC claims two tankers hit mines in the Strait** — a 2M-barrel
   supertanker among them. Claim unverified.
3. **Gukesh holds Sindarov in a 60-move draw** — Rio de Janeiro
   Variation of the Berlin; the world title match stays level 1.5-1.5.

38 stories in total (3 heroes + 10 cards + 25 ALSO), across 7 regions.
Every card carries its source and a C / R / CL confidence letter.

## DATE CHECK — left out on purpose (not 26 Nov news)

Shenzhou-24 launch (25 Nov) · Cairo tanker fire, 31 killed (25 Nov) ·
Cartagena hostages freed (25 Nov) · Trump-Putin-Xi summit, Shenzhen
(19 Nov) · UNRWA worker killed, Jabalia (23 Nov) · Belgium general
strike (23 Nov) · UK energy cap +26% (25 Nov).

## Files

- `entry.png` — the rendered front page (1024x1024, under 1 MiB).
- `gen.py` — the PIL renderer (build time only, committed for provenance).
  It asserts its own layout: giant date title, six-number strip, art on
  every card, tan dotted map, red DATE CHECK box, HOW SURE legend, no
  truncated text, and no banned stale-story phrasing.
- `main.py` — stdlib-only entry point: copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` with mode 0644.

## Reproduce

```sh
python3 gen.py            # renders entry.png (deterministic)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see `LICENSE` (SPDX-License-Identifier: MIT).
