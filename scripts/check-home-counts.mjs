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
	// The Demon Wedge series link their pages; a new series changes these forms.
	'demon-wedges': {
		en: "{wedges} in {series} series up to version {latest}: [Phoenix](/demon-wedges/phoenix/), [Typhon](/demon-wedges/typhon/), [Cerberus](/demon-wedges/cerberus/), [Lilith](/demon-wedges/lilith/), [Eldritch Cerberus](/demon-wedges/eldritch-cerberus/), [Eldritch Lilith](/demon-wedges/eldritch-lilith/), [Pan](/demon-wedges/pan/), [Siren](/demon-wedges/siren/), [Griffin](/demon-wedges/griffin/), [Feathered Serpent](/demon-wedges/feathered-serpent/), [Fenrir](/demon-wedges/fenrir/), [Fafnir](/demon-wedges/fafnir/), [Sphinx](/demon-wedges/sphinx/), [Covenanter](/demon-wedges/covenanter/), [Jormungand](/demon-wedges/jormungand/), [Arbiter](/demon-wedges/arbiter/), [Bahamut](/demon-wedges/bahamut/), [Ifrit](/demon-wedges/ifrit/), [Summanus](/demon-wedges/summanus/), [Hastur](/demon-wedges/hastur/), [Helios](/demon-wedges/helios/), [Fengshi Type Ⅲ](/demon-wedges/fengshi-type-iii/), [Filbert](/demon-wedges/filbert/)",
		"zh-tw": "至 {latest} 版共 {series} 個系列、{wedges} 種：[不死鳥](/zh-tw/demon-wedges/phoenix/)、[百首](/zh-tw/demon-wedges/typhon/)、[冥犬](/zh-tw/demon-wedges/cerberus/)、[夜魔](/zh-tw/demon-wedges/lilith/)、[異化冥犬](/zh-tw/demon-wedges/eldritch-cerberus/)、[異化夜魔](/zh-tw/demon-wedges/eldritch-lilith/)、[牧神](/zh-tw/demon-wedges/pan/)、[海妖](/zh-tw/demon-wedges/siren/)、[獅鷲](/zh-tw/demon-wedges/griffin/)、[羽蛇](/zh-tw/demon-wedges/feathered-serpent/)、[囚狼](/zh-tw/demon-wedges/fenrir/)、[邪龍](/zh-tw/demon-wedges/fafnir/)、[人面獅](/zh-tw/demon-wedges/sphinx/)、[契約者](/zh-tw/demon-wedges/covenanter/)、[中庭蛇](/zh-tw/demon-wedges/jormungand/)、[審判者](/zh-tw/demon-wedges/arbiter/)、[巨鯨](/zh-tw/demon-wedges/bahamut/)、[焰靈](/zh-tw/demon-wedges/ifrit/)、[夜使](/zh-tw/demon-wedges/summanus/)、[黃衣](/zh-tw/demon-wedges/hastur/)、[金烏](/zh-tw/demon-wedges/helios/)、[風師叄號](/zh-tw/demon-wedges/fengshi-type-iii/)、[榛子](/zh-tw/demon-wedges/filbert/)",
		"zh-cn": "至 {latest} 版共 {series} 个系列、{wedges} 种：[不死鸟](/zh-cn/demon-wedges/phoenix/)、[百首](/zh-cn/demon-wedges/typhon/)、[冥犬](/zh-cn/demon-wedges/cerberus/)、[夜魔](/zh-cn/demon-wedges/lilith/)、[异化冥犬](/zh-cn/demon-wedges/eldritch-cerberus/)、[异化夜魔](/zh-cn/demon-wedges/eldritch-lilith/)、[牧神](/zh-cn/demon-wedges/pan/)、[海妖](/zh-cn/demon-wedges/siren/)、[狮鹫](/zh-cn/demon-wedges/griffin/)、[羽蛇](/zh-cn/demon-wedges/feathered-serpent/)、[囚狼](/zh-cn/demon-wedges/fenrir/)、[邪龙](/zh-cn/demon-wedges/fafnir/)、[人面狮](/zh-cn/demon-wedges/sphinx/)、[契约者](/zh-cn/demon-wedges/covenanter/)、[中庭蛇](/zh-cn/demon-wedges/jormungand/)、[审判者](/zh-cn/demon-wedges/arbiter/)、[巨鲸](/zh-cn/demon-wedges/bahamut/)、[焰灵](/zh-cn/demon-wedges/ifrit/)、[夜使](/zh-cn/demon-wedges/summanus/)、[黄衣](/zh-cn/demon-wedges/hastur/)、[金乌](/zh-cn/demon-wedges/helios/)、[风师叁号](/zh-cn/demon-wedges/fengshi-type-iii/)、[榛子](/zh-cn/demon-wedges/filbert/)",
		ja: "バージョン {latest} までに {series} シリーズ {wedges} 種：[フェニックス](/ja/demon-wedges/phoenix/)、[ヒュドラ](/ja/demon-wedges/typhon/)、[ケルベロス](/ja/demon-wedges/cerberus/)、[リリス](/ja/demon-wedges/lilith/)、[異化ケルベロス](/ja/demon-wedges/eldritch-cerberus/)、[異化リリス](/ja/demon-wedges/eldritch-lilith/)、[パーン](/ja/demon-wedges/pan/)、[セイレーン](/ja/demon-wedges/siren/)、[グリフォン](/ja/demon-wedges/griffin/)、[ケツァル](/ja/demon-wedges/feathered-serpent/)、[フェンリル](/ja/demon-wedges/fenrir/)、[ファフニール](/ja/demon-wedges/fafnir/)、[スフィンクス](/ja/demon-wedges/sphinx/)、[カヴェナンター](/ja/demon-wedges/covenanter/)、[ヨルムンガンド](/ja/demon-wedges/jormungand/)、[テミス](/ja/demon-wedges/arbiter/)、[バハムート](/ja/demon-wedges/bahamut/)、[イフリート](/ja/demon-wedges/ifrit/)、[スムマーヌス](/ja/demon-wedges/summanus/)、[ハスター](/ja/demon-wedges/hastur/)、[ヘリオス](/ja/demon-wedges/helios/)、[「風神」3号機](/ja/demon-wedges/fengshi-type-iii/)、[ヘーゼルナッツ](/ja/demon-wedges/filbert/)",
		ko: "{latest} 버전까지 {series}개 시리즈, {wedges}종: [불사조](/ko/demon-wedges/phoenix/), [티폰](/ko/demon-wedges/typhon/), [케르베로스](/ko/demon-wedges/cerberus/), [릴리스](/ko/demon-wedges/lilith/), [돌연변이 케르베로스](/ko/demon-wedges/eldritch-cerberus/), [돌연변이 릴리스](/ko/demon-wedges/eldritch-lilith/), [판](/ko/demon-wedges/pan/), [세이렌](/ko/demon-wedges/siren/), [그리핀](/ko/demon-wedges/griffin/), [쿠쿨칸](/ko/demon-wedges/feathered-serpent/), [펜리르](/ko/demon-wedges/fenrir/), [파프니르](/ko/demon-wedges/fafnir/), [스핑크스](/ko/demon-wedges/sphinx/), [메피스토](/ko/demon-wedges/covenanter/), [요르문간드](/ko/demon-wedges/jormungand/), [심판자](/ko/demon-wedges/arbiter/), [바하무트](/ko/demon-wedges/bahamut/), [이프리트](/ko/demon-wedges/ifrit/), [숨마누스](/ko/demon-wedges/summanus/), [하스터](/ko/demon-wedges/hastur/), [금오](/ko/demon-wedges/helios/), [바람의 주인 3호](/ko/demon-wedges/fengshi-type-iii/), [헤이즐넛](/ko/demon-wedges/filbert/)",
	},
	// pipeline/build_lore.py: records/profiles.json, geniemons.json, enemies.json and story.json.
	profiles: {
		en: "Profiles and voice lines of {profiles} characters",
		'zh-tw': "{profiles} 名角色的檔案與語音",
		'zh-cn': "{profiles} 名角色的档案与语音",
		ja: "キャラクター{profiles}人のプロファイルとボイス",
		ko: "캐릭터 {profiles}명의 자료와 음성",
	},
	geniemons: {
		en: "{geniemons} with skills and {inactive} Inactive Geniemons",
		'zh-tw': "有技能的 {geniemons} 隻與失活魔靈 {inactive} 隻",
		'zh-cn': "有技能的 {geniemons} 只与失活魔灵 {inactive} 只",
		ja: "スキルを持つ {geniemons} 体と非活性化ジェネモン {inactive} 体",
		ko: "스킬이 있는 {geniemons}마리와 비활성 마령 {inactive}마리",
	},
	enemies: {
		en: "{enemies}, of which {bosses} are bosses",
		'zh-tw': "{enemies} 名，其中首領 {bosses} 名",
		'zh-cn': "{enemies} 名，其中首领 {bosses} 名",
		ja: "{enemies} 体、うちボス {bosses} 体",
		ko: "{enemies}명, 그중 보스 {bosses}명",
	},
	story: {
		en: "{chains} quest chains with their dialogue",
		'zh-tw': "{chains} 條任務鏈與其對白",
		'zh-cn': "{chains} 条任务链与其对白",
		ja: "クエストチェーン {chains} 本とその会話",
		ko: "퀘스트 체인 {chains}개와 그 대화",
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
	const wedges = readdirSync(ROOT + 'records/wedges').filter((f) => f.endsWith('.json')).map((f) => json('records/wedges/' + f));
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
		wedges: { value: wedges.reduce((n, r) => n + r.rows.length, 0), from: 'records/wedges/*.json (rows)' },
		series: { value: new Set(wedges.map((r) => r.series)).size, from: 'records/wedges/*.json (series)' },
		profiles: { value: json('records/profiles.json').profiles.length, from: 'records/profiles.json' },
		geniemons: { value: json('records/geniemons.json').pages.length, from: 'records/geniemons.json (pages)' },
		inactive: { value: json('records/geniemons.json').inactive.length, from: 'records/geniemons.json (inactive)' },
		enemies: { value: json('records/enemies.json').enemies.length, from: 'records/enemies.json' },
		bosses: { value: json('records/enemies.json').enemies.filter((e) => e.type === 'boss').length, from: 'records/enemies.json (bosses)' },
		chains: { value: json('records/story.json').chains.length, from: 'records/story.json' },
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
