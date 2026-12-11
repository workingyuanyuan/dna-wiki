// Read the data array of one dna-builder `*.data.ts` file as JSON, without running the file.
// Only the literal `const t: T[] = [ ... ]` is read: the patch functions after it (values the
// tool's author derives) are left out. Usage: node pipeline/read_ts.mjs <file.data.ts> [name]
// prints JSON on stdout. `name` picks another top-level `const <name> ... = [` or `= {` literal.
import { readFileSync } from 'node:fs';

const [file, name = 't'] = process.argv.slice(2);
const src = readFileSync(file, 'utf8');
const head = new RegExp(`^(?:export )?const ${name}(?:: [^=]+)? = ([\\[{])`, 'm').exec(src);
if (!head) throw new Error(`${file}: no literal named ${name}`);
let i = head.index + head[0].length - 1;
const open = src[i];
const close = open === '[' ? ']' : '}';
let depth = 0;
let str = null;
let j = i;
for (; j < src.length; j++) {
	const c = src[j];
	if (str) {
		if (c === '\\') j++;
		else if (c === str) str = null;
		continue;
	}
	if (c === '"' || c === "'" || c === '`') str = c;
	else if (c === '/' && src[j + 1] === '/') j = src.indexOf('\n', j);
	else if (c === '[' || c === '{') depth++;
	else if (c === ']' || c === '}') {
		depth--;
		if (depth === 0) break;
	}
}
const literal = src.slice(i, j + 1);
// Strings of all three quote kinds are blanked before the check, so a word such as "function" inside
// game text is not taken for code; a template string that interpolates (`${`) is code.
const strings = /"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*'|`(?:[^`\\]|\\.)*`/g;
if ((literal.match(strings) || []).some((s) => s[0] === '`' && s.includes('${'))) throw new Error(`${file}: literal holds code`);
if (/=>|\bfunction\b|`/.test(literal.replace(strings, '""'))) throw new Error(`${file}: literal holds code`);
// The literal is plain data (strings, numbers, arrays, objects); evaluate it in an empty scope.
const value = new Function(`"use strict"; return (${literal});`)();
process.stdout.write(JSON.stringify(value));
