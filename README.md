# Persian Pronunciation Harness (`persian-pronunciation`)

A lightweight, agent-agnostic skill and CLI harness for checking and preparing Persian lyrics, poetry, and narration before sending them to AI voice/music models (such as **Suno**, **ElevenLabs**, and **Gemini TTS**).

Works with **Claude**, **Antigravity**, **Cursor**, **Codex**, **Windsurf**, or as a standalone Python CLI.

## Why This Exists
AI voice and music models often mispronounce Persian text due to:
- Missing **ezafe (`کسرهٔ اضافه`)**
- **Homographs (`هم‌نگاشت‌ها`)** like `مهر` (*mehr* vs *mohr*), `گل` (*gol* vs *gel*), `در` (*dar* vs *dor*)
- **Silent `و` (`واو معدوله`)** in words like `خوش`, `خواب`, `خواهر`
- **Final `ه`** (silent `-e` vs pronounced `-h`)

This harness separates **linguistic rules** (`SKILL.md`, `references/rules.md`), **deterministic validation** (`scripts/pron.py`, `references/lexicon.csv`), and **human-in-the-loop approval** (`assets/review.html`).

---

## Audio Demos (Before vs. After Skill)

> **[🎧 Listen & Compare Online (Interactive Audio Player)](https://armantalat.github.io/persian-pronunciation/)** — Play all samples side-by-side in your browser without downloading.

All demos were generated using `gemini-2.5-flash-preview-tts` with identical voice and style prompts—the only difference is the input text prepared by `persian-pronunciation`.

### 1. Epic / Classical (`Fenrir`)
- **Without Skill (Raw):** `یل نریمان گرز گران برداشت و بر سر دشمن تاخت`

https://github.com/armantalat/persian-pronunciation/raw/main/demo/epic_raw.mp4

- **With Skill:** `یَلِ نَریمان گُرزِ گِران بَرداشت و بَر سَرِ دُشمن تاخت`

https://github.com/armantalat/persian-pronunciation/raw/main/demo/epic_skill.mp4

### 2. Colloquial (`Puck`)
- **Without Skill (Raw):** `آخه دیگه نمی‌شه، می‌خوام برم سر کار ولی خوابم میاد`

https://github.com/armantalat/persian-pronunciation/raw/main/demo/colloquial_raw.mp4

- **With Skill:** `آخه دیگه نمی‌شه، می‌خوام بِرَم سَرِ کار وَلی خوابَم میاد`

https://github.com/armantalat/persian-pronunciation/raw/main/demo/colloquial_skill.mp4

### 3. Ghazal / Lyrical (`Aoede`)
- **Without Skill (Raw):** `مهر تو در دل ماست، شمع شب تار ماست`

https://github.com/armantalat/persian-pronunciation/raw/main/demo/ghazal_raw.mp4

- **With Skill:** `مِهرِ تو دَر دِلِ ماست، شَمعِ شَبِ تارِ ماست`

https://github.com/armantalat/persian-pronunciation/raw/main/demo/ghazal_skill.mp4

### 4. Mixed Poetry (`Aoede`)
- **Without Skill (Raw):** `در خانه مهر، گل سرخ باغ خوش می‌خندد / شیر ژیان از خواب شبانه بیدار شد`

https://github.com/armantalat/persian-pronunciation/raw/main/demo/without_skill.mp4

- **With Skill:** `دَر خانه‌یِ مِهر، گُلِ سُرخِ باغ خُوش می‌خندد / شیرِ ژیان اَز خوابِ شبانه بیدار شُد`

https://github.com/armantalat/persian-pronunciation/raw/main/demo/with_skill.mp4

---

## Features
- **Minimalist diacritics (`اعراب حداقلی`)**: Adds diacritics only where needed (ezafe, homographs, proper nouns, archaic words).
- **Poet's text protection**: `pron.py validate` prevents the LLM from silently altering words unless explicitly marked `respelled: true` with a note.
- **Homograph & lexicon checking**: Flags ambiguous words (`مهر`, `گل`, `شیر`, `در`, `سر`, ...) and enforces known fixes from `references/lexicon.csv`.
- **Human-in-the-loop lock**: `assets/review.html` requires every line to be approved before the final text can be copied.
- **Excel-safe CSV**: `lexicon.csv` uses UTF-8 with BOM (`utf-8-sig`) so it opens cleanly in Windows Excel.

## Quick Start (CLI)
```bash
# 1. Check a text file against the lexicon
python scripts/pron.py check lines.txt

# 2. Validate a review.json file
python scripts/pron.py validate review.json

# 3. Generate the interactive HTML review page
python scripts/pron.py page review.json review.html

# 4. Add a new learned pronunciation to lexicon.csv
python scripts/pron.py add --word یل --roman yal --model یَل --wrong yel --note "پهلوان"
```

## Running Tests
```bash
python -m unittest discover -s tests -v
```

## License
MIT
