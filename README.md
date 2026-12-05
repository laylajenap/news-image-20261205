[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/laylajenap/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/laylajenap/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# The World Today — Saturday, 5 December 2026

A newspaper front page image summing up the world news of Saturday
5 December 2026 in a single 1024x1024 image.

Lead story: a mystery plane drops leaflets over Havana, Cuba denounces
a "flagrant" airspace violation. Below, five brief headlines from around
the world: Bitcoin slides below $50,000; a grenade blast wounds three
soldiers in Lebanon; India's RBI lifts its rate to 6%; a fire kills five
at Russia's Sarov nuclear centre; Gukesh holds Sindarov to a draw in
Game 9 of the World Chess Championship.

Everything in the image is drawn by code — no downloaded pictures.

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Writes `out/entry.png` (1024x1024, ≤1 MiB). Fully deterministic:
running it twice produces byte-identical output.

## Build note

Design for this edition was reviewed by gpt-6.1-sol (Sol) via Xingchi:
claude-opus-5-5 (Opus) is still returning 403 "API Key grup dihapus"
since 2 December, so the heavy design/review step fell back to Sol once,
as instructed. All files were written fresh in the build session for
make.fun competition `news-image-20261205` ($100 prize pool, deadline
7 December 2026 07:00 WIB).

## Competition

make.fun [`news-image-20261205`](https://make.fun/bounty/news-image-20261205) — "Sum up 5 December's world news in one image". Free entry, $100 pot, deadline 7 December 2026 00:00 UTC.

Writes `out/entry.png` (1024x1024 PNG, deterministic: two runs produce
identical bytes). Python 3 standard library only, no network.
