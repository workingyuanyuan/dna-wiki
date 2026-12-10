# Sources

What each source allows, how it is read, what the pages take from it and how that was checked. Read 2026-12-10 unless dated otherwise.

| Source | Fetching and reuse | Taken |
| --- | --- | --- |
| `pa001024/dna-builder` (GitHub), `packages/data/d/*.data.ts` at the commit in `records/pins.json` | MIT licence for the tool's code; the data is Hero Games' and is not covered by it. No `robots.txt` question (raw files from GitHub). No copy committed: `cache/` only | Character names, element, weapon proficiency, roles, faction, title, birthplace, birthday, voice actors, skills and Introns with their text, Secret Letter names; names and text in five languages from `translations.data.ts` |
| Steam news of app 3950020 (`ISteamNews/GetNewsForApp`, and the store's news pages) | Public API; the notices are Hero Games' text: facts only | Version names, maintenance times (UTC+8), the characters a version adds, how they are obtained |
| Steam store page of app 3950020 (`api/appdetails`) | Public | Developer, publisher, Steam release date, languages; the library hero image as the home page key visual |
| Official site, global (`duetnightabyss.dna-panstudio.com`) | No `robots.txt` (404). Its notice API (`api/common/get-list.html`, categories cht 1103, jp 1104, en 1105, kr 1106) keeps only the latest version notes, one post rewritten each version. Its images are on `cdnstatic.herogame.com` (`--resolve` to a reachable edge). Art: shown whole, credited, removed when Hero Games asks | Character art of all 30 characters (`imgs/role/pc/detail/role-<code>.webp` of the Characters page, version folder `duetnightabyss_gw_1_8`); each code checked against the page's name image `name-<code>.webp`. Watched by `pnpm upstream` for its notes |
| Official site, mainland (`dna.yingxiong.com`) | No `robots.txt` (404); a slider captcha overlays the page, never solved or bypassed | Not used for a fact. Its version pages (`dna_hd_1_3` to `dna_hd_1_8`) show only that version's new characters; the global site's art replaced its four images on 2026-12-10 so that every page shows art of one set |
| Press release on Games Press, 2025-08-26 (Hero Games) | Public | Global launch date 2025-10-28, platforms |
| Not used | | BWIKI `wiki.biligame.com/duetnightabyss/` (9 files, character pages without art or data beyond the launch skills); `duetnightabyss.th.gl` (`robots.txt` disallows ClaudeBot and GPTBot); Fandom (Cloudflare challenge); `Escartem/DuetNightAbyssDump` (no licence, ripped models and textures) |

## How the data is read

- `pipeline/read_ts.mjs` takes the literal `const t: T[] = [...]` of a data file and evaluates it as plain data; it stops when the literal holds code. The patch functions the tool's author adds after the literal (for example a derived "满层[蓄势]伤害" value) are not applied, so no value of the author's own enters a record.
- The translation tables map the client's Simplified Chinese string to each language. The import tool leaves out a string that is the same as the Simplified one (`tools/import-i18n-data.ts`: entries whose translation equals the source are skipped), so a Traditional Chinese string that is absent is the Simplified one. An English or Korean string that is absent is treated as unknown, not as the Chinese text. A Japanese string that is absent is the Simplified one where the client's own Japanese text uses that string (太刀 in 「青空の龍吟・太刀」, 弓, 黄昏); otherwise unknown. Three skill names have no such evidence (奇技 of Katya, Falsi and Tabethe, 固守 of Randy, 天空支配 of Outsider): the Japanese pages give the client's English name. The tool's importer reads the client's Lua tables and `TextMap` directly; a few strings carry the tool author's hand fixes (orthography in `tc`, a wording in `en`), which are not marked in the data.
- The data's `版本` field is compared with the version of the notice that adds the character; `build_records.py` stops when they differ. Where no surviving notice numbers the version (1.0, 1.1), `records/released.json` takes it from the data (`versionFrom: client`). At commit `cf0dd61f26` the data holds 34 characters: 30 on pages, the protagonist's three forms (主角-暗, 主角-光, 主角-水), and one with `版本` 2.0 (莉莉蔻 / Lirico), which no notice dates: it is on no page.

## Notices and names

- The 1.5 notice (Paradise Prelude, 2026-07-28) names the new Hydro character "Ada", in quotes; the client names her Eve (伊薇, イブ, 이브). Both are on her page.
- The 1.6 notice adds "The Boy / Girl in the Dream", the Hydro form of the protagonist, obtained from Chapter Twilight, Chapter 2; the client calls it 主角-水 and the story character 梦中人 (Dreamt-of One). Its page waits until the names of the protagonist's three forms are settled.
- The Steam news holds posts from 2025-12-12 on; the global site's notice list keeps only the latest version notes. No surviving notice numbers versions 1.0 and 1.1.
- 1.0: the 18 named characters whose data `版本` is 1.0, dated by the global launch on 2025-10-28 (press release).
- 1.1: Fushu (2025-12-23) and Kezhou (2026-01-20), from "The Wind Awakening, Part Ⅰ – Update Notes", which gives no version number; the data says 1.1.
- 1.2: "The Wind Awakening, Part Ⅱ" (2026-02-10), numbered 1.2 by the Steam post "Version 1.2 Preview: New Systems": Zhiliu (2026-02-10) and Yuming (2026-03-10, server time).
- Part II of 1.3 (Camilla) and 1.4 (Hilda): the version notice names them, but no notice gives the day of Part II; the pages give the version without a date. Later notices show both in the game (Camilla's Secret Letter in the 1.4 rotation, Hilda's Thought Chest in the 1.5 notes).
- The client names Yale and Oliver's Secret Letter "Secret Letter: Yale" (密函：耶尔); the 1.3 notice writes "Secret Letter: Yale and Oliver". Pages use the client's name.
