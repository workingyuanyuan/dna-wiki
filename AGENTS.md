# Rules for agents maintaining this site

An unofficial wiki for the game Duet Night Abyss (二重螺旋 / デュエットナイトアビス / 듀엣 나이트 어비스; developer Pan Studio 潘神工作室, publisher Hero Games 英雄游戏), at `https://yuanaruru.com/dna-wiki/`. The rules in `../AGENTS.md` apply; this file holds what is specific to this site.

Read before the work: `SOURCES.md` before fetching a source or writing from one (what each allows, how to read it, what was checked); `pipeline/README.md` before running a pipeline script or changing a record. Who wrote and checked what goes in `reviews/work-log.md`; questions and test results in `tests/agent-eval/`.

## Decisions

By the owner (2026-12-10) unless marked `agent`; the owner may change an agent's default.

- Languages: English at the root, Traditional Chinese (`/zh-tw/`), Simplified Chinese (`/zh-cn/`), Japanese (`/ja/`) and Korean (`/ko/`). Pages written from records take each language's names and game text from the client's text of that language, the Simplified pages from the client's own Simplified text, never by conversion (agent). No human review of the Japanese and Korean text: the checks are scripts and the prose ledger's reader.
- Sources: the client data that `pa001024/dna-builder` extracts (`packages/data/d/*.data.ts`), read at the commit in `records/pins.json`; files cited at that commit, no copy committed, removed when Hero Games asks. Only the plain data literal of a file is read (`pipeline/read_ts.mjs`), never the patch functions after it. Sources link the data files at the commit; no page lists, describes or links the tool itself. Dates come only from official notices (Steam news of app 3950020, the official sites) and, for 1.0, the launch press release. A version is the one the notice names; for 1.0 and 1.1, which no surviving notice numbers, it is the data's `版本` field, and the page lists the data as a source (owner, 2026-12-10). The pipeline stops when the data's `版本` differs from the notice.
- Game text: skill and Intron texts, Geniemon skills and descriptions, profile entries, voice lines and story dialogue (owner, 2026-12-11) are shown as the client gives them in each language, word for word with line breaks kept; the client's inline markup is dropped and a gender choice shows both forms. A text the client lacks in a language is left out in that language; a line of punctuation only is the same in every language.
- Weapons (agent, 2026-12-11): a weapon is released once the "New Weapons" section of a version notice names it, a 1.0 weapon from the data (`pipeline/release_weapons.py`); Thorned Requiem, which no notice names, is listed with the data's version and a caveat saying so (owner, 2026-12-11), and is on no version page; where the notice's version differs from the data's, the notice's is used and the page's caveat names both. Smelting and Potential texts are shown like skill texts, each `#n` replaced by its values at every level, lowest first, separated by slashes. The client's weapon description is shown last, as quoted game text in each language (owner, 2026-12-11). Left out until the owner chooses: the `攻击` value (its level is unknown) and the gun fields whose units are unknown.
- Demon Wedges (owner, 2026-12-11): one page per in-game name (series and name) with a row per quality and element, a page per series, an index (`pipeline/release_wedges.py`, `pipeline/build_wedges.py`). Listed only where the client names the quality and every bonus (element ATK from the client's sentences is accepted); green quality, bonuses without a client name and 减伤 ("Damage Taken", sign unsettled) stay out. A 1.0 wedge from the data, a later one once its version's New Demon Wedges section names it; the few no notice names are listed with a caveat. Tolerance and one-number bonuses are max-level values (checked in one gameplay video); the level model of the data tool is not stated. Left out: 技能替换, 消耗, how a wedge is obtained. The sidebar lists the series pages only. A version page lists the wedge pages its notice adds rows to, with those rows' qualities and elements; an unnamed wedge is on none (owner, 2026-12-11).
- Geniemons, enemies, profiles, story (owner, 2026-12-11; `pipeline/release_lore.py`, `pipeline/build_lore.py`): no notice lists new enemies or Geniemons and the data holds entries not yet in the game, so an entry needs evidence: a Steam notice naming it, GameWith's 1.0 lists (names only), or, for an enemy, an Abyss season with it that has started.
- What those pages hold (owner, 2026-12-11): Geniemons: a page per Geniemon with skills (values in the data's order), Inactive Geniemons on the index. Enemies: one page of the bestiary entries (`gallery`) by type, names in five languages; stats, factions and Commander tags left out. Profiles and voice lines: a page per character (`hide` lines and lines about an unreleased character left out). Story: a page per quest chain a notice names, with speakers from `npc.data.ts`; event stories (`startTime`) left out. Profile and story pages are not in `llms-full.txt`.
- Rotating content (owner, 2026-12-11): Abyss seasons and event reward periods are not listed, and no page gives a schedule; the data carries rotations before they start. The Abyss data is read only as evidence that an enemy is in the game.
- Level-up EXP waits (agent, 2026-12-11): no source yet shows which level each value of the EXP arrays of `levelup.data.ts` takes a character or weapon to.
- Art: the owner chose BWIKI's full-figure art; BWIKI's Duet Night Abyss wiki holds no character art, so the owner chose official art instead (2026-12-10): the global site's full-figure character art, whole, trimmed of empty margin and resized, and the Steam store's library hero as the home page key visual; credited in `art`, listed in `records/art.json`.
- Unreleased content stays out (agent). An entry is added in the first change after an official notice dates it, or for 1.0 the launch; `records/released.json` holds every released id with its version and that notice, and the pipeline writes nothing for an id that is not there (fail closed). The protagonist's forms wait until their names are settled.
- Service (agent): the global service; the mainland service runs the same version at the same time (verify per version). A version update is one maintenance in UTC+8 for all servers.
- Controls (agent, 2026-12-23): `systems/controls` is hand-written in each language, the Simplified page included; its keys come from guide sites (`SOURCES.md`, "Controls"). `build_community.py` opens each guide page with the default keys (`KEYS`) and the controls page's rows about its character: change a key in both. The page is a single sidebar link, not a group, because the header lists groups.
- Damage formula (agent, 2026-12-23): `systems/combat` is hand-written in each language with the same numbers; every term names its evidence, and a term on which citable sources disagree shows both versions (`SOURCES.md`, "Damage formula"). `damage-truth.ts` of the data repository is the tool's code, not client data: no page cites it or states a value that rests on it alone, and a value it contradicts without a test to decide (K per level, Combo Level S) stays off the page.
- Look (approved 2026-12-10): taken from the game's menus in version 1.8 as the official preview stream shows them (Character screen, Warehouse, Journey Quests, Nightmare Labyrinth, Tip dialog); the traits it takes are listed at the top of `src/styles/dna.css`. Fonts: Source Sans 3, Barlow Semi Condensed, Barlow Condensed, Noto Serif (SIL OFL 1.1). Continuous motion: embers drift up and flicker behind both sidebars; the article does not move.
- Community section (agent, 2026-12-10): one guide page per character from named creators' Bilibili guides, the newest version per character; builds name weapons and Demon Wedges from `records/names.json` and Geniemons from `records/geniemons.json` (`{pet:X}`), a creator's short form only where one record fits. A tier list needs a change to `check-home-counts.mjs` first, so an unattended run holds one.

## Commands

```
pnpm build; pnpm preview 4410     # build; serve dist/ at http://127.0.0.1:4410/dna-wiki/
python3 -I pipeline/fetch_data.py    # fetch the pinned data files into cache/
python3 -I pipeline/build_records.py # records/characters/ from the data and records/released.json
python3 -I pipeline/release_weapons.py # records/released.json `weapons` from the version notices' New Weapons sections
python3 -I pipeline/build_pages.py   # character pages and index in every language
python3 -I pipeline/release_wedges.py # records/released.json `wedges` from the notices' New Demon Wedges sections
python3 -I pipeline/build_wedges.py # records/wedges/ and demon-wedges/ in every language
python3 -I pipeline/build_sections.py # weapons/ (index, one page per type and per weapon) and versions/ in every language
python3 -I pipeline/release_lore.py  # records/released.json `enemies`, `geniemons`, `story`: what has evidence of being in the game
python3 -I pipeline/build_lore.py    # geniemons/, enemies/, profiles/ and story/ in every language
python3 -I pipeline/build_community.py  # community/ in every language from records/community/ (pipeline/README.md)
pnpm upstream                        # sources against the pages: exit 0 same, 1 differences, 2 not checked (upstream/README.md)
node scripts/prose-review.mjs run    # after pnpm build: a reader (PROSE_READER) reads prose not yet in the ledger
```

## Content rules

- Pages live in `src/content/docs/` and its language folders. Addresses use the client's English name in lower case with hyphens: `characters/katya`, `characters/rhythm-flamewrought`.
- Written by script, never by hand: `characters/`, `weapons/`, `demon-wedges/`, `geniemons/`, `enemies/`, `profiles/`, `story/`, `versions/` and `community/` in every language. The home page is hand-written in each language.
- Every page has `aliases`; title and aliases are the same set in every language. A name a version notice gives in quotes that the client spells otherwise ("Ada" for Eve) is an alias and named in the caveat.
- Links and images are root-relative without the site's sub-path: `/characters/katya/`, `/art/characters/katya.webp`. Links in other languages start with `/zh-tw/`, `/zh-cn/`, `/ja/`, `/ko/`; image paths do not.
- Description limits: English 110, Chinese 70, Japanese 70, Korean 90 characters.
- No tier lists, team builds or damage rankings on fact pages.
- Screenshots go in `../preview/dna-wiki/`.

## Skin rules

- The skin is `src/styles/dna.css`; its header and site name are in `src/components/SiteTitle.astro`. Text drawn with CSS `content` needs a pattern in the decoration check of `scripts/check-dist.mjs`.
