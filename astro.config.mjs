// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import sitemap from '@astrojs/sitemap';
import starlightLinksValidator from 'starlight-links-validator';
import { sitemapOptions } from './src/lib/sitemap.mjs';
import { ORIGIN, BASE, TITLE, DESCRIPTION } from './src/lib/site.mjs';
import { satteri } from '@astrojs/markdown-satteri';
import { hastBase, hastFootnotes } from './src/lib/hast-base.mjs';
import { existsSync, readFileSync } from 'node:fs';
import { anchorLabel } from './src/lib/anchor-label.mjs';

const has = (slug) =>
	[`${slug}.md`, `${slug}/index.md`].some((f) => existsSync(new URL(`./src/content/docs/${f}`, import.meta.url)));
const json = (file, fallback) => {
	const url = new URL(file, import.meta.url);
	return existsSync(url) ? JSON.parse(readFileSync(url, 'utf-8')) : fallback;
};
// Written by pipeline/build_pages.py (character slugs in release order), pipeline/build_sections.py (weapons, versions)
// pipeline/build_wedges.py (Demon Wedges) and pipeline/build_lore.py (Geniemons, story).
const lists = { characters: [], weapons: [], wedges: [], geniemons: [], story: [], versions: [], ...json('./src/sidebar.json', {}) };
// The guide pages of the community section (pipeline/build_community.py writes it).
const guideSlugs = json('./src/community-guides.json', []);
/** Sidebar items for the slugs whose page exists; a group without pages is left out. */
const items = (slugs) => slugs.filter(has).map((slug) => ({ slug }));
const group = (label, translations, slugs, collapsed = false) => {
	const list = items(slugs);
	return list.length ? [{ label, translations, collapsed, items: list }] : [];
};

export default defineConfig({
	site: ORIGIN,
	base: BASE || undefined,
	trailingSlash: 'always',
	// Content links are written without the sub-path; this adds it in the HTML.
	// No smart quotes: story pages show the game's text with its own quote marks.
	markdown: { smartypants: false, processor: satteri({ hastPlugins: [hastBase, hastFootnotes] }) },
	integrations: [
		// Added here so that it takes options; Starlight then leaves its own copy out.
		sitemap(sitemapOptions()),
		starlight({
			tableOfContents: { minHeadingLevel: 2, maxHeadingLevel: 2 },
			title: TITLE,
			description: DESCRIPTION,
			defaultLocale: 'root',
			locales: {
				root: { label: 'English', lang: 'en' },
				'zh-tw': { label: '繁體中文', lang: 'zh-TW' },
				'zh-cn': { label: '简体中文', lang: 'zh-CN' },
				ja: { label: '日本語', lang: 'ja' },
				ko: { label: '한국어', lang: 'ko' },
			},
			sidebar: [
				...group(
					'Characters',
					{ 'zh-TW': '角色', 'zh-CN': '角色', ja: 'キャラクター', ko: '캐릭터' },
					// The profiles index follows the character index; each profile page is linked from it.
					['characters', 'profiles', ...lists.characters.map((s) => `characters/${s}`)],
				),
				// Weapons: the index, then one collapsed group per weapon type, its page first.
				...(has('weapons')
					? [{
						label: 'Weapons',
						translations: { 'zh-TW': '武器', 'zh-CN': '武器', ja: '武器', ko: '무기' },
						collapsed: true,
						items: [
							{ slug: 'weapons' },
							...lists.weapons.flatMap((g) => group(g.label.en, { 'zh-TW': g.label['zh-TW'], 'zh-CN': g.label['zh-CN'], ja: g.label.ja, ko: g.label.ko },
								[`weapons/${g.slug}`, ...g.weapons.map((s) => `weapons/${s}`)], true)),
						],
					}]
					: []),
				// Demon Wedges: the index and the page of each series. The series pages link the wedges: a
				// sidebar of every wedge (245) would push the page text of every page past 5,000 characters.
				...group(
					'Demon Wedges',
					{ 'zh-TW': '魔之楔', 'zh-CN': '魔之楔', ja: '魔の楔', ko: '악마의 쐐기' },
					['demon-wedges', ...lists.wedges.map((g) => `demon-wedges/${g.slug}`)],
					true,
				),
				// Geniemons, enemies and story: each index alone; the index links the pages.
				...group('Geniemons', { 'zh-TW': '魔靈', 'zh-CN': '魔灵', ja: 'ジェネモン', ko: '마령' }, ['geniemons'], true),
				...group('Enemies', { 'zh-TW': '敵人', 'zh-CN': '敌人', ja: '敵', ko: '적' }, ['enemies'], true),
				...group('Story', { 'zh-TW': '劇情', 'zh-CN': '剧情', ja: 'ストーリー', ko: '스토리' }, ['story'], true),
				// A single page, not a group: the header (SiteTitle.astro) lists groups only.
				...items(['systems/controls', 'systems/combat']),
				...group(
					'Versions',
					{ 'zh-TW': '版本', 'zh-CN': '版本', ja: 'バージョン', ko: '버전' },
					['versions', ...lists.versions.map((s) => `versions/${s}`)],
					true,
				),
				...group(
					'Community guides',
					{ 'zh-TW': '社群攻略', 'zh-CN': '社群攻略', ja: 'コミュニティ攻略', ko: '커뮤니티 공략' },
					['community', ...guideSlugs.map((s) => `community/${s}`)],
				),
			],
			customCss: [
				'@fontsource-variable/source-sans-3/index.css',
				'@fontsource/barlow-semi-condensed/500.css',
				'@fontsource/barlow-semi-condensed/600.css',
				'@fontsource/barlow-condensed/500.css',
				'@fontsource/noto-serif/700.css',
				'@fontsource/noto-serif-tc/700.css',
				'@fontsource/noto-serif-sc/700.css',
				'@fontsource/noto-serif-jp/700.css',
				'@fontsource/noto-serif-kr/700.css',
				'./src/styles/dna.css',
			],
			components: {
				// Three overrides: the site name with its links, the answer above the body with the page notes after it, and the theme buttons.
				SiteTitle: './src/components/SiteTitle.astro',
				MarkdownContent: './src/components/MarkdownContent.astro',
				ThemeSelect: './src/components/ThemeSelect.astro',
			},
			routeMiddleware: './src/routeData.ts',
			credits: false,
			pagination: false,
			expressiveCode: {
				themes: ['night-owl', 'github-light'],
				// `patch` gets diff colours but keeps the literal +/- in the page text.
				// The `diff` language is not used: Expressive Code draws its +/- with CSS,
				// so an agent reading the HTML would not see which lines were added or removed.
				shiki: { langAlias: { patch: 'diff' } },
				styleOverrides: { borderRadius: '0', borderWidth: '1px', frames: { shadowColor: 'transparent' } },
			},
			plugins: [
				starlightLinksValidator({
					exclude: ['/**/*.md', '/*.md', '/llms.txt', '/**/llms.txt', '/index.json', '/**/index.json', '/**/art/**'],
				}),
			],
		}),
		// After Starlight: moves the heading anchor's hidden label to aria-label.
		anchorLabel(),
	],
});
