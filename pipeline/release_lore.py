"""Write the `enemies`, `geniemons` and `story` maps of records/released.json: what may be listed,
each with the evidence that it is in the game.

No version notice lists new enemies or Geniemons, and the client data carries entries that are not
in the game yet (enemies named "【远期待包装】" or with no English name), so an entry of the data is
listed only with evidence from outside the data's own lists (fail closed):

- Enemies: an entry of the in-game bestiary (`source` holds `gallery`) whose name has client text in
  every language and is not a placeholder, and that a Steam notice names (its English client name),
  that GameWith's 1.0 Story Bosses List names (GAMEWITH_BOSSES), or that fights in an Abyss season
  whose start (`st` of abyss.data.ts) is before TODAY.
- Geniemons: a kind (the name without the 奇迹/锐意/闪亮/梦幻/灿烂 prefix and the ·trait suffix) is
  listed when a Steam notice names one of its names, or GameWith's 1.0 Geniemon list names the kind
  (GAMEWITH_GENIEMONS).
- Story: a quest chain that a Steam notice names (its English client name), unless it has a
  `startTime` (an event's story).

Everything left out is printed. Run after pipeline/fetch_data.py, before pipeline/build_lore.py.
Usage: python3 -I pipeline/release_lore.py
"""
import datetime
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TODAY = '2026-12-10'
# GameWith, read 2026-12-11 (robots.txt allows every agent; only the names are used, no text):
# "Story Bosses List" and "Geniemon Pet Map Location & Upgrade Guide", both last updated 2025-12-03 (version 1.0).
GAMEWITH_BOSSES_URL = 'https://gamewith.net/duetnightabyss/71352'
GAMEWITH_BOSSES = ['Sibylle', 'Crystalophile', 'The Eclosioner', 'Battle Maven', 'The Warden of the Inferno', 'The Devourer',
                   'Beast From the Snowfield']
GAMEWITH_GENIEMONS_URL = 'https://gamewith.net/duetnightabyss/71209'
GAMEWITH_GENIEMONS = ['Anemelf', 'Dandemeow', 'Shroomie', 'Electrelf', 'Catizz', 'Cubolt', 'Hydrelf', 'Bunniva', 'Dripplet', 'Lumi',
                      'Ballbee', 'Bro Boxie', 'Healing Drone', 'Magnetix Drone', 'Jellomon', 'Mr Goodnight', 'Pearabbit', 'Pyrelf',
                      'Pyrootail', 'Zippyro', 'Umbrelf', 'Nebuthis', 'Equinex']
PREFIX = re.compile(r'^(奇迹|锐意|闪亮|梦幻|灿烂)')
LANGS = ['Tc', 'En', 'Ja', 'Ko']


def kind_of(name):
    """The Geniemon kind of a client name: without its grade prefix and its ·trait suffix."""
    return PREFIX.sub('', name).split('·')[0]


def placeholder(name, en):
    return '【' in name or not re.search(r'[一-鿿]', name) or not en or en.startswith('Mon_Name_') or not re.search(r'[A-Za-z]', en)


def notices():
    items = json.loads((ROOT / 'cache/steam-news.json').read_text('utf-8'))['appnews']['newsitems']
    out = []
    for it in sorted(items, key=lambda i: i['date']):
        text = re.sub(r'\[/?[a-z0-9]+[^\]]*\]|\\', '', it['contents'])
        date = datetime.datetime.fromtimestamp(it['date'], datetime.timezone(datetime.timedelta(hours=8))).date().isoformat()
        out.append(({'title': it['title'], 'url': it['url'] if it['url'].startswith('https://store.steampowered.com/') else
                     f"https://store.steampowered.com/news/app/3950020/view/{it['gid']}", 'date': date}, text))
    return out


def named(news, en):
    """The first notice whose text names `en` as a whole phrase."""
    if not en or len(en) < 4:
        return None
    pat = re.compile(r'(?<![A-Za-z])' + re.escape(en) + r'(?![A-Za-z])')
    return next((n for n, text in news if pat.search(text)), None)


def main():
    pin = json.loads((ROOT / 'records/pins.json').read_text('utf-8'))['dna-builder']
    cache = ROOT / 'cache/dna-builder' / pin['commit']
    load = lambda name: json.loads((cache / name).read_text('utf-8'))  # noqa: E731
    tr = {l: load(f'translations-{l}.json') for l in LANGS}
    news = notices()
    released = json.loads((ROOT / 'records/released.json').read_text('utf-8'))

    # Enemies.
    monsters = load('monster.json')
    byid = {m['id']: m for m in monsters}
    started = set()
    for d in load('abyss.json'):
        st = d.get('st')
        if st and datetime.datetime.fromtimestamp(st, datetime.timezone.utc).date().isoformat() < TODAY:
            started.update(byid[i]['n'] for i in d.get('m', []) if i in byid)
    enemies, held = {}, []
    for name in dict.fromkeys(m['n'] for m in monsters if 'gallery' in m.get('source', [])):
        en = tr['En'].get(name, '')
        if placeholder(name, en) or any(name not in tr[l] for l in ('En', 'Ja', 'Ko')):
            held.append((name, en, 'placeholder or no client text in every language'))
            continue
        bare = en.strip('"“”')
        notice = named(news, bare)
        if notice:
            enemies[name] = {'by': 'notice', 'notice': notice}
        elif bare in GAMEWITH_BOSSES:
            enemies[name] = {'by': 'secondary', 'url': GAMEWITH_BOSSES_URL}
        elif name in started:
            enemies[name] = {'by': 'abyss'}
        else:
            held.append((name, en, 'no evidence'))
    for h in held:
        print('enemy held:', *h, file=sys.stderr)

    # Geniemons, by kind.
    kinds = {}
    for p in load('pet.json'):
        kinds.setdefault(kind_of(p['名称']), []).append(p['名称'])
    geniemons = {}
    for kind, names in kinds.items():
        ens = [tr['En'].get(n, '') for n in dict.fromkeys(names)]
        notice = next((x for x in (named(news, e) for e in ens) if x), None)
        gw = next((g for g in GAMEWITH_GENIEMONS for e in ens if re.search(r'(?<![A-Za-z])' + re.escape(g) + r'(?![A-Za-z])', e)), None)
        if notice:
            geniemons[kind] = {'by': 'notice', 'notice': notice}
        elif gw:
            geniemons[kind] = {'by': 'secondary', 'url': GAMEWITH_GENIEMONS_URL, 'name': gw}
        else:
            print('geniemon held:', kind, ens, file=sys.stderr)

    # Story: the quest chains a notice names.
    story = {}
    for c in load('questchain.json'):
        en = tr['En'].get(c['name'], '')
        notice = named(news, en) if len(en) >= 5 else None
        if not notice:
            continue
        if c.get('startTime'):
            print('story held (event):', c['id'], c['name'], en, file=sys.stderr)
            continue
        story[str(c['id'])] = {'notice': notice}

    released['enemies'] = enemies
    released['geniemons'] = geniemons
    released['story'] = story
    about = released['_about']
    extra = (' `enemies`, `geniemons` and `story` are written by pipeline/release_lore.py: an enemy or Geniemon kind of the'
             ' client data with evidence that it is in the game (a notice, a secondary source, or an Abyss season that has'
             ' started), and each quest chain a notice names; keyed by the client\'s Simplified Chinese name or chain id.')
    if 'release_lore.py' not in about:
        released['_about'] = about + extra
    (ROOT / 'records/released.json').write_text(json.dumps(released, ensure_ascii=False, indent=1) + '\n', 'utf-8')
    print(f'enemies {len(enemies)} (held {len(held)}), geniemon kinds {len(geniemons)} of {len(kinds)}, story chains {len(story)}', file=sys.stderr)


if __name__ == '__main__':
    main()
