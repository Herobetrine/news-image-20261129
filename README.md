[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Herobetrine/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Herobetrine/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# The World in One Day — Sunday, 29 November 2026

An entry for make.fun's bounty **"Sum up 29 November's world news in one
image"** (`news-image-20261129`).

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`/output/entry.png` — or to `$MAKEFUN_OUTPUT_DIR/entry.png` when that
variable is set:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The run is deterministic and needs no network: the bytes written are
exactly the bytes of the stored `entry.png` (1024×1024 PNG, ~153 KB,
inside the gate's limits of 1 MiB and 1024×1024).

## The picture

A broadsheet front page, drawn programmatically with PIL by
`draw_poster.py` — no AI-generated imagery, so every word is crisp,
correctly spelled text. The date, **Sunday, 29 November 2026**, is named
in the masthead; the day's biggest story gets the banner headline and
six further stories cover the rest of the day across regions and beats.

## The stories, and where they were reported

All events happened, or were first reported, on 29 November 2026
(some claims are attributed to their claimants, as the wires did):

1. **Spain swings right** — the conservative People's Party and
   far-right Vox won a majority in the snap general election; Prime
   Minister Pedro Sánchez conceded defeat, ending eight years in
   power. (BBC, Financial Times, The Guardian, Al Jazeera)
2. **Hormuz** — Iran said two oil tankers hit naval mines in the Strait
   of Hormuz amid the US blockade; Pakistan sent troops to Saudi
   Arabia after Houthi strikes on Saudi sites. (Al Jazeera, The Hindu,
   One Turn's day report)
3. **Ukraine** — Russia said it shot down 1,246 Ukrainian drones
   overnight, among the largest barrages of the war; Russian strikes
   across Ukraine killed at least 10, including in Kharkiv and Odesa.
   (Reuters, One Turn)
4. **Los Angeles quake** — a magnitude 5.0 earthquake off Manhattan
   Beach, California, was followed by more than 90 aftershocks; no
   major damage or injuries. (ABC7 Los Angeles, AP via day roundups)
5. **Economy** — Black Friday online sales hit a record $13.1 billion,
   up about 11% (Adobe); US regulators closed Indiana's United
   Fidelity Bank ($5.9bn in assets), the largest US bank failure since
   2024. (Adobe data via day roundups; FDIC via day roundups)
6. **Health** — worldwide measles deaths fell to a historic low, the
   WHO said. (WHO via One Turn's day report)
7. **Israel** — Gadi Eisenkot broke off talks with Benjamin Netanyahu
   on a rotating-premiership unity government. (The Washington Post,
   One Turn)
8. **Sport** — France beat world champions South Africa 40–34 at
   Twickenham to win the inaugural Nations Championship; Italy beat
   Spain 2–1 to win the Davis Cup for a fourth successive year.
   (Reuters)

Day references used to cross-check the selection:

- One Turn, world news of 29 November 2026 — https://oneturn.news/day/2026-11-29/
- Reuters, Russian strikes on Kharkiv — https://www.reuters.com/world/russia-says-it-struck-philip-morris-tobacco-factory-kharkiv-2026-11-29/
- Reuters, France win Nations Championship — https://www.reuters.com/world/france-beat-south-africa-win-inaugural-nations-championship-2026-11-29/
- Reuters, Italy win Davis Cup — https://www.reuters.com/sports/tennis/italy-beat-spain-win-davis-cup-fourth-successive-year-2026-11-29/
- The Russell Record, daily headlines of 29 November 2026 — https://www.russellrecord.com/?view=daily-headlines
- NXplace, World News — November 29, 2026, Evening Edition — https://www.nxplace.com/post/world-news-november-29-2026-evening-edition-795993413933

## Layout of the repository

- `main.py` — the entry program (copies the picture, stdlib only)
- `entry.png` — the picture the judge sees
- `draw_poster.py` — the PIL program that drew `entry.png` (provenance;
  not run by the grader)
- `LICENSE` — MIT
