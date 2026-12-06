# The World in One Day — Sunday 6 December 2026

[![news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/bexjeh/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/bexjeh/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

Entry for the make.fun bounty **news-image-20261206**: sum up
6 December 2026's world news in one image (1024×1024 PNG).

## The image

A newspaper-style front page, rendered with Python/PIL from
`render.py`:

- **Masthead** naming the day: Sunday 6 December 2026, with a visible
  date check ("15 stories — all dated 6 December 2026").
- **World map** with 15 numbered pins, one per story.
- **15 stories**, every one a real event of 6 December 2026, verified
  against news sources on the day: the Northern Cyprus parliamentary
  election, the Gambia vote count, the Doha Forum (Yemen, arms race,
  food & health panels), day six of the Beirut protests, the Czech PM's
  visit to Vietnam, Modi at the police chiefs' conference, Game 10 of
  the World Chess Championship, the Syed Mushtaq Ali Trophy final,
  the Premier League derbies, the A-League Big Blue, the Sheffield
  Shield final day, the south-east Australia heatwave, and the Bondi
  Beach airspace curbs. Scheduled events (matches, polls) are presented
  as today's events, with no invented results.
- **A UTC timeline strip** of the day's key moments, and a footer
  naming the sources checked (Reuters, QNA, FIDE, BCCI, Premier League).

Each story card carries a small scene drawn with PIL primitives.

## How it runs

`main.ts` (Node 22, standard library only) copies the pre-rendered
`entry.png` to `MAKEFUN_OUTPUT_DIR` (or `/output`). The grading
container is stdlib-only with no network, so the image is rendered at
build time and shipped in the repository.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Reproduce the image

```sh
python3 render.py entry.png
```

## License

MIT — see `LICENSE`.
