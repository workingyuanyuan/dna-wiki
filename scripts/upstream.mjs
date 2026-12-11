// Compares the sources of this site with what its pages were written from.
// upstream/README.md says what is watched, what each line of the report means and how to
// update the pages.
//
//   pnpm upstream            report. Exit 0: no difference. 1: differences. 2: the check could not be made
//   pnpm upstream --write    also record the notices seen, the global site's notes and the client
//                            data head in upstream/manifest.json (exit 0 whatever it reports)
//
// A line whose `kind: id` is a key of upstream/held.json is printed as `held: <line> — <reason>`,
// does not count as a difference, and --write does not record its notice.
//
// A line names only a notice id, a commit or a page: never a title, which can name a character
// that is not released (AGENTS.md, Decisions).
//
// Three things are watched:
//
//   1. Steam news of app 3950020 (ISteamNews/GetNewsForApp, the newest COUNT posts): a post id
//      (gid) that no page cites and the manifest does not know. Update notes and "now available"
//      posts are a new version or half, maintenance posts a maintenance; any other post a note.
//   2. The global site's notice list (English, category 1105), which keeps one post rewritten for
//      each version: its id and `updated_at` against the manifest.
//   3. The client data (pa001024/dna-builder, the newest commit that touches packages/data/d)
//      against the commit in records/pins.json.

import { readFileSync, writeFileSync, readdirSync, existsSync, mkdirSync } from 'node:fs';
import { dirname, join, relative } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = fileURLToPath(new URL('..', import.meta.url));
const DOCS = join(ROOT, 'src/content/docs');
const MANIFEST = join(ROOT, 'upstream/manifest.json');
const HELD = join(ROOT, 'upstream/held.json');
const write = process.argv.includes('--write');

const APP = 3950020;
const COUNT = 30;
const STEAM_NEWS = `https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=${APP}&count=${COUNT}&maxlength=1&format=json`;
const STEAM_VIEW = new RegExp(`^https://store\\.steampowered\\.com/news/app/${APP}/view/(\\d+)$`);
const GLOBAL_LIST = 'https://duetnightabyss.dna-panstudio.com/api/common/get-list.html';
const GLOBAL_EN = '1105';
const DATA_COMMITS = 'https://api.github.com/repos/pa001024/dna-builder/commits?path=packages/data/d&per_page=1';
const VERSION_TITLE = /update notes|now available|version update/i;
const MAINTENANCE_TITLE = /maintenance/i;

const json = (path, fallback) => (existsSync(path) ? JSON.parse(readFileSync(path, 'utf8')) : fallback);

class NotMade extends Error {}

async function get(url, init = {}) {
	const headers = { 'User-Agent': 'docs-site-upstream-check', ...(init.headers || {}) };
	if (url.startsWith('https://api.github.com/') && process.env.GITHUB_TOKEN) headers.Authorization = `Bearer ${process.env.GITHUB_TOKEN}`;
	let last;
	for (let attempt = 0; attempt < 2; attempt++) {
		try {
			const res = await fetch(url, { ...init, headers, signal: AbortSignal.timeout(90_000) });
			if (!res.ok) throw new NotMade(`${url} answered ${res.status}`);
			return await res.json();
		} catch (e) {
			last = e;
		}
	}
	throw new NotMade(`${url}: ${last.message}`);
}

/** The English pages' cited Steam post ids, with the pages that cite each. */
function citedSteam() {
	const out = new Map();
	const walk = (dir) => {
		for (const e of readdirSync(dir, { withFileTypes: true })) {
			const p = join(dir, e.name);
			if (e.isDirectory()) {
				// Only the English pages: the other languages cite the same sources.
				if (dir === DOCS && ['zh-tw', 'zh-cn', 'ja', 'ko'].includes(e.name)) continue;
				walk(p);
			} else if (e.name.endsWith('.md')) {
				const text = readFileSync(p, 'utf8');
				for (const m of text.matchAll(/^\s+url: (\S+)$/gm)) {
					const id = STEAM_VIEW.exec(m[1])?.[1];
					if (id) out.set(id, [...(out.get(id) || []), relative(DOCS, p)]);
				}
			}
		}
	};
	walk(DOCS);
	return out;
}

async function main() {
	const manifest = json(MANIFEST, null);
	const held = json(HELD, {});
	if (!manifest && !write) throw new NotMade('upstream/manifest.json is missing; run --write once the pages agree with the sources');
	const known = new Set(manifest?.steam?.known || []);
	const lines = [];
	const notes = [];

	// 1. Steam news
	const news = (await get(STEAM_NEWS))?.appnews?.newsitems;
	if (!Array.isArray(news) || !news.length) throw new NotMade('Steam news returned no posts');
	const cited = citedSteam();
	const seen = [];
	for (const n of news) {
		seen.push(n.gid);
		if (known.has(n.gid) || cited.has(n.gid)) continue;
		const day = new Date(n.date * 1000).toISOString().slice(0, 10);
		if (VERSION_TITLE.test(n.title)) {
			lines.push(`new version notice: ${n.gid}: posted ${day}`);
			// The community section holds the newest version's guides (../COMMUNITY.md): look for new ones.
			const community = json(join(ROOT, 'records/community/sources.json'), null);
			if (community) {
				const vs = [...new Set(community.sources.map((s) => s.version))].sort();
				lines.push(`community section may be old: ${n.gid}: its guides are for ${vs.join(', ')}; look for guides of the new version (community/)`);
			}
		}
		else if (MAINTENANCE_TITLE.test(n.title)) lines.push(`new maintenance notice: ${n.gid}: posted ${day}`);
		else notes.push(`note: new notice: ${n.gid}: posted ${day}`);
	}

	// 2. The global site's one version notes post
	const form = new FormData();
	form.set('id', GLOBAL_EN);
	form.set('page', '1');
	form.set('pageSize', '10');
	const list = (await get(GLOBAL_LIST, { method: 'POST', body: form }))?.data;
	const posts = Array.isArray(list) ? list : (list?.data ?? list?.list);
	if (!Array.isArray(posts) || !posts.length) throw new NotMade('the global site notice list returned no posts');
	const global = posts.map((p) => ({ id: p.id, updated: p.updated_at })).sort((a, b) => a.id - b.id);
	for (const p of global) {
		const before = manifest?.global?.find((x) => x.id === p.id);
		if (manifest && (!before || before.updated !== p.updated)) {
			lines.push(`global notes changed: ${p.id}: updated ${new Date(p.updated * 1000).toISOString().slice(0, 10)}`);
		}
	}

	// 3. Client data
	const pin = JSON.parse(readFileSync(join(ROOT, 'records/pins.json'), 'utf8'))['dna-builder'].commit;
	const head = (await get(DATA_COMMITS))?.[0]?.sha;
	if (!head) throw new NotMade('GitHub returned no commit for packages/data/d');
	if (head !== pin && head !== manifest?.dataHead) lines.push(`new client data: ${head.slice(0, 10)}: pinned ${pin.slice(0, 10)}`);

	const isHeld = (line) => Object.hasOwn(held, line.split(': ').slice(0, 2).join(': '));
	const diffs = lines.filter((l) => !isHeld(l));
	for (const l of lines.filter(isHeld)) console.log(`held: ${l} — ${held[l.split(': ').slice(0, 2).join(': ')]}`);
	for (const key of Object.keys(held)) if (!lines.some((l) => l.startsWith(key + ':'))) console.log(`note: held, not reported: ${key}`);
	for (const l of diffs) console.log(l);
	for (const n of notes) console.log(n);
	console.log(`${diffs.length} difference(s), ${notes.length} note(s)`);

	if (write) {
		// A held line is not recorded, so that it is reported (as held) until its wait ends.
		const heldIds = new Set(lines.filter(isHeld).map((l) => l.split(': ')[1]));
		const heldKinds = new Set(lines.filter(isHeld).map((l) => l.split(': ')[0]));
		const record = {
			_about: 'Written by `pnpm upstream --write` (scripts/upstream.mjs, upstream/README.md). Do not edit by hand.',
			steam: { known: [...new Set([...known, ...seen.filter((id) => !heldIds.has(id))])].sort() },
			global: global
				.map((p) => (heldKinds.has('global notes changed') && heldIds.has(String(p.id)) ? manifest?.global?.find((x) => x.id === p.id) : p))
				.filter(Boolean),
			dataHead: heldKinds.has('new client data') ? manifest?.dataHead : head,
		};
		mkdirSync(dirname(MANIFEST), { recursive: true });
		writeFileSync(MANIFEST, JSON.stringify(record, null, 1) + '\n');
		console.log('wrote upstream/manifest.json');
		return 0;
	}
	return diffs.length ? 1 : 0;
}

main().then(
	(code) => process.exit(code),
	(e) => {
		console.log(`check not made: ${e.message}`);
		process.exit(2);
	}
);
