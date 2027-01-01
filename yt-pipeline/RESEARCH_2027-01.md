# Outlier + Thumbnail/CTR Research — 2027-01-01

Method: scraped YouTube search + competitor /videos pages directly (tools/ytscrape.py; Invidious was down; no vidIQ).
Outlier score = views ÷ channel's recent median views. Window ≈ last 30–60 days.

## 1. Top outliers per niche

### p02 — Voces de Hollywood ("Cuando a las leyendas les preguntaron por X")
| Video | Channel | Views | Score |
|---|---|---|---|
| When Martial Arts Legends Were Asked About Jason Statham | JudgedByLegends | 785K / 5d | 327x |
| Why Martial Arts Legends Still Can't Explain Jet Li | JudgedByLegends | 582K / 3d | 242x |
| Steven Seagal (legends) | DiamondTimes | 497K | 151x |
| Bruce Lee (legends) | JudgedByLegends | 344K | 143x |
| James Garner (legends) | DiamondTimes | 383K | 116x |
| Tom Hardy | Fame&Fall / TheBlehBlehBlehs | 155K (70x) / 978K in 4d (48x) | |
| Charles Bronson | DiamondTimes / TheBleh / Legado Oculto (ES) | 205K (62x) / ~3.0M / 461K | |
| Hollywood Legends React To Clint Eastwood's Death | LifeGuy | 893K / 9d | 28x |
| Lee Van Cleef | TheBlehBlehBlehs | 448K / 5d | 22x |
| Gary Oldman | Revered | 1.2M | 22x |

News (verified via ABC/AP/Fox/ITV/Al Jazeera): **Clint Eastwood died 22 Dec 2026 (96)**; **Sir Michael Caine died 1 Dec 2026 (93)**. Both already covered as subjects (p02v21, p02v35) → a *tribute/reaction* angle is the fresh play.

### p03 — Caricaturas Olvidadas (retro TV cartoons)
| Video | Channel | Views | Score |
|---|---|---|---|
| ¿Por qué ODIAMOS a Lisa pero AMAMOS a Anais? | LearnTheLore Español | 1.3M | 684x |
| Cuando el personaje callado por fin explota | LearnTheLore Español | 659K | 347x |
| Home Alone 2: 15 facts | BackBefore | — | 47x |
| Lost in Space (1965) 15 Weird Facts | BackBefore | 1 day | 15x |
| 10 Forgotten Adult Superhero Cartoons 60s–70s | Box-Officce Toons | — | 9.8x |
| WORST 80s Cartoon Copycats | ToonGuy | 300K | 9.7x |
| Speed Racer (1967) 9 Weird Facts | Box-Officce Toons | — | 7.7x |
| 10 Short-Lived 1989 Cartoons | RetroSecretsVault | 39K | 6.1x |
| The Death of Rankin/Bass | ChannelSerfer | 139K | — |

### p04 — Classic/PD cartoons (Fleischer, Looney Tunes, golden age)
| Video | Channel | Views | Score |
|---|---|---|---|
| The 'Banned' Popeye Cartoon That Aired Uncut | Ink and Anchor | 52K | 45x |
| Hanna-Barbera Cartoons That Were Basically Rip-Offs | ToonAttic | 82K | 40x |
| WORST Rip-Offs of Classic Superhero Cartoons | ToonAttic | — | 18x |
| Bugs Bunny (1940): 10 WILD FACTS | ToonAttic | — | 17x |
| Jack Mercer / Bluto or Brutus | Ink and Anchor | — | 11x |
| Peace on Earth (1939): Nobel Prize Myth | Anthony's Animation Talk | 184K | — |
| 50 Works Entering the Public Domain in 2027 | Genre Books | 202K | — |
| All 22 Disney Cartoons Entering PD in 2027 | West of Neverland | 70K | — |
| Rudolph (1964) forgotten ending | Vintage Vault | 374K | — |

## 2. Topic queues
See `topic_queue.json` (10 per channel, each with evidence + footage note; none repeat p02v2–v42 / p03v3–v42 / p04v3–v42).

## 3. Why our CTR is low (winners vs ours, incl. 168×94 mobile test)
1. **Dark, muddy frames.** Ours use grainy trailer/VHS/B&W frames with no level correction; at mobile size they turn into brown/grey mush. Winners are high-key, bright, saturated, sharp.
2. **Wrong story in p02.** Winners show *other legends* (left/right) reacting, with the subject in a big green-framed inset in the middle → the thumbnail *is* the title's premise. Ours show the subject on both sides + tiny inset → no "legends" story.
3. **Text repeats the title / statements instead of doubt.** Ours put the NAME at the top (already in the title) and a statement ("NADIE LO QUERÍA"). Winners use a 2-line doubt question ("COULD HE REALLY FIGHT?", "HOW GOOD WAS HE REALLY?") with one yellow keyword.
4. **Clutter (p03/p04).** 5–6 elements (year + labels + inset + arrow + circle + stacked words, or a "15 DATOS" panel eating 40% of the frame). Winners: one idea, ≤3–4 words, ≤1 pointer.
5. **Faces too small.** Winners' faces fill ≥60% of panel height; ours often ~30%.
6. **No colour identity in p04.** Winners put B&W characters on saturated red/yellow/blue backgrounds (colour pop). Ours are grey on grey.

## 4. New thumbnail rules (implemented in `tools/thumb2.py`)
- Real frames only (never AI). Auto-clean every frame: strip letterbox, autocontrast, gamma-lift to bright key, saturation ×1.25, Lanczos upscale, unsharp.
- Text: Anton, white + ONE yellow keyword, heavy black stroke + soft shadow; max ~4 words; never repeat the title/name.
- One focal idea; max one arrow OR circle (+ optional small year badge).
- **p02 `legends`**: two OTHER stars (bright close-ups) L/R, white divider, subject in big green inset (300×330) top-centre, 2-line question bottom ("¿QUÉ TAN / BUENO ERA?", "¿ACTOR O SOLO / MÚSCULOS?", "¿PODÍA PELEAR?", "¿LO ODIABAN?").
- **p03 `hero`**: full-bleed bright frame + quote-style question + red arrow to the odd detail; or **`triptych`**: 3 panels, one black word each on a white band, last word red ("NADIE / LOS / QUERÍA").
- **p04 `cards`**: 1–2 frames as white-bordered tilted cards on saturated ray background (red/blue), 2–3 word hook, optional year badge.
- Always check the auto-generated `_mobile.png` (168×94): text must read, face must be recognisable.

Usage: `python3 tools/thumb2.py cfg.json out.jpg` — example configs in `thumbs/C_examples/*.json`.

## 5. New C thumbnails made
p02v41, p02v42, p03v41, p03v42, p04v41, p04v42 → `$W/<proj>/thumb/v03_thumbnail_C.jpg` (copies in `thumbs/C_examples/`).
