# Work log

Who wrote and who checked what, newest first.

## 2026-12-10

- Community section (`community/`, five languages, 13 guide pages and the index): written by `pipeline/build_community.py` from `records/community/` (14 sources, 553 claims). Sources: 13 character guides by 猫冬MT and one by 叫我棉被 on Bilibili, the newest per character, found with `pnpm scout` and read with their comments and pinned pictures. Speech by the local recognizer (`asr`), frames read by the writers.
- Writers: one Claude Opus 5.5 agent per video, each with a check that runs on its own claims (`build_community.py --check`).
- Video check: Gemini 3.8 Flash (`yt-video`, clips around each cited second) read 500 claims: 480 supported, 19 partly, 1 not supported. The writers fixed what was flagged (a Demon Wedge series the creator named, conditions, the cited second); the 27 changed claims that cite a second were read again: all supported but one, a rotation listed under the team the creator plays it in. Six of them were read by the same model on Vertex AI, as the Gemini API key's credit ran out.
- Picture check: Claude Opus 5.5 read the 59 claims that cite a pinned picture against the picture: 39 supported, 20 partly (slot conditions left out, labels the picture does not give). After the fixes it read the 20 changed claims: 18 supported. One English stats note was corrected by the agent; one Psyche slot keeps 炽灼·决断 on the writer's evidence (the icon, the subtitle at 1083 s, the creator's reply).
- Removed in review: a build that needs gear from a time-limited 1.8 mode, a Demon Wedge called an event Demon Wedge, `get` claims that only described which Introns a chart marks, team names the creators did not use, the creators' "for reference" openings of build notes. One known disagreement: 猫冬MT's chart gives Falsi's Intron 6 as 60%, the client data 50%; the claim keeps the creator's figure.
- Prose ledger: 3,031 new units read by Claude Sonnet 5.5 (`claude -p --model sonnet`), 83 flagged. Rewritten: 13 build notes (opening hedge cut), a Camilla tip that restated its build note (dropped), an Eve condition that described the creator's chart (dropped). Accepted with reasons: 49 cells in tables whose header names the creator, 6 index and home rows that give a count, one answer line read with the character's name masked. `pnpm verify` passes (230 pages).
- Not done: Geniemons (魔灵) have no name records and are left out of builds.

- Skin (`src/styles/dna.css`, `src/components/SiteTitle.astro`): written by the agent (Claude Opus 5.5) from frames of the official 1.8 preview stream; checked in screenshots of every language, both themes, phone and 2560 px widths.
- Characters: 30 pages in five languages written by `pipeline/build_pages.py` from the client data at `cf0dd61f26`. Versions 1.2 to 1.8 and the dates were read by the agent from the Steam notices named in `SOURCES.md`; 1.0 and 1.1 versions come from the data's `版本` field. `build_records.py` compared every version with the data: no difference.
- Home pages: hand-written by the agent in five languages.
- Checks: `pnpm verify` passes (160 pages). Prose ledger: 833 units read by Claude Sonnet (`claude -p --model sonnet`); it flagged 12, all on the home pages and the list description, which were rewritten and read again. No human read the Japanese or Korean text.
- Art: the global official site's full-figure art for all 30 characters, fetched by the agent; each image code checked against the site's name image of the same code (contact sheets compared by eye). It replaced the four mainland images.
- Japanese weapon types 太刀 and 弓 were missing from the client's Japanese table (identical strings are dropped on import); taken from the client's own Japanese text. Three Japanese skill names stay in English (`SOURCES.md`).
- Agent test: 11 questions written by the agent from the notices and the client data; read by Claude Sonnet subagents, served locally. Original sources 0 pass of 11, the site 10 of 11 after two fixes it showed (the hidden note now links the page in the other languages; `llms.txt` no longer promises version pages). Results in `tests/agent-eval/README.md`.
- Not done: the protagonist's forms, the community section.
