"""Write the `wedges` map of records/released.json: every Demon Wedge of the client data that may be
listed, with its version.

A wedge of the data's `版本` 1.0, the global launch, which no notice lists item by item, takes that
version (`versionFrom: client`). A later wedge is listed when the "New Demon Wedges" section of a
notice of its version (cache/steam-news.json; see pipeline/release_weapons.py for how a post is
dated) names it: by its English full name (series and name), on a wedge or a blueprint line, with
"·", "–" and "-" taken as one separator and a space between series and name (the client joins
"Fengshi Type Ⅲ" and "Tracking Mode" without one); or by its name alone where the name is a whole
item of a list (after "[", ":", ";" or ",", before "]", ";", "," or the end of a line) and no other
wedge has it. Where the notice gives an element right after the name, it must be
the wedge's. A wedge of UNNAMED, which the owner chose to list although no notice names it, takes
the data's `版本` and is marked `unnamed`.

Held out whatever the notices say, and printed:
- green quality: no client string names it;
- a wedge without effect text whose bonus has a key with no client name in English, Japanese and
  Korean, other than the six element ATK keys, whose names the client gives inside its own
  sentences ("+1% Pyro ATK"; owner, 2026-12-11);
- a wedge with the bonus 减伤: the client names it "Damage Taken" (受到傷害, 被ダメージ), which does not
  say whether its value raises or lowers the damage taken (agent, 2026-12-11).

Run after a new version lands, before pipeline/build_records.py; review the printed lines.
Usage: python3 -I pipeline/release_wedges.py
"""
import datetime
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from release_weapons import news, vkey  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
# Wedges no notice names that are listed all the same (owner, 2026-12-11).
UNNAMED = {52013: "Cerberus's Focus – Impact", 56114: "Siren's Wings·Inspo·Rage (Umbro)", 103003: "Fenrir's Savage Cleave",
           # The same case, found by this script's stricter reading: the notices name another series's
           # Focus·Celerity, Changeling's Rage only as Lumino, and Changeling's and Siren's Resolve without
           # Pyro before 1.6 (the 1.6 notice gives "Resolve [Pyro]" with no series).
           52010: "Cerberus's Focus – Celerity", 56113: "Changeling's Rage (Umbro)", 56131: "Changeling's Resolve (Pyro)",
           56132: "Siren's Wings·Inspo·Resolve (Pyro)"}
# Bonus keys whose client name is given only inside a sentence ("+1% Pyro ATK"): accepted (owner, 2026-12-11).
ELEMENT_ATK = {'光属性攻击', '暗属性攻击', '水属性攻击', '火属性攻击', '雷属性攻击', '风属性攻击'}
ELEMENTS = {'光': 'Lumino', '暗': 'Umbro', '水': 'Hydro', '火': 'Pyro', '雷': 'Electro', '风': 'Anemo'}


def norm(s):
    s = s.replace('‍', '').replace('’', "'").lower()
    s = re.sub(r'\s*[·•–\-]\s*', ' · ', s)
    return re.sub(r'\s+', ' ', s).strip()


def section(text):
    m = re.search(r'(?i)new demon wedges', text)
    if not m:
        return ''
    rest = text[m.end():]
    # The section ends at the next heading; "Changes to Demon Wedge Acquisition" names older wedges.
    return re.split(r'(?i)changes to demon wedge acquisition|◆\s*new (?!demon)|※\s*new (?!demon)', rest)[0]


def main():
    pin = json.loads((ROOT / 'records/pins.json').read_text('utf-8'))['dna-builder']
    base = ROOT / 'cache/dna-builder' / pin['commit']
    wedges = json.loads((base / 'mod.json').read_text('utf-8'))
    tables = {t: json.loads((base / f'translations-{t}.json').read_text('utf-8')) for t in ['En', 'Ja', 'Ko']}
    en = tables['En']
    path = ROOT / 'records/released.json'
    released = json.loads(path.read_text('utf-8'))
    versions = sorted(released['versions'], key=vkey)
    dates = {v: datetime.date.fromisoformat(released['versions'][v]['notice']['date']) for v in versions}

    def version_of_post(day):
        past = [v for v in versions if dates[v] <= day + datetime.timedelta(days=5)]
        return past[-1] if past else None

    by_version = {}
    for p in news():
        s = section(p['text'])
        if s:
            by_version.setdefault(version_of_post(p['day']), []).append(norm(s))
    full = {w['id']: norm(en.get(w['系列'], '').strip() + ' ' + en.get(w['名称'], '')) for w in wedges}
    name_owners = {}
    for w in wedges:
        name_owners.setdefault(norm(en.get(w['名称'], '')), set()).add(w['系列'])
    labelled = lambda k: all(k in tables[t] for t in tables)

    def named(w, text):
        elem = ELEMENTS.get(w.get('属性'), '').lower()
        name = norm(en.get(w['名称'], ''))
        forms = [re.escape(full[w['id']]) + r'(?![a-z])']
        if len(name_owners[name]) == 1:
            forms.append(r'(?<=[\[:;,])\s*' + re.escape(name) + r'(?=\s*(?:[\];,]|\[/p\]|$))')
        for f in forms:
            for m in re.finditer(f, text, re.M):
                after = re.match(r'\s*[\[(]\s*(lumino|umbro|hydro|pyro|electro|anemo)\s*[\])]', text[m.end():])
                if not after or not elem or after.group(1) == elem:
                    return True
        return False

    out, left = {}, []
    for w in sorted(wedges, key=lambda w: w['id']):
        data_v = w['版本']
        why = None
        if w['品质'] == '绿':
            why = 'green quality has no client name'
        elif '减伤' in (w.get('加成') or {}):
            why = 'bonus 减伤: its sign is not settled by the client name "Damage Taken"'
        elif '效果' not in w and any(not labelled(k) and k not in ELEMENT_ATK for k in w.get('加成', {})):
            why = 'bonus without a client name: ' + ', '.join(k for k in w['加成'] if not labelled(k))
        elif w['id'] in UNNAMED:
            rec = {'version': data_v, 'versionFrom': 'client', 'unnamed': True}
        elif data_v == '1.0':
            rec = {'version': data_v, 'versionFrom': 'client'}
        elif any(named(w, s) for s in by_version.get(data_v, [])):
            rec = {'version': data_v}
        else:
            elsewhere = sorted((v for v, ss in by_version.items() if v and any(named(w, s) for s in ss)), key=vkey)
            why = f'not named by the {data_v} notice' + (f' (named by {", ".join(elsewhere)})' if elsewhere else '')
        if why:
            left.append((w['id'], w['系列'], w['名称'], w['品质'], w.get('属性') or '', data_v, why))
            continue
        out[str(w['id'])] = rec
    released['wedges'] = out
    path.write_text(json.dumps(released, ensure_ascii=False, indent=1) + '\n', 'utf-8')
    print(f'{len(out)} of {len(wedges)} Demon Wedges released', file=sys.stderr)
    for row in left:
        print('left out:', *row, file=sys.stderr)


if __name__ == '__main__':
    main()
