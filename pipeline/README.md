# Pipeline

Writes the character pages from the client data at the pinned commit. Run from `dna-wiki/`, in this order:

```
python3 -I pipeline/fetch_data.py    # the pinned data files into cache/ (not committed)
python3 -I pipeline/release_weapons.py # records/released.json `weapons`: each weapon's version from the notices' New Weapons sections
python3 -I pipeline/build_records.py # records/characters/ and records/weapons/<slug>.json, records/names.json, and cache/candidates.json
python3 -I pipeline/build_pages.py   # characters/ in every language, src/sidebar.json `characters`
python3 -I pipeline/release_wedges.py # records/released.json `wedges`: which Demon Wedges may be listed, with their versions
python3 -I pipeline/build_wedges.py # records/wedges/ and demon-wedges/ in every language, src/sidebar.json `wedges`
python3 -I pipeline/build_sections.py # weapons/ and versions/ in every language (reads records/wedges/), src/sidebar.json `weapons` and `versions`
python3 -I pipeline/release_lore.py   # records/released.json `enemies`, `geniemons`, `story`: entries with evidence of being in the game
python3 -I pipeline/build_lore.py     # geniemons/, enemies/, profiles/, story/ in every language, records/{geniemons,enemies,profiles,story,lore-text}.json
python3 -I pipeline/build_community.py  # community/ in every language from records/community/, src/community-guides.json
```

| Input | What it holds |
| --- | --- |
| `records/pins.json` | The repository and commit of the client data, and the files read |
| `records/released.json` | Every released character and weapon id: version, half, the notice that dates it (fail closed: an id not here gets no record) |
| `records/art.json` | The official art each page shows; the files are `public/art/characters/<slug>.webp` |

- `fetch_data.py` reads each `.data.ts` file through `read_ts.mjs`, which evaluates only the plain data literal; the tool author's patch functions after it are never applied.
- `build_records.py` takes names and game text in each language by the client's Simplified Chinese string (`SOURCES.md`, "How the data is read"). It stops when a field it needs is missing, when a released id is not in the data, or when the data's `版本` differs from `released.json`.
- `skillUpgrades` in each character record holds skill IDs, material names and a shared sequence of costs. `build_records.py` checks that the three skills have identical costs at all nine steps before writing the records. If a new pin changes that pattern, check the individual skills before sharing a table. `build_pages.py` totals the costs for one skill.
- `build_pages.py` writes every page under `characters/` in the five languages from the records and its own templates (`T`). Never edit those pages by hand: change a record, `released.json` or a template, and run it again. The home pages are hand-written.
- The character index separates initial weapon proficiency from unlockable types. Run `fetch_data.py` to extract `extra-weapons.json` from the pinned `charext.data.ts` before rebuilding the records. The weapon type pages use the same character records for the reverse lookup, including Kezhou under every initial type.
- `release_wedges.py` prints each Demon Wedge it leaves out and why (green quality, a bonus without a client name, 减伤, or no notice of its version names it); `build_wedges.py` stops on a bonus it cannot name. Their docstrings give the rules.
- For Calamity Weapons, `build_records.py` keeps each level’s and each Potential’s `unlock` map and stores the material names once per weapon in `unlockNames`. It stops on a missing translation or a count other than a positive integer. `build_sections.py` groups Potentials with identical costs at the same level and labels the amount per Potential.
- `release_weapons.py` prints each weapon it leaves out and each version the notice and the data give differently; read both before a build.
- `build_sections.py` writes the weapon pages (Smelting text with each `#n` replaced by its values at every level, lowest first, separated by slashes; the Calamity Smelting Potentials and separate unlock costs for levels and individual Potentials; Ascension materials; the client's description, quoted), a page per weapon type with the values players compare, the weapons index, and a page per version with its new characters, weapons and Demon Wedges (the wedge pages its notice adds rows to). The home pages' Weapons row links the type pages; a new type changes its form in `scripts/check-home-counts.mjs`.
- `release_lore.py` prints each enemy, Geniemon kind and story chain it leaves out and why; `build_lore.py` stops on a profile entry, voice line or story line without client text in a language, and on a skill text whose `{}` count differs from its values. `records/lore-text.json` lists the game text of those pages' headings and cells: the prose ledger skips it there (`scripts/prose-site.mjs`).
- `cache/candidates.json` lists every character and weapon of the data with its names; `scripts/check-dist.mjs` fails when a built page names one that is not released.
- `check_prose.py` and `lint_page.py` check page text; `pnpm verify` runs the first.

## Updating the detail tables

- Re-run `fetch_data.py` on a cache made before 2026-12-20 to extract `petEntrys.json` and `petToEntey.json` from the pinned pet file. No extra upstream file is needed.
- `character_details.py` and `weapon_actions.py` read action fields during record generation. Check the template, operands, target-language unit and array order together when a new format appears. A missing format leaves the value out even when a separate Toughness Damage value is present.
- Check every New Weapons entry against `release_weapons.py` when adding a version. Put delayed, shop-only and undated second-half entries in `LATER` and `availability`. A blueprint or shop opening carries its own date and leaves the weapon’s effective date empty. Keep version names in `records/released.json` and dated feature and hardware changes in `version_details.py`.
- The `SENTENCE_KEYS` in `release_wedges.py` require matching five-language patterns in `build_wedges.py`. Check the slot on each short blueprint name. When the released count changes, also update the five home pages.
- `pet_details.py` checks weight sets before grouping. `story_details.py` resolves choices and builds links to numbered headings. Nested targets use text labels to preserve list structure. Check the generated Markdown with `python3 -I pipeline/lint_page.py <path>` before the site build.

## The community section

```
python3 -I pipeline/build_community.py                                  # community/ in every language from records/community/, and src/community-guides.json
python3 -I pipeline/build_community.py --check <claims.json> [<sources.json>]   # validate claims (with sources not yet recorded); writes nothing
pnpm scout watch | search <words> | read <BV> | seen | hold | release   # find and read guides (pipeline/scout_guides.py; ../COMMUNITY.md)
```

Run `build_community.py` after `build_pages.py`, and after a change to `systems/controls.md` in any language: each guide page opens with the default keys (`KEYS`, the same keys as that page) and with the rows of that page's two character tables that link its character. `records/community/sources.json` has one record per guide, `claims.json` one per rating or piece of advice (`_about` of each gives the fields). A claim's sentence is written in all five languages, `zh-cn` included; names inside it are placeholders (`{char:X}`, `{weapon:X}`, `{mod:X}` with the zh-cn name of a record, `{intron:n}`) that the script fills from `records/characters/` and `records/names.json` in each language, and the build stops on a name the records lack or that the client has no text for in a language. Creators' short forms of Demon Wedge names are mapped to a record only where one fits; Geniemons (魔灵) have no name records and are left out. Each character shows only the guides of the newest version that covers it. Players' nicknames that a page should carry as aliases go in `NICKNAMES` of the script. `BILIBILI_COOKIES=~/.config/secrets/bilibili-cookies.txt` gives `scout` the creators' upload lists.
