// Run with node --test after pnpm build.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import test from 'node:test';
import { JSDOM } from 'jsdom';
import { withBase } from '../../src/lib/site.mjs';

const page = (id) => JSDOM.fragment(readFileSync(new URL(`../../dist/${id}/index.html`, import.meta.url), 'utf8'));
const index = withBase('/community/');
const links = (doc) => [...doc.querySelectorAll('nav.sidebar a')].map((a) => a.getAttribute('href')).filter((href) => href.startsWith(index));

test('new guides cannot push the Aurora Express answer past the first 5,000 characters', () => {
	// The full-body check counts even collapsed sidebar groups. No other guide belongs there.
	assert.deepEqual(links(page('story/the-mystery-of-the-aurora-express')), [index]);
	const guide = page('community/fina');
	assert.deepEqual(links(guide), [index, index + 'fina/']);
	assert.equal(guide.querySelector('nav.sidebar a[aria-current="page"]')?.getAttribute('href'), index + 'fina/');

	const listing = page('community');
	assert.deepEqual(links(listing), [index]);
	const slugs = JSON.parse(readFileSync(new URL('../../src/community-guides.json', import.meta.url)));
	for (const slug of slugs) assert.ok(listing.querySelector(`main a[href="${index}${slug}/"]`), slug);
});
