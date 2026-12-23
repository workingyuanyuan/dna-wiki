# Following the sources of this site

The character pages are written from the client data at a pinned commit (`records/pins.json`) and dated by official notices (`records/released.json`). `pnpm upstream` compares the sources with what the pages were written from.

```
pnpm upstream            # report. Exit 0: no difference. 1: differences. 2: the check could not be made
pnpm upstream --write    # also record the notices seen, the global site's notes and the client data head in upstream/manifest.json
```

It changes no page. It reads the English pages only: the other languages cite the same sources. `GITHUB_TOKEN`, when set, is sent to the GitHub API for its rate limit.

## What is watched, and where the record is

| Watched | Compared with | Kept in |
| --- | --- | --- |
| Steam news of app 3950020 (`ISteamNews/GetNewsForApp`), the 30 newest posts | The posts the pages cite and those seen at the last `--write` | The pages (`sources`) and `manifest.json` (`steam.known`) |
| The global site's notice list in English (category 1105), which keeps one post and rewrites it for each version | Its id and `updated_at` at the last `--write` | `manifest.json` (`global`) |
| The client data: the newest commit of `pa001024/dna-builder` that touches `packages/data/d` | The commit in `records/pins.json`, and the head seen at the last `--write` | `records/pins.json`, `manifest.json` (`dataHead`) |

Not watched: the posts and guides behind `systems/combat` (when LiYnd's post changes, or a test against a higher-level enemy is published, read the page against it again), the guide pages behind `systems/controls` (fixed articles; when a version notice changes the key bindings, look for a newer key list), the mainland site (no notice list), the press release (fixed), the Steam store page. No page has a date in its caveat, so no caveat date can pass.

## The report

One line for each difference, then the notes, then a count. A line reads `kind: id: detail`, where the id is a Steam post id, a global site post id or a commit.

| Line | Meaning | What to do |
| --- | --- | --- |
| `new version notice` | A Steam post titled "update notes", "now available" or "version update": a new version, or the second half of one, or a copy of notes already cited | Read it. A new version or half: follow "A new version" below. A copy of cited notes: nothing is due |
| `community section may be old` | Comes with a new version notice when `records/community/sources.json` exists | The daily watch looks for guides of the new version (`../COMMUNITY.md`) |
| `new maintenance notice` | A Steam post with "maintenance" in its title | Read it. A character it makes available, or a changed date of one: update `records/released.json` and run the pipeline |
| `global notes changed` | The global site's one notes post was rewritten or edited | Read it (`duetnightabyss.dna-panstudio.com/en/index.html#/news/content?id=<id>`). A new version is also on Steam; an edit can change a time the pages give |
| `new client data` | The data files changed after the pinned commit | Read the diff of `packages/data/d` between the two commits. Move the pin only when every change is of a released character or of text; see "Moving the pin" |
| `note: new notice` | Any other Steam post: trailers, events, statements | Nothing is due. `--write` records it as known |

`check not made` with exit 2 is not a report: fix the cause it names and run again. Steam's API has timed out here for minutes at a time; run again later before changing the script.

## A new version

1. Read the version notes in English on Steam. Add the version to `records/released.json` (`versions`: names, the notice, the maintenance in UTC+8) and each new character it names (`characters`: version, `part` when the notice names halves, `noticeName` as the notice writes it, `date` when the character comes on another day than the version).
2. When the pinned data lacks a new character, move the pin first (below).
3. Run the pipeline (`pipeline/README.md`), update the home page in every language (the version in `appliesTo`, the count row), `LLMS_NOTES` in `src/lib/site.mjs` when a note names a version, and the art (`records/art.json`) where the official site has it.
4. `pnpm build`, `node scripts/prose-review.mjs run`, `pnpm verify`, then `pnpm upstream --write`.

## Moving the pin

Set the new commit in `records/pins.json`, run `python3 -I pipeline/fetch_data.py` and the rest of the pipeline. `build_records.py` stops when a released character's data `版本` differs from `records/released.json`; a character of a later version in the data stays off every page (fail closed). Read the changed pages' diff before committing: a skill text that changed is the client's change and is shown as given.

## After updating

`lastVerified` moves only on a page that was read again against its sources. Then `pnpm upstream --write`, and the commit names the lines it answers.
