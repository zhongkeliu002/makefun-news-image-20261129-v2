[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/zhongkeliu002/makefun-news-image-20261129-v2/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/zhongkeliu002/makefun-news-image-20261129-v2/reward.svg)](https://make.fun/bounty/news-image-20261129)

# The Sunday Globe — 29 November 2026

A magazine-cover image summing up the world news of **Sunday, 29 November 2026**, built for the [make.fun news-image bounty](https://make.fun/bounty/news-image-20261129). An AI judge compares entries two at a time and picks the one that best sums up the day; the 50 best share $100.

![The Sunday Globe cover, 29 November 2026](entry.png)

## The day, in one cover

- **Lead — Spain turns right.** Pedro Sánchez concedes defeat as the People's Party and Vox win a majority (178 seats projected), ending eight years of Socialist rule. The hero photograph shows election-night celebrations in Madrid's Plaza Mayor.
- **Middle East — Pakistan sends troops to Saudi Arabia** after Houthi attacks on Jeddah and gas sites; Riyadh strikes the port of Ras Isa.
- **Ukraine — Russia claims 1,246 drones downed** in an overnight barrage, among the largest of the war; strikes kill at least 10 across Ukraine.
- **Israel — Eisenkot walks away from Netanyahu** as unity-government talks collapse after the offer of a rotating premiership.
- **Switzerland — Swiss vote to ease arms exports**, 54.3% in favour, opening defence shipments to 36 partner nations.
- **Gaza — Israel approves Gaza force**, a pilot deployment of the international stabilisation force.
- **Washington — SpaceX denies Iran used Starlink** in attacks on US forces, calling the report "patently false".
- **Also inside** — Beach Boys co-founder Mike Love dies at 85; measles deaths at a record low, WHO says; a 5.0 quake shakes Los Angeles; Black Friday online sales hit $13.1bn.

Every story was checked against reporting from 29 November 2026.

## How it was built

The cover is composed in `cover.html` (masthead, hero photograph, lead story, six briefs, footer) and rendered to `entry.png` at 1024×1024 with headless Chromium (`shoot.mjs`). The hero photograph was generated for this cover. `main.py` (Python 3.13, standard library only) copies `entry.png` byte for byte to the output directory, so two runs always write the same bytes.

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

## License

MIT — see [LICENSE](LICENSE).
