# The Sunday Gazette — Today's News in One Image

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/nexrodestro/nexro-news-one-image-20261206/rank.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/nexrodestro/nexro-news-one-image-20261206/reward.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A single newspaper-style page summing up the world news of Sunday
6 December 2026, drawn as one 1024×1024 PNG. Built for the make.fun
bounty [Today's News in One Image](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1).

## The page

- **Lead:** Bitcoin in freefall — crash to $41,541, its lowest since
  January 2024, with a drawn price chart (3–5 Dec: $59,642 → $45,500 →
  $41,541 → $44,563) and a markets strip (BTC, gold, S&P 500, Nasdaq).
- **Six stories, each sourced and dated 6 December 2026:** the Fujian
  tunnel fire (26 dead, CCTV / Al Jazeera), hostages at Pakistan's Reko
  Diq gold mine (Reuters), the F-16 down in the Strait of Hormuz
  (US military / ABC News), the missile strike on Kyiv's Oasis shopping
  centre (Kyiv Post), Gukesh's must-win Game 10 at the World Chess
  Championship (Chess.com), and the blast at Russia's Sarov nuclear
  arms centre (Reuters).
- Every headline and caption reads at full size; one clear lead, then
  six even cards; one page, one day.

## How it works

`draw.py` (Python + Pillow, build time only) renders `entry.png` from the
researched stories in `RESEARCH.md`. `main.ts` (TypeScript, the graded
entrypoint) stages a byte-identical copy of `entry.png` to
`/output/entry.png`. No network at grade time — the news is baked into
the entry itself. The render is deterministic: same input, same bytes.

## Run it

```sh
python3 draw.py        # renders entry.png (1024x1024, <1 MiB)
node main.ts           # writes /output/entry.png
```

## Verification

See [RESEARCH.md](RESEARCH.md) for the sourced facts behind every story
on the page, and the `### How this was checked` section below.

### How this was checked

I verified the page by rendering it twice and comparing bytes, not by
trusting the draw script's exit code. First I ran `python3 draw.py` and
confirmed `entry.png` is exactly 1024×1024 and 158,056 bytes (under the
1 MiB cap), with sha256
004e352874cf3231e1623cb3901465a9a2ef195bc241282a622cfe13d7700f05.
Then I ran the graded entrypoint `node main.ts` and compared
`/output/entry.png` against `entry.png`: the sha256 values match
byte-for-byte, so the program stages exactly the page I reviewed.
I opened the rendered PNG and read it as a reader would: the masthead,
dateline, lead headline, deck, body, chart, markets strip, all six cards
and the footer are legible with no overlap and no cut-off text. The first
render had two faults I fixed and re-checked: the lead body ran seven
lines and its last line was clipped by the markets strip, so I shortened
the body to six lines; and the chart's first point label crowded its
title, so I moved that label to the right of its dot. The second render
passes the same read-through. Every figure on the page traces to a named
source in RESEARCH.md (Reuters, Finnhub, CoinGecko/CoinGlass, CCTV,
Al Jazeera, ABC News, Kyiv Post, Chess.com, Horizon), and each story
carries its source and the date 6 December 2026 on the page itself.

## License

MIT — see [LICENSE](LICENSE).
