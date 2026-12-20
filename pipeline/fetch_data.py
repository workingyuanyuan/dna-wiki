"""Fetch the pinned data files of records/pins.json into cache/ and read each as JSON.

Only the files the pin lists, at the pinned commit (never a branch). Each `.data.ts` file is
read by pipeline/read_ts.mjs, which takes the plain data literal and leaves out the patch
functions the tool's author adds after it. Output: cache/dna-builder/<commit>/<stem>.json, and
for translations.data.ts one file per language (translations-<Tc|En|Ja|Ko>.json), each a map from
the client's Simplified Chinese string to that language's string. A file with several literals
(LITERALS) gives one JSON file per literal; the text tables of charext, charvoice and quest are keyed
by row id (`<id>`, `<id>#<field>`), and their Jp and Kr tables are written as -Ja and -Ko. Nothing in
cache/ is committed.

Usage: python3 -I pipeline/fetch_data.py
"""
import json
import pathlib
import subprocess
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
LANGS = ['Tc', 'En', 'Ja', 'Ko']
# The tool's own language codes for the text tables of archives, voices and the story.
TABLE_LANGS = [('Tc', 'Tc'), ('En', 'En'), ('Jp', 'Ja'), ('Kr', 'Ko')]
# Literals read from a file other than `t`: (literal name, output file). Every other literal of a file
# (the tool's helpers, `mock` test dummies in monster.data.ts, the rewards of each Abyss season) is not read.
LITERALS = {
    'translations': [(f'translations{l}', f'translations-{l}.json') for l in LANGS],
    'monster': [('monsterData', 'monster.json')],
    'pet': [('t', 'pet.json'), ('petEntrys', 'petEntrys.json'), ('petToEntey', 'petToEntey.json')],
    # Read only for the start of each Abyss season and its enemies (pipeline/release_lore.py); no page shows it.
    'abyss': [('abyssDungeons', 'abyss.json')],
    'charext': [('charExtData', 'charext.json'), ('charExtraExcelWeapon', 'extra-weapons.json')]
               + [(f'charExtText{a}', f'charext-{b}.json') for a, b in TABLE_LANGS],
    'charvoice': [('charVoiceData', 'charvoice.json')] + [(f'charVoiceText{a}', f'charvoice-{b}.json') for a, b in TABLE_LANGS],
    'questchain': [('questChainDataRaw', 'questchain.json')],
    'npc': [('npcData', 'npc.json')],
    'quest': [('questData', 'quest.json')] + [(f'questText{a}', f'quest-{b}.json') for a, b in TABLE_LANGS],
}


def main():
    pin = json.loads((ROOT / 'records/pins.json').read_text('utf-8'))['dna-builder']
    out = ROOT / 'cache/dna-builder' / pin['commit']
    out.mkdir(parents=True, exist_ok=True)
    for path in pin['files']:
        stem = pathlib.Path(path).name.removesuffix('.data.ts')
        ts = out / f'{stem}.data.ts'
        if not ts.exists():
            url = f"https://raw.githubusercontent.com/{pin['repo']}/{pin['commit']}/{path}"
            print('fetch', url, file=sys.stderr)
            with urllib.request.urlopen(url, timeout=300) as r:
                ts.write_bytes(r.read())
        names = LITERALS.get(stem, [('t', f'{stem}.json')])
        for name, target in names:
            data = subprocess.run(['node', str(ROOT / 'pipeline/read_ts.mjs'), str(ts), name], check=True, capture_output=True).stdout
            json.loads(data)
            (out / target).write_bytes(data)
            print('wrote', (out / target).relative_to(ROOT), file=sys.stderr)


if __name__ == '__main__':
    main()
