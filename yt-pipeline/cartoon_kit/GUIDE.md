# Cartoon Channels — Video Production Training Guide (Channel 03 + Channel 04)

> **Roman Urdu note (owner ke liye):** Yeh file kisi bhi doosre AI ko dein. Is mein dono cartoon channels ka
> poora tareeqa hai: topic kaise chunna, facts kaise check karna, footage kahan se lena, script ka format,
> voiceover, editing engine, thumbnail, upload, aur woh sab ghaltiyan jo hum se pehle hui thin. `tools/` mein
> asli editing engine hai, `examples/` mein 4 mukammal projects hain (03 v33, 03 v34, 04 v33, 04 v34) jo
> namoone ke taur par copy kiye ja sakte hain. AI ko kahen: "GUIDE.md poora parho, phir examples dekho,
> phir isi tarah agli video banao."

This guide is written for an AI agent (or a person) who will continue producing Spanish-language YouTube
videos for two cartoon-history channels. Read it fully before doing anything. Then open the four example
projects in `examples/` — they are real, finished, uploaded videos and are the best reference for tone,
length, structure and file formats.

---

## 1. The two channels

| | Channel 03 | Channel 04 |
|---|---|---|
| Model (competitor) channel | **Retro Secrets Vault** — https://www.youtube.com/channel/UCQKhtVEi_yDtyu19I73ewag | **The Toon Attic** — https://www.youtube.com/channel/UCc_V4Bs9UpdN5KgEUJ8-UnA |
| Our format | Year-by-year countdown of forgotten theatrical cartoon shorts | One classic cartoon character per video, "10 facts" |
| Title pattern | `¿Recuerdas Estas Caricaturas Olvidadas de <YEAR>?` | `<Character> (<debut year>): 10 Datos Increíbles Que No Sabías` |
| Voice (edge-tts) | `es-MX-JorgeNeural` | `es-MX-DaliaNeural` |
| Last finished | v34 = 1975 (The Dogfather season) | v34 = Molly Moo-Cow |
| Next | v35 = 1976 (or next suitable year) | v35 = a new character not in the list below |

Language: neutral Latin-American Spanish. The audience is Spanish speakers who like nostalgia and animation history.

### Topics already done (never repeat)
**Channel 03 (years):** 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968,
1969, 1970, 1971, 1972, 1973 (Hoot Kloot), 1974 (Hoot Kloot + Dogfather), 1975 (Dogfather). Several early years
were done twice in the "de Corta Vida" (TV series) variant. Before choosing shorts for a year, read the earlier
scripts for nearby years so no individual cartoon is repeated.

**Channel 04 (characters/topics):** Los Supersónicos, Bugs Bunny, Dr. Seuss cartoons, Popeye, El Pájaro Loco
(Woody), Tom y Jerry (MGM), Félix el Gato, Looney Tunes PD, Superman (Fleischer), Steamboat Willie, Súper Ratón
(Mighty Mouse), El Pato Lucas, Betty Boop (×2), cartoon lawsuits, villains who won, Gasparín (Casper),
Ub Iwerks, Colonel Bleep, Flip la Rana, La Pequeña Lulú, Heckle y Jeckle, Mel Blanc, Raggedy Ann, Krazy Kat,
Gabby, Koko el Payaso, Van Beuren Tom & Jerry, Farmer Al Falfa, El Pequeño Rey, Cubby Bear, Molly Moo-Cow.
Good next candidates: Scrappy (1931), Gandy Goose, Toby the Pup, Willie Whopper's "The Air Race" only (the rest
are copyright-renewed), Bimbo, Oswald (check PD status per short).

---

## 2. Hard rules (owner requirements — never break these)

1. **Clip rule.** Never show any source clip continuously for more than **5 seconds**. After a cut, skip at least
   **1 second** of that source before using it again. `build3.py` enforces this (`MAXSRC = 4.9`) and prints a line
   in `build3.log` like `clip rule: max src span 4.52s, back-to-back continuous joins: 0`. **Joins must be 0** and
   max span must be < 5.0 before a video may be uploaded.
2. **No copyrighted music, ever.** Only the self-synthesised score from `tools/gen_music.py` and the built-in SFX.
   Never download music. The source cartoons' audio is never used (the engine renders clips muted).
3. **Footage:** prefer public-domain / Creative Commons footage from archive.org (PD cartoons, NASA films,
   newsreels, Prelinger). When a copyrighted cartoon (e.g. 1970s DePatie-Freleng) is unavoidable, keep each
   clip very short (< 4 s), transformed (graded, inside the card/TV frame, subtitles and commentary over it),
   and without its audio — the engine does all of this automatically.
4. **Verified facts only.** Every fact must come from a source you actually read (English Wikipedia raw text
   is the usual source). If two sources disagree, say so or use the safer wording ("según se cuenta",
   "a finales de los cuarenta"). Never invent quotes, dates, plot details or numbers. Describe plots only with
   what is visible on screen if no source describes them.
5. **No ethnic stereotypes on screen.** Many old cartoons contain racist caricatures (blackface, "Indian",
   Mexican-bandit, Asian or African caricatures). Skip those shorts entirely, or avoid the exact time ranges.
   You may *name* a skipped short in one sentence ("no lo mostramos por sus estereotipos de la época").
   Also avoid nudity, bed scenes, gore, death/Hell plots.
6. **Crop watermarks and timecodes** (channel logos, "KIMCARTOON", Periscope timecode, bandicam, tvdays.com …)
   into a `KEY_crop.mp4` file and point `sources.json` at the crop file.
7. **Thumbnails from real frames only** — never AI-generated images.
8. **Length:** voiceover must be **≥ 15 minutes (≥ 900 s; the pipeline hard-stops below 885 s)**. Target 910–1000 s.
9. Do not remaster or re-upload old videos.

---

## 3. Software you need

- Linux/macOS, `python3` (3.10+), `ffmpeg` + `ffprobe`, `flock`.
- Python packages: `edge-tts`, `Pillow`, `numpy`.
- Internet access to archive.org, en.wikipedia.org, upload.wikimedia.org (Commons), speech.platform.bing.com (edge-tts).
- One-time setup:
  ```bash
  pip install edge-tts pillow numpy
  python3 tools/gen_music.py tools/assets     # creates music_informative/exciting/suspense/drama.wav + whoosh/hit
  ```
- Upload: `tools/drive_upload.sh` uploads to Google Drive through a Google Apps Script web app whose URL you put in
  `tools/.env` as `DRIVE_UPLOAD_URL=...`. **That URL is a secret — never commit or share it.** If you don't have one,
  skip `finish.sh` and upload `upload/*` by hand.

---

## 4. Project folder layout

Create one folder per video next to `daily.sh`, named `p03v35`, `p04v35`, … :

```
p04v35/
  dl.txt          sources to download: "KEY archive.org-identifier"   (one per line)
  dl_extra.txt    human log of exactly which file / slice each KEY is ("KEY id/file @start+dur")
  cart.txt        "KEY identifier|filename" — the exact file chosen in each archive item
  dl_log.txt      written by downloads: "KEY|src/<file>.mp4 <MB> MB"
  src/            downloaded clips (KEY_crop.mp4 / KEY_slice.mp4 / original)
  sources.json    {"KEY": "/abs/path/to/src/file.mp4", ...}  (written by sheet.py; fix by hand after cropping)
  chk/            contact sheets (frames every N s) to look at before choosing ranges
  mk.py           Python that writes script.json (easier to edit than raw JSON)
  script.json     the segments (see §6)
  meta.json       title / description / tags / chapters (see §7)
  thumb/          mk_thumb.py + frames + v01_thumbnail.jpg (1280×720)
  vo/             NN.mp3 + NN.json (voice + word timings) — created by vo2.py
  final.mp4       the render — created by build3.py
  upload/         titulo.txt descripcion.txt tags.txt guion.txt (+ vNN.mp4) — created by meta.py / finish.sh
  .dl_ok          touch this LAST, only when everything above is ready (it tells the renderer to start)
```

Keys are always **2 characters, uppercase letters/digits** (e.g. `KK`, `GS`, `AP`, `S1`).

---

## 5. Step-by-step workflow for one video

### Step 1 — Pick the topic
- **03:** the next year after the last one. Find which **theatrical** shorts were released that year
  (Wikipedia filmographies: Walter Lantz, DePatie-Freleng, Terrytoons, Famous Studios, Warner Bros., MGM, UPA).
  You need ~6 shorts that exist as video on archive.org and were not used before. If a year has too few,
  use the studio's main series of that year (e.g. 1973 = Hoot Kloot, 1975 = The Dogfather).
- **04:** a new classic character with **public-domain shorts on archive.org**. Check Wikipedia for
  copyright-renewal notes ("still copyrighted", "renewed in 1961") and skip those shorts.

### Step 2 — Research (facts)
- Read the English Wikipedia raw text for every article you will use (character, studio, director, each short,
  the year's context event). Fetch slowly; on HTTP 429 wait and retry later — never hammer the API.
  `tools/wiki.py` and a plain `curl "https://en.wikipedia.org/w/index.php?title=TITLE&action=raw"` both work.
- Keep a list of facts with their source. Drop anything you can't source.

### Step 3 — Find footage on archive.org
- Search: `https://archive.org/advancedsearch.php?q=<terms>+AND+mediatype:movies&fl[]=identifier&fl[]=title&rows=50&output=json`
- List an item's files: `https://archive.org/metadata/<identifier>`
- Good sources used before: Kino Lorber DePatie-Freleng items, `van-beurens-*-the-complete-collection`,
  `fleischer-*`, `farmer-al-falfa-collection`, Prelinger, NASA films (Apollo/Skylab/Apollo-Soyuz — public domain,
  used for the "year context" section in channel 03), Nixon speech (PD) for 1974.
- Write each chosen file into `dl.txt` (`KEY identifier`) and `cart.txt` (`KEY identifier|exact filename`).
- Download full small files with `tools/redl.sh <project>` (uses `iadl.py`), or a section of a big file with
  `tools/iaslice.sh <project> KEY <identifier> "<file in item>" <start_s> <dur_s>` (re-encodes to ≤480p, no audio).
- Keep total downloads under ~700 MB per project.

### Step 4 — Look at the footage
- `python3 tools/sheet.py <project> 2` writes `sources.json`, durations into `sheet.log` and contact sheets in `chk/`.
- **Open every contact sheet.** Note: title cards / end cards / logos (avoid those seconds), watermarks (crop),
  stereotype or unsuitable scenes (avoid those seconds or drop the short), wrong file (some archive items are
  mislabeled — e.g. a trailer for another film).
- Crop example: `ffmpeg -i src/HD.mp4 -vf crop=986:560:0:36 -an -c:v libx264 -crf 20 src/HD_crop.mp4`
  then edit `sources.json` so `"HD"` points to `HD_crop.mp4`, and delete the original.

### Step 5 — Write the script (`mk.py` → `script.json`)
See §6 for the format and §8 for the structure of each channel. Then:
```bash
python3 mk.py                     # writes script.json
python3 tools/clamp.py <project>  # clamps every KEY@a-b range to the real clip length (reads sheet.log), re-runs mk.py
```

### Step 6 — Pre-flight check (mandatory)
Before touching `.dl_ok`, verify: every path in `sources.json` exists and ffprobes OK; every KEY used in
`script.json` exists in `sources.json`; every `KEY@a-b` range has `b ≤ clip duration`. (A past video failed for
hours because `sources.json` still pointed at an original file that had been deleted after cropping.)

### Step 7 — Metadata and thumbnail
- `meta.json` (§7) and `thumb/v01_thumbnail.jpg` (§9).

### Step 8 — Voiceover + render + upload (automatic)
```bash
./daily.sh p04v35 es-MX-DaliaNeural v35
```
`daily.sh` does: downloads (if `.dl_ok` missing) → `vo2.py` voiceover (retries with faster/slower rate until ≥ 885 s,
else writes `.short` and stops) → `build3.py` render (1920×1080, 30 fps) → `meta.py` (writes `upload/*.txt`
with chapter timestamps) → `finish.sh` (compresses and uploads video, thumbnail and the 4 text files to the
Drive folder id stored in the file `FOLDER`). Only one render at a time (uses `flock render.lock`).
A render takes ~40–60 min.

### Step 9 — Check before you report
- `grep "clip rule" build3.log` → joins **0**, max span < 5 s.
- `grep sec vo2.log` → ≥ 900 s.
- Look at a few frames of `final.mp4` (or `tools/midsheet.py`) — no watermark, no black frames, no stereotypes.
- Report: Drive link, voiceover length, clip-rule line.

---

## 6. `script.json` format

A list of segments. Each segment is one voiceover paragraph plus the clips shown under it:

```json
{
  "src": ["BF@40-100", "HS@40-100"],
  "label": "DATO 1",
  "cap": "EL HOMBRE DE LOS TRES CERDITOS",
  "txt": "Dato número uno: Molly nació de la mano de ..."
}
```

- `src`: 1–3 `KEY@start-end` ranges (seconds). The engine cuts 3–4.9 s shots from inside these ranges, alternating
  sources and skipping ≥ 1 s between shots of the same source. Give ranges of ~40–60 s so there is enough
  variety for a ~25 s paragraph. Use two different sources per segment whenever possible.
- `label`: small yellow label (series name / "DATO 3" / "#4").
- `cap`: big kinetic pop-up caption (short, uppercase). A `cap` starting with `#` (e.g. `"#3 · STIRRUPS AND HICCUPS"`)
  marks a countdown card and adds a 0.9 s pause.
- `txt`: the Spanish narration. ~55–90 words per segment.
- Optional per-segment controls: `"mood"`, `"transition"`, `"layout": "card|tv|full|count"`, `"speed"`,
  `"subs": false`, `"popup": false`, `"pause": 0.6`. Full list at the top of `tools/build3.py`.

Write it as `mk.py` (see the examples) — a Python list of `dict(src=[...], label=..., cap=..., txt=...)` dumped to
`script.json` with `ensure_ascii=False`.

---

## 7. `meta.json` format

```json
{
  "title": "Molly Moo-Cow (1935): 10 Datos Increíbles Que No Sabías",
  "intro": "2–3 sentence hook for the description",
  "outro": "💬 question for comments\n\n🔔 subscribe line\n\nsource/licence note (which PD collection, "short clips without original audio" for any copyrighted clip, "Música y efectos de sonido originales")\n\n#hashtags",
  "tags": ["15–25 tags", "..."],
  "chapters": {"0": "Introducción", "2": "Dato 1: ...", "5": "Dato 2: ...", "...": "..."}
}
```
`chapters` keys are **segment indexes**; `meta.py` turns them into `0:00 Introducción` timestamps.
Add Commons photo credits to `outro` if stills were used.

---

## 8. Script structure per channel (copy the examples!)

### Channel 03 — `¿Recuerdas Estas Caricaturas Olvidadas de <YEAR>?`  (~2,250–2,350 words, 30–36 segments)
1. **Hook** (1–2 segs): "Imagina que es <year>…", what the viewer will see.
2. **Year context** (3–5 segs): the big event of that year with public-domain NASA/government footage
   (e.g. Apollo 11 for 1969, Skylab for 1973, Nixon resignation for 1974, Apollo–Soyuz for 1975).
3. **State of theatrical animation that year** (2–3 segs): which studios were still making shorts.
4. **Countdown #6 → #1** (each 3–4 segs): title, release date, director, studio, what happens on screen,
   one real fact (debut, last short, voice actor, title pun explained). `cap` = `"#6 · TITLE"`.
5. **People behind them** (2–3 segs): director/voice-actor mini-bios from Wikipedia.
6. **Closing** (2 segs): what happened next to the series/studio, question to the audience, subscribe.

### Channel 04 — `<Character> (<year>): 10 Datos Increíbles Que No Sabías`  (~2,200–2,300 words, 33–37 segments)
1. **Hook** (2 segs): vivid description of the character + "Estos son diez datos increíbles…".
2. **Dato 1 … Dato 10** (3 segs each): `label: "DATO n"`, `cap` = short headline. Order roughly chronological:
   creators → debut → studio → style/technique → famous shorts → behind-the-scenes conflict → decline/end →
   legacy / public domain today.
3. **Closing** (1–2 segs): question to the audience, subscribe.

### Word count vs. voice speed (important)
Voices got faster over time. Recent measured rates: Jorge ≈ 142–152 wpm, Dalia ≈ 143–147 wpm.
Rule of thumb: **words ≈ 2,300 for 03 (Jorge), ≈ 2,250 for 04 (Dalia)** → ~930–960 s. If `vo2.log` shows < 900 s,
add 2–3 segments and rerun.

---

## 9. Thumbnail (1280×720, real frames)

- **03:** one big character cut-out or framed close-up from the best short, over a background frame, with
  three stacked texts: `¿RECUERDAS?` / `<YEAR>` (huge, yellow) / `CARICATURAS`. Font: `tools/fonts/Anton-Regular.ttf`
  or `LuckiestGuy-Regular.ttf`, thick black stroke.
- **04:** split in two halves (two strong frames of the character), yellow divider, small top labels
  (`<CHARACTER>` white / `<STUDIO> · <YEAR>` red), and a bottom hook line in white + yellow
  (e.g. `¡LA VACA QUE RETÓ A DISNEY!`). See `examples/p04v34/thumb/mk_thumb.py` — copy and change it.
- Extract frames with `ffmpeg -ss <sec> -i src/KEY.mp4 -frames:v 1 thumb/f_KEY_<sec>.png`.
- Pick sharp, expressive frames; avoid stereotype frames and watermarks.

---

## 10. Final QA checklist (all must be YES)

- [ ] Topic not used before (lists in §1).
- [ ] Every fact traceable to a source; nothing invented; disputed points hedged.
- [ ] No stereotype / nudity / gore shots; skipped shorts only named, not shown.
- [ ] Watermarks/timecodes cropped; `sources.json` points to the crop files; all paths exist.
- [ ] `build3.log`: `back-to-back continuous joins: 0`, max span < 5 s.
- [ ] `vo2.log`: `sec` ≥ 900.
- [ ] Thumbnail from real frames; title follows the pattern.
- [ ] Description has chapters, source/licence note and "música original".
- [ ] Uploaded: `vNN.mp4`, `vNN_thumbnail.jpg`, `vNN_titulo.txt`, `vNN_descripcion.txt`, `vNN_tags.txt`, `vNN_guion.txt`.

---

## 11. Problems we hit before (and the fix)

| Problem | Fix |
|---|---|
| Render failed for hours: `sources.json` pointed to originals deleted after cropping | Always repoint to `*_crop.mp4`; run the pre-flight check (§5 step 6). |
| `ValueError: invalid literal for int() '480,'` from ffprobe height | Already fixed in `build3.py` (regex parse). |
| Voiceover < 15 min | Add words (§8). `daily.sh` writes `.short` and stops if < 885 s. |
| Archive item contained the wrong film / a modern interview | Always look at the contact sheet; restrict ranges to the real cartoon part. |
| Wikipedia / Commons HTTP 429 | Slow down, wait, retry later. Don't work around rate limits. Lean on film footage instead of stills. |
| One process killed another job's downloads (`pkill -f` with a broad pattern) | Only ever kill your own PIDs. |
| Unverified "general knowledge" facts slipped in | Drop anything you didn't read in a source. |
| Burned-in subtitles / channel logos in a clip | Crop or drop that source. |

---

## 12. Files in this kit

- `daily.sh` — one-command voiceover → render → upload for a prepared project.
- `tools/build3.py` — the editing engine (cards / TV frame / parallax stills, grading, karaoke subtitles,
  pop-up captions, transitions, music ducking, SFX, clip-rule enforcement).
- `tools/vo2.py` — edge-tts voiceover with word timings. `tools/gen_music.py` — original music generator.
- `tools/redl.sh`, `iadl.py`, `iaslice.sh`, `ia.py`, `cdl.py`, `cimg.py` — downloads (archive.org, Commons).
- `tools/sheet.py`, `midsheet.py` — contact sheets. `tools/clamp.py` — clamp ranges to clip length.
- `tools/meta.py` — writes `upload/*.txt` with chapters. `tools/finish.sh` + `drive_upload.sh` — upload.
- `tools/thumb.py`, `splitthumb.py`, `gridthumb.py` — thumbnail helpers. `tools/wiki.py` — Wikipedia fetch.
- `tools/ytx.py` — free YouTube transcript / channel-video list (to study the competitor's videos).
- `examples/p03v33`, `p03v34`, `p04v33`, `p04v34` — complete real projects (mk.py, script.json, meta.json,
  dl.txt, cart.txt, dl_extra.txt, thumbnail + its script). The source videos themselves are not included;
  re-download them with `tools/redl.sh` / `dl_extra.txt` if you want to re-render an example.
