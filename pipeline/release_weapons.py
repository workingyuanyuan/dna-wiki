"""Write the `weapons` map of records/released.json: every weapon of the client data that an
official notice dates, with its version.

Each update notice on Steam (app 3950020; cache/steam-news.json, fetched when absent, not committed)
has a "New Weapons" section. A weapon that such a section names, by its English client name or as
"<type> – <name>", came in the version of that notice: the version whose date is at most five days
after the post (notes are posted up to four days before the update). Where that version differs
from the data's `版本`, the notice wins and `dataVersion` keeps the data's. A weapon no section names
comes from the data's `版本` when it is 1.0, the global launch, which no notice lists item by item
(`versionFrom: client`), or when the notice of that version names it elsewhere. A weapon of
UNNAMED, which the owner chose to list although no notice names it, takes the data's `版本` and is
marked `unnamed`. Any other weapon stays out (fail closed) and is printed.

Run after a new version lands, before pipeline/build_records.py; review the printed lines.
Usage: python3 -I pipeline/release_weapons.py
"""
import datetime
import json
import pathlib
import re
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
# Weapons no notice names that are listed all the same (owner, 2026-12-11): id -> why.
UNNAMED = {20599: 'Thorned Requiem: a creator uses it in the game in the 1.4 Flora guide (records/community)'}
NEWS = 'https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3950020&count=100&format=json'


def vkey(v):
    return tuple(int(x) for x in v.split('.'))


def news():
    path = ROOT / 'cache/steam-news.json'
    if not path.exists():
        print('fetch', NEWS, file=sys.stderr)
        with urllib.request.urlopen(NEWS, timeout=120) as r:
            path.write_bytes(r.read())
    out = []
    for it in json.loads(path.read_text('utf-8'))['appnews']['newsitems']:
        # Steam's BBCode escapes the square brackets around names (\[Name\]); dashes vary.
        text = re.sub(r'\\([\[\]])', r'\1', it['contents']).replace(' - ', ' – ')
        day = datetime.datetime.fromtimestamp(it['date'], datetime.timezone(datetime.timedelta(hours=8))).date()
        m = re.search(r'(?i)new weapons?\b', text)
        # The section runs to the next heading of the notice (※ … ※ or ◆ … ◆ after a blank stretch).
        section = re.split(r'※\s*NEW (?!WEAPON)|◆\s*New (?!Weapon)|※New (?!Weapon)', text[m.end():])[0] if m else ''
        out.append({'gid': it['gid'], 'day': day, 'text': text, 'section': section})
    return out


def forms(name):
    """The ways a notice writes a weapon: its name, or "<type> – <name>" for "<name> – <type>"."""
    out = [name]
    if ' – ' in name:
        a, b = name.rsplit(' – ', 1)
        out.append(f'{b} – {a}')
    return out


# Exceptions to availability at maintenance, transcribed from New Weapons.
# A shop date need not be the day the weapon itself became usable.
LATER = {
    '1.1': ('2026-01-20', [20510, 10208]),
    '1.2': ('2026-03-10', [10203, 20505]),
    '1.3': (None, [20512, 20406]),
    '1.4': (None, [20302, 20511]),
    '1.5': ('2026-08-18', [10209, 10399]),
    '1.6': ('2026-09-29', [10505, 20298]),
    '1.7': ('2026-11-10', [20605, 10199]),
    '1.8': ('2026-12-22', [20307, 10699]),
}


def availability(wid, rec):
    version = rec['version']
    if rec.get('unnamed'):
        return
    if version in ('1.3', '1.4'):
        rec['part'] = 'II' if wid in LATER[version][1] else 'I'
    if version in LATER and wid in LATER[version][1] and LATER[version][0]:
        rec['availability'] = {
            'date': LATER[version][0],
            'timing': 'update' if version == '1.1' else 'server10',
            'item': 'blueprint' if wid in (10399, 10199, 10699) else 'shop' if wid == 20298 else 'weapon',
        }
    if wid == 20407:
        rec['noticeName'] = "Fledgling's Plume"


def main():
    pin = json.loads((ROOT / 'records/pins.json').read_text('utf-8'))['dna-builder']
    base = ROOT / 'cache/dna-builder' / pin['commit']
    weapons = json.loads((base / 'weapon.json').read_text('utf-8'))
    en = json.loads((base / 'translations-En.json').read_text('utf-8'))
    path = ROOT / 'records/released.json'
    released = json.loads(path.read_text('utf-8'))
    versions = sorted(released['versions'], key=vkey)
    dates = {v: datetime.date.fromisoformat(released['versions'][v]['notice']['date']) for v in versions}
    posts = news()

    def version_of_post(day):
        past = [v for v in versions if dates[v] <= day + datetime.timedelta(days=5)]
        return past[-1] if past else None

    def notice_text(v):
        gid = released['versions'][v]['notice']['url'].rstrip('/').rsplit('/', 1)[-1]
        hit = [p for p in posts if p['gid'] == gid]
        if not hit:
            sys.exit(f'the notice of {v} ({gid}) is not in cache/steam-news.json: delete the file to fetch it again')
        return hit[0]['text']

    out, left = {}, []
    for w in sorted(weapons, key=lambda w: w['id']):
        data_v = w['版本']
        name = (en.get(w['名称']) or '').replace('\u200d', '').strip()
        named = sorted({version_of_post(p['day']) for p in posts if p['section'] and name and any(f in p['section'] for f in forms(name))} - {None}, key=vkey)
        if named:
            rec = {'version': named[0]}
            if named[0] != data_v:
                rec['dataVersion'] = data_v
                print(f'notice and data differ: {w["id"]} {name}: notice {named[0]}, data {data_v}', file=sys.stderr)
        elif w['id'] in UNNAMED:
            rec = {'version': data_v, 'versionFrom': 'client', 'unnamed': True}
        elif data_v == '1.0':
            rec = {'version': data_v, 'versionFrom': 'client'}
        elif data_v in released['versions'] and name and any(f in notice_text(data_v) for f in forms(name)):
            rec = {'version': data_v}
        else:
            left.append((w['id'], w['名称'], name, data_v, 'named by no notice'))
            continue
        availability(w['id'], rec)
        out[str(w['id'])] = rec
    released['weapons'] = out
    path.write_text(json.dumps(released, ensure_ascii=False, indent=1) + '\n', 'utf-8')
    print(f'{len(out)} weapons released', file=sys.stderr)
    for row in left:
        print('left out:', *row, file=sys.stderr)


if __name__ == '__main__':
    main()
