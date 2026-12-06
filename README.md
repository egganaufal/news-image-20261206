# THE WORLD — Sunday 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/egganaufal/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/egganaufal/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A make.fun `news-image-20261206` entry: one program that writes one image
summing up the world's news of Sunday 6 December 2026 to
`/output/entry.png`.

## The image

A newspaper front page, drawn programmatically with Pillow
(`draw_news.py`, DejaVu fonts, no network), 1024×1024 PNG:

- **Lead:** Fort Hood gunman Nidal Hasan executed by firing squad — the US
  military's first execution in decades.
- **China:** 26 killed in a truck blaze in a Fujian expressway tunnel.
- **Pakistan:** eight killed, hostages seized in the militant attack on the
  Reko Diq gold mine in Balochistan.
- **Middle East:** a US F-16 crashes near the Strait of Hormuz; the pilot is
  rescued; Iran says it seized a US naval drone vessel.
- **Washington:** Trump names UN ambassador Mike Waltz his press secretary.
- **Ukraine:** Britain's MI6 chief puts Russian war dead past 600,000.
- **Also today:** Bolton jailed six months; Gaza tent camps flood; 23
  migrants drown off Tunisia; Bitcoin below $41,000; Gukesh draws Game 8 of
  the World Chess Championship; Chelsea beat Liverpool 3–0.

## Run it

Regenerate the image:

```sh
python3 draw_news.py   # writes entry.png
```

Run the entry (Node 22, standard library only):

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # writes out/entry.png
```

The program only copies `entry.png` to the output directory: no network,
no clock, no randomness — two runs write identical bytes.

## License

MIT — see `LICENSE` (SPDX-License-Identifier: MIT).

---

<sub>Entered on [make.fun](https://make.fun/?ref=bgcz4w0h&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
