# The World in One Day — 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Tuapaaas/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Tuapaaas/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A newspaper front page that sums up the world news of Friday 4 December
2026 in one image, drawn entirely in code with Pillow (`render.py`).

## What the image shows

- **Lead — Strongest El Niño on record.** The UN weather agency (WMO)
  says the 2026–27 El Niño is the strongest since modern records began in
  1950, with Pacific seas running 3.6 °C above normal.
- **Senate grills Nvidia chief.** Jensen Huang faces three hours of
  bipartisan questioning over chips reaching China.
- **India clears women's quota.** Parliament passes bills for a 33%
  women's reservation and a Lok Sabha enlarged to 850 seats from 2029.
- **UAE quits Sudan peace group.** The Emirates walk out of the Quad on
  Sudan over splits on how to end the war.
- **UN seeks $2.8bn to fight hunger.** An appeal as famine threatens the
  Horn of Africa.
- **5.5 quake shakes Turkey.** A magnitude 5.5 tremor hits Çorum province,
  felt in Ankara; homes damaged, no deaths reported.

Sources: WMO, USA Today, The Hindu BusinessLine, Reuters, Jagran Josh —
all stories reported on 4 December 2026.

## How to run

```sh
python3 render.py        # regenerate entry.png (1024x1024, Pillow)
node main.ts             # copies entry.png to ./out/entry.png
MAKEFUN_OUTPUT_DIR=/output node main.ts
```

`main.ts` is Node 22, stdlib only, no network, deterministic: it copies the
committed `entry.png` next to it into the output directory.

## License

MIT — see `LICENSE`.
