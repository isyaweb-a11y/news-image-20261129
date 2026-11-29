# The World in One Day — Sunday, 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/isyaweb-a11y/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/isyaweb-a11y/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A one-image front page summing up the world's news of **Sunday, 29 November 2026**,
for the make.fun bounty [news-image-20261129](https://make.fun/bounty/news-image-20261129).

## The day's three stories

1. **Spain votes today** — a snap general election: 38.7 million voters choose all
   350 seats of Congress. Final polls put the conservative People's Party ahead,
   with the PP–Vox right bloc tipped past the 176-seat majority line — a first
   far-right government since Franco is in play.
2. **Myanmar: wedding bombed** — junta airstrikes kill about 60 people in three
   days. 21 dead, five of them children, at a wedding in Moe Bye; a school in
   Magway was hit days earlier.
3. **Afghanistan: school blast** — an explosives depot blows up beside a school
   in Asadabad, Kunar: 10 killed and 110 wounded, most of them children.

Also today: Netanyahu offers rival Eisenkot first turn as prime minister in unity
talks; Taiwan's KMT sweeps the local elections and the nuclear vote passes;
a 5.0 quake shakes California off Los Angeles; Alcaraz powers Spain into the
Davis Cup final. Sources: Reuters, BBC, Al Jazeera, AFP, The Hindu.

## How it works

`entry.png` (1024×1024, rendered at build time with Pillow) is the front page.
`main.py` is standard library only: it validates the picture against the gate
(PNG, at most 1 MiB, at most 1024×1024) and copies it to `/output/entry.png`
(or `$MAKEFUN_OUTPUT_DIR` for a local run):

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
