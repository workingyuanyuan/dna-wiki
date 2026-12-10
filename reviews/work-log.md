# Work log

Who wrote and who checked what, newest first.

## 2026-12-10

- Skin (`src/styles/dna.css`, `src/components/SiteTitle.astro`): written by the agent (Claude Opus 5.5) from frames of the official 1.8 preview stream; checked in screenshots of every language, both themes, phone and 2560 px widths.
- Characters: 30 pages in five languages written by `pipeline/build_pages.py` from the client data at `cf0dd61f26`. Versions 1.2 to 1.8 and the dates were read by the agent from the Steam notices named in `SOURCES.md`; 1.0 and 1.1 versions come from the data's `版本` field. `build_records.py` compared every version with the data: no difference.
- Home pages: hand-written by the agent in five languages.
- Checks: `pnpm verify` passes (160 pages). Prose ledger: 833 units read by Claude Sonnet (`claude -p --model sonnet`); it flagged 12, all on the home pages and the list description, which were rewritten and read again. No human read the Japanese or Korean text.
- Art: the global official site's full-figure art for all 30 characters, fetched by the agent; each image code checked against the site's name image of the same code (contact sheets compared by eye). It replaced the four mainland images.
- Japanese weapon types 太刀 and 弓 were missing from the client's Japanese table (identical strings are dropped on import); taken from the client's own Japanese text. Three Japanese skill names stay in English (`SOURCES.md`).
- Agent test: 11 questions written by the agent from the notices and the client data; read by Claude Sonnet subagents, served locally. Original sources 0 pass of 11, the site 10 of 11 after two fixes it showed (the hidden note now links the page in the other languages; `llms.txt` no longer promises version pages). Results in `tests/agent-eval/README.md`.
- Not done: the protagonist's forms, the community section.
