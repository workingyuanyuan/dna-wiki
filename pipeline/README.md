# Pipeline

Writes the character pages from the client data at the pinned commit. Run from `dna-wiki/`, in this order:

```
python3 -I pipeline/fetch_data.py    # the pinned data files into cache/ (not committed)
python3 -I pipeline/build_records.py # records/characters/<slug>.json, and cache/candidates.json
python3 -I pipeline/build_pages.py   # characters/ in every language, src/sidebar.json
```

| Input | What it holds |
| --- | --- |
| `records/pins.json` | The repository and commit of the client data, and the files read |
| `records/released.json` | Every released character id: version, half, the notice that dates it (fail closed: an id not here gets no record) |
| `records/art.json` | The official art each page shows; the files are `public/art/characters/<slug>.webp` |

- `fetch_data.py` reads each `.data.ts` file through `read_ts.mjs`, which evaluates only the plain data literal; the tool author's patch functions after it are never applied.
- `build_records.py` takes names and game text in each language by the client's Simplified Chinese string (`SOURCES.md`, "How the data is read"). It stops when a field it needs is missing, when a released id is not in the data, or when the data's `版本` differs from `released.json`.
- `build_pages.py` writes every page under `characters/` in the five languages from the records and its own templates (`T`). Never edit those pages by hand: change a record, `released.json` or a template, and run it again. The home pages are hand-written.
- `cache/candidates.json` lists every character of the data with its names; `scripts/check-dist.mjs` fails when a built page names one that is not released.
- `check_prose.py` and `lint_page.py` check page text; `pnpm verify` runs the first. `scout_guides.py` is for the community section, which this site does not have yet.
