// The counts in the home pages' table "Sections", compared with records/.
// The home pages are written by hand, so a count stays behind when a record set grows; this check
// fails with the page, the row and the number the records give. check-dist.mjs calls it; it also
// runs alone, without a build: `node scripts/check-home-counts.mjs`.
//
// Each row is found by the page it links (characters, ...) and its second cell must match
// the form below for its language. A row reworded on purpose: change its form here in the same commit.

import { readFileSync, readdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { LOCALES } from '../src/lib/site.mjs';

const ROOT = fileURLToPath(new URL('../', import.meta.url));
const json = (rel) => JSON.parse(readFileSync(ROOT + rel, 'utf8'));

// Placeholders: {name} one number (1.0 is one number), {name*} a list of numbers, {s} an optional plural "s".
const FORMS = {
	characters: {
		en: '{total} up to version {latest}, not counting the protagonist',
		'zh-tw': '至 {latest} 版共 {total} 名，不含主角',
		'zh-cn': '至 {latest} 版共 {total} 名，不含主角',
		ja: 'バージョン {latest} までに主人公を除き {total} 人',
		ko: '{latest} 버전까지 주인공 제외 {total}명',
	},
	// The weapon types link their pages; a new type changes these forms.
	weapons: {
		en: "{weapons} of {kinds} types up to version {latest}: [Sword](/weapons/sword/), [Polearm](/weapons/polearm/), [Greatsword](/weapons/greatsword/), [Dual Blades](/weapons/dual-blades/), [Whipblade](/weapons/whipblade/), [Katana](/weapons/katana/), [Pistol](/weapons/pistol/), [Dual Pistols](/weapons/dual-pistols/), [Grenade Launcher](/weapons/grenade-launcher/), [Shotgun](/weapons/shotgun/), [Assault Rifle](/weapons/assault-rifle/), [Bow](/weapons/bow/)",
		'zh-tw': "至 {latest} 版共 {kinds} 種類型、{weapons} 把：[單手劍](/zh-tw/weapons/sword/)、[長柄](/zh-tw/weapons/polearm/)、[重劍](/zh-tw/weapons/greatsword/)、[雙刀](/zh-tw/weapons/dual-blades/)、[鞭刃](/zh-tw/weapons/whipblade/)、[太刀](/zh-tw/weapons/katana/)、[手槍](/zh-tw/weapons/pistol/)、[雙槍](/zh-tw/weapons/dual-pistols/)、[榴炮](/zh-tw/weapons/grenade-launcher/)、[霰彈槍](/zh-tw/weapons/shotgun/)、[突擊槍](/zh-tw/weapons/assault-rifle/)、[弓](/zh-tw/weapons/bow/)",
		'zh-cn': "至 {latest} 版共 {kinds} 种类型、{weapons} 把：[单手剑](/zh-cn/weapons/sword/)、[长柄](/zh-cn/weapons/polearm/)、[重剑](/zh-cn/weapons/greatsword/)、[双刀](/zh-cn/weapons/dual-blades/)、[鞭刃](/zh-cn/weapons/whipblade/)、[太刀](/zh-cn/weapons/katana/)、[手枪](/zh-cn/weapons/pistol/)、[双枪](/zh-cn/weapons/dual-pistols/)、[榴炮](/zh-cn/weapons/grenade-launcher/)、[霰弹枪](/zh-cn/weapons/shotgun/)、[突击枪](/zh-cn/weapons/assault-rifle/)、[弓](/zh-cn/weapons/bow/)",
		ja: "バージョン {latest} までに {kinds} タイプ {weapons} 本：[片手剣](/ja/weapons/sword/)、[長柄武器](/ja/weapons/polearm/)、[大剣](/ja/weapons/greatsword/)、[双剣](/ja/weapons/dual-blades/)、[ウィップブレード](/ja/weapons/whipblade/)、[太刀](/ja/weapons/katana/)、[ピストル](/ja/weapons/pistol/)、[デュアルガン](/ja/weapons/dual-pistols/)、[ランチャー](/ja/weapons/grenade-launcher/)、[ショットガン](/ja/weapons/shotgun/)、[ライフル](/ja/weapons/assault-rifle/)、[弓](/ja/weapons/bow/)",
		ko: "{latest} 버전까지 {kinds}개 유형, {weapons}개: [한손검](/ko/weapons/sword/), [장병기](/ko/weapons/polearm/), [대검](/ko/weapons/greatsword/), [쌍도](/ko/weapons/dual-blades/), [칼날 채찍](/ko/weapons/whipblade/), [대도](/ko/weapons/katana/), [권총](/ko/weapons/pistol/), [쌍권총](/ko/weapons/dual-pistols/), [핸드 캐논](/ko/weapons/grenade-launcher/), [산탄총](/ko/weapons/shotgun/), [돌격소총](/ko/weapons/assault-rifle/), [활](/ko/weapons/bow/)",
	},
	versions: {
		en: '{versions} versions, 1.0 to {latest}',
		'zh-tw': '1.0 至 {latest} 版，共 {versions} 個',
		'zh-cn': '1.0 至 {latest} 版，共 {versions} 个',
		ja: '1.0 から {latest} まで {versions} 個',
		ko: '1.0부터 {latest}까지 {versions}개',
	},
	community: {
		en: 'Guides to {guided} characters from {videos} videos',
		'zh-tw': '{videos} 部影片對 {guided} 名角色的攻略',
		'zh-cn': '{videos} 部视频对 {guided} 名角色的攻略',
		ja: '動画{videos}本によるキャラクター{guided}人の攻略',
		ko: '영상 {videos}편의 캐릭터 {guided}명 공략',
	},
};

const byVersion = (a, b) => {
	const [x, y] = [a, b].map((v) => v.split('.').map(Number));
	return x[0] - y[0] || x[1] - y[1];
};


/** What each placeholder should hold, with the record it comes from. */
function expected() {
	const characters = readdirSync(ROOT + 'records/characters').filter((f) => f.endsWith('.json'));
	const weapons = readdirSync(ROOT + 'records/weapons').filter((f) => f.endsWith('.json')).map((f) => json('records/weapons/' + f));
	const versions = Object.keys(json('records/released.json').versions).map((v) => v.split('.').map(Number));
	versions.sort((x, y) => x[0] - y[0] || x[1] - y[1]);
	// Community: as build_community.py selects them — sources that carry a claim, on a released
	// character, and of each character only those at its newest version.
	const sources = json('records/community/sources.json').sources;
	const claimed = new Set(json('records/community/claims.json').claims.map((c) => c.source));
	const slugs = new Set(characters.map((f) => f.replace(/\.json$/, '')));
	const bySubject = new Map();
	for (const s of sources) {
		if (!claimed.has(s.id) || !slugs.has(s.subject)) continue;
		bySubject.set(s.subject, [...(bySubject.get(s.subject) || []), s]);
	}
	const shown = [...bySubject.values()].flatMap((list) => {
		const top = list.map((s) => s.version).sort(byVersion).at(-1);
		return list.filter((s) => s.version === top);
	});
	return {
		guided: { value: bySubject.size, from: 'records/community/sources.json (characters with a guide)' },
		videos: { value: new Set(shown.map((s) => s.url)).size, from: 'records/community/sources.json (videos shown: one per URL)' },
		total: { value: characters.length, from: 'records/characters/*.json' },
		latest: { value: versions.at(-1).join('.'), from: 'records/released.json (latest version)' },
		versions: { value: versions.length, from: 'records/released.json (versions)' },
		weapons: { value: weapons.length, from: 'records/weapons/*.json' },
		kinds: { value: new Set(weapons.map((w) => w.type['zh-CN'])).size, from: 'records/weapons/*.json (weapon types)' },
	};
}

const escape = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
function formRegex(form) {
	const names = [];
	const source = form.split(/(\{[a-zA-Z]+\*?\})/).map((part) => {
		const m = part.match(/^\{([a-zA-Z]+)(\*?)\}$/);
		if (!m) return escape(part);
		if (m[1] === 's') return 's?';
		names.push({ name: m[1], list: Boolean(m[2]) });
		return m[2] ? '(.+?)' : '(\\d+(?:\\.\\d+)?)';
	}).join('');
	return { re: new RegExp(`^${source}$`), names };
}

const show = (v) => (Array.isArray(v) ? v.join(', ') : String(v));

/** Compare each language's home-page counts with records/; report through fail(page, message). */
export function checkHomeCounts(fail) {
	const want = expected();
	for (const { dir } of LOCALES) {
		const lang = dir || 'en';
		const page = dir ? `${dir}/index` : 'index';
		const prefix = dir ? `/${dir}/` : '/';
		const text = readFileSync(ROOT + `src/content/docs/${dir ? dir + '/' : ''}index.md`, 'utf8');
		for (const [target, forms] of Object.entries(FORMS)) {
			const link = `](${prefix}${target}/)`;
			const row = text.split('\n').find((l) => l.startsWith('| [') && l.split('|')[1].includes(link));
			if (!row) {
				fail(page, `home counts: no table row starts with a link to ${prefix}${target}/`);
				continue;
			}
			const cell = row.split('|')[2].trim();
			const { re, names } = formRegex(forms[lang]);
			const m = cell.match(re);
			if (!m) {
				fail(page, `home counts: the ${target} row reads "${cell}", not the form "${forms[lang]}" that scripts/check-home-counts.mjs reads; reword the cell or change its form there`);
				continue;
			}
			names.forEach(({ name, list }, i) => {
				const got = list ? (m[i + 1].match(/\d+/g) || []).map(Number) : m[i + 1];
				const { value, from } = want[name];
				if (show(got) !== show(value)) fail(page, `home counts: the ${target} row says ${show(got)} for {${name}}; ${from} gives ${show(value)}`);
			});
		}
	}
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
	const failures = [];
	checkHomeCounts((page, message) => failures.push(`${page}: ${message}`));
	if (failures.length) {
		console.error(`FAIL: ${failures.length} home-page count(s) differ from records/\n` + failures.map((f) => '- ' + f).join('\n'));
		process.exit(1);
	}
	console.log("PASS: the home pages' counts match records/ in every language.");
}
