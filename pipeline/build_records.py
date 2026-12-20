"""Write records/characters/<slug>.json for every released character (records/released.json).

Reads the pinned client data that pipeline/fetch_data.py put in cache/ (records/pins.json).
Fail closed: an id that records/released.json does not hold gets no record, and the script stops
when a released id is missing from the data. Names and game text in each language come from the
client's text of that language, looked up by the Simplified Chinese string: the translation
tables leave out a string that is the same in the other language, so a Traditional Chinese
string that is absent is the Simplified one, and an English, Japanese or Korean one that is
absent is unknown (None), never the Chinese text.

It also writes records/weapons/<slug>.json for every weapon that records/released.json `weapons`
holds (pipeline/release_weapons.py), with the same fail-closed rule, and records/names.json: the names of the weapons and Demon Wedges of every released
version (the data's `版本` at most the newest version of records/released.json), in each language,
which the community section's claims name (pipeline/build_community.py).

Usage: python3 -I pipeline/build_records.py
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from character_details import enrich_character  # noqa: E402
from weapon_actions import enrich_weapon  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
LANGS = ['en', 'zh-TW', 'zh-CN', 'ja', 'ko']
TABLE = {'zh-TW': 'Tc', 'en': 'En', 'ja': 'Ja', 'ko': 'Ko'}

# Fields of a character taken from the data; any other field is ignored, and a record that
# lacks one of the required ones stops the script.
REQUIRED = ['id', '名称', '属性', '精通', '基础攻击', '基础生命', '基础护盾', '基础防御', '基础神智', '技能']
# A Secret Letter the client names otherwise than its character.
LETTER = {'耶尔与奥利弗': '耶尔'}
SKILL_TYPES = {'伤害': 'damage', '增益': 'buff', '被动': 'passive', '协战': 'partner', '治疗': 'healing', '召唤': 'summon', '控制': 'control'}


def load():
    pin = json.loads((ROOT / 'records/pins.json').read_text('utf-8'))['dna-builder']
    base = ROOT / 'cache/dna-builder' / pin['commit']
    if not base.exists():
        sys.exit(f'{base} is missing: run pipeline/fetch_data.py first')
    data = {s: json.loads((base / f'{s}.json').read_text('utf-8')) for s in ['char', 'weapon', 'mod', 'extra-weapons']}
    tables = {lang: json.loads((base / f'translations-{t}.json').read_text('utf-8')) for lang, t in TABLE.items()}
    return pin, data, tables


class Text:
    """The client's string in each language for one Simplified Chinese string."""

    def __init__(self, tables):
        self.tables = tables
        # The importer also drops a Japanese string that is the same as the Simplified one
        # (tools/import-i18n-data.ts: `text === key`), so an absent Japanese string may be that
        # string. It is taken as the Japanese one only when the client's own Japanese text uses it
        # (太刀 in 「青空の龍吟・太刀」); otherwise it stays unknown.
        self.ja_text = '\n'.join(tables['ja'].values())

    def one(self, lang, cn):
        if cn is None:
            return None
        if lang == 'zh-CN':
            return cn
        hit = self.tables[lang].get(cn)
        if hit is None:
            if lang == 'zh-TW' or (lang == 'ja' and cn in self.ja_text):
                return cn
            return None
        return hit.strip()

    def all(self, cn):
        return {lang: self.one(lang, cn) for lang in LANGS}


def vkey(v):
    return tuple(int(x) for x in v.split('.'))


def skill_upgrades(c, text):
    """Store one cost schedule only after checking every upgradeable skill."""
    skills = [s for s in c['技能'] if '升级' in s]
    ids = [s['id'] for s in skills]
    if len(ids) != 3 or len(set(ids)) != 3:
        sys.exit(f'character {c["id"]}: expected three upgradeable skills, got {ids}')
    steps = skills[0]['升级']
    materials = {}
    for skill in skills:
        costs = skill['升级']
        if not isinstance(costs, list) or len(costs) != 9 or costs != steps:
            sys.exit(f'character {c["id"]}: expected nine matching skill upgrade steps for {ids}')
        for i, step in enumerate(costs, 1):
            if not isinstance(step, dict) or '铜币' not in step:
                sys.exit(f'character {c["id"]}: invalid skill upgrade step {i}')
            for key, count in step.items():
                if key not in materials:
                    materials[key] = text.all(key)
                if type(count) is not int or count <= 0 or not materials[key]['en']:
                    sys.exit(f'character {c["id"]}: invalid material {key} at skill upgrade step {i}')
    return {'skillIds': ids, 'materials': materials, 'steps': steps}


def slugify(en):
    s = en.lower().replace('&', 'and')
    s = re.sub(r"[’'\"]", '', s)
    s = re.sub(r'[^a-z0-9]+', '-', s).strip('-')
    return s


def expedition_traits(c, text):
    """CharTrait.解锁 lists the Ascension stage for each successive trait level."""
    if len(c.get('突破') or []) != 6:
        sys.exit(f'character {c["id"]}: check the mapping of trait stages to Ascension materials')
    traits = []
    for trait in c.get('特质') or []:
        stages = trait['解锁']
        names = text.all(trait['名称'])
        if (not names['en'] or not stages or len(stages) != trait['等级']
                or any(type(n) is not int or not 0 <= n <= 5 for n in stages)
                or stages != sorted(stages)):
            sys.exit(f'character {c["id"]}: invalid expedition trait {trait["名称"]} at {stages}')
        traits.append({'names': names, 'unlockStages': stages})
    if not traits:
        sys.exit(f'character {c["id"]}: no expedition traits')
    return traits


def protagonist_names(text, element):
    # The three forms of the protagonist are 主角-<element> in the data; the game calls the
    # player character 狩月人 (Phoxhunter) or 梦中人 (the Dreamt-of One) by story.
    return None


def extra_proficiency(c, text, unlockable):
    # Kezhou starts with every type. An absent list on anyone else needs review.
    extra = c.get('额外精通', [])
    if c['精通'] == ['全部类型'] and not extra:
        return []
    if not extra or '全部类型' in c['精通'] or len(set(extra)) != len(extra) or set(extra).intersection(c['精通']):
        sys.exit(f'character {c["id"]}: unexpected extra weapon proficiencies {extra}')
    result = []
    for kind in extra:
        names = text.all(kind)
        if kind not in unlockable or not names['en']:
            sys.exit(f'character {c["id"]}: unknown extra weapon type {kind}')
        result.append(names)
    return result


def character(c, text, released, unlockable):
    for f in REQUIRED:
        if f not in c:
            sys.exit(f'character {c.get("id")}: field {f} missing')
    names = text.all(c['名称'])
    rel = released['characters'][str(c['id'])]
    version = released['versions'][rel['version']]
    if c['名称'].startswith('主角-'):
        if c['名称'] != '主角-水':
            sys.exit(f'unexpected protagonist form {c["名称"]}')
        names = text.all('梦中人')
        slug = 'dreamt-of-one-hydro'
    else:
        if not names['en']:
            sys.exit(f'character {c["id"]}: no English name')
        slug = slugify(names['en'])
    # The version is the notice's; where no surviving notice names one (versionFrom: client), it
    # was copied from the data into released.json. Either way the data must agree.
    data_version = c.get('版本')
    if data_version != rel['version']:
        sys.exit(f'character {c["id"]}: data says version {data_version}, released.json says {rel["version"]}')
    skills = []
    for s in c['技能']:
        skills.append({
            'id': s['id'],
            'type': SKILL_TYPES.get(s.get('类型'), s.get('类型')),
            'names': text.all(s['名称']),
            'description': text.all(s.get('描述')),
        })
    weapon = None
    for w in c.get('同律武器') or []:
        # Kezhou has four placeholder ids without names or combat stats.
        if re.fullmatch(r'UI_WEAPON_NAME_\d+', w['名称']):
            continue
        if weapon is not None:
            sys.exit(f'character {c["id"]}: multiple named Consonance Weapons')
        if len(w['类型']) != 3 or w['类型'][0] != '同律' or w['类型'][1] not in ('近战', '远程'):
            sys.exit(f'Consonance Weapon {w["id"]}: unexpected type {w["类型"]}')
        for field in ('伤害类型', '暴击', '暴伤', '触发'):
            if w.get(field) is None:
                sys.exit(f'Consonance Weapon {w["id"]}: missing {field}')
        weapon = {
            'id': w['id'],
            'names': text.all(w['名称']),
            'range': text.all(''.join(w['类型'][:2])),
            'kind': text.all(w['类型'][-1]),
            'damageType': text.all(w['伤害类型']),
            'attack': w.get('攻击'),
            'critRate': w['暴击'],
            'critDamage': w['暴伤'],
            'triggerRate': w['触发'],
        }
        for field in ('names', 'range', 'kind', 'damageType'):
            if not weapon[field]['en']:
                sys.exit(f'Consonance Weapon {w["id"]}: missing English {field}')
    return {
        'id': c['id'],
        'slug': slug,
        'names': names,
        'title': text.all(c.get('别名')),
        'element': text.all(c['属性'] + '属性'),
        'elementKey': c['属性'],
        'faction': text.all(c.get('阵营')),
        'birthplace': text.all(c.get('出生地')),
        'birthday': c.get('生日'),
        'voice': {'zh': c.get('中文CV'), 'ja': c.get('日文CV'), 'en': c.get('英文CV'), 'ko': c.get('韩文CV')},
        'proficiency': [text.all(w) for w in c['精通']],
        'extraProficiency': extra_proficiency(c, text, unlockable),
        'roles': [text.all(t) for t in c.get('标签') or [] if t in ('输出', '辅助', '治疗')],
        'base': {
            'attack': c['基础攻击'], 'hp': c['基础生命'], 'shield': c['基础护盾'],
            'defense': c['基础防御'], 'sanity': c['基础神智'],
        },
        'skills': skills,
        'skillUpgrades': skill_upgrades(c, text),
        'letter': text.all('密函：' + LETTER.get(c['名称'], c['名称'])),
        'introns': [text.all(t) for t in c.get('溯源') or []],
        'expeditionTraits': expedition_traits(c, text),
        # Materials of each Ascension stage, in the data's order (Coin first), as on the weapon pages.
        'ascension': [[{'names': text.all(m), 'count': n} for m, n in stage.items()] for stage in c.get('突破') or []],
        'consonanceWeapon': weapon,
        'version': rel['version'],
        'versionFrom': rel.get('versionFrom', 'notice'),
        'part': rel.get('part'),
        'date': rel.get('date') or (None if rel.get('part') == 'II' else version['notice']['date']),
        'releasedBy': released['versions'][rel['releasedBy']]['notice'] if rel.get('releasedBy') else None,
        'noticeName': rel.get('noticeName'),
        'notice': version['notice'],
    }


def plain(names):
    """Text of each language without zero-width joiners (the English client text has some)."""
    return {k: v.replace('\u200d', '').strip() if isinstance(v, str) else v for k, v in names.items()}


# The client's own name of each weapon class in five languages; a long or short bow is 弓（长弓） or
# 弓（短弓）, its class 弓.
def weapon(w, text, released):
    rel = released['weapons'][str(w['id'])]
    # Where the notice dates a weapon otherwise than the data, released.json keeps the data's as dataVersion.
    if w.get('版本') != rel.get('dataVersion', rel['version']):
        sys.exit(f'weapon {w["id"]}: data says version {w.get("版本")}, released.json says {rel.get("dataVersion", rel["version"])}')
    names = plain(text.all(w['名称']))
    if not names['en']:
        sys.exit(f'weapon {w["id"]}: no English name')
    smelt = w['熔炼']
    forge = []
    # A level and each of its Potentials have separate unlock costs. Store the
    # repeated material names once per weapon, keyed like the client's cost maps.
    unlock_names = {}

    def unlock(entry):
        costs = entry.get('解锁', {})
        for material, count in costs.items():
            if type(count) is not int or count <= 0:
                sys.exit(f'weapon {w["id"]}: invalid unlock count for {material}: {count}')
            if material not in unlock_names:
                names = plain(text.all(material))
                if not all(names.values()):
                    sys.exit(f'weapon {w["id"]}: missing unlock material translation for {material}')
                unlock_names[material] = names
        return costs

    for lv in w.get('熔炉') or []:
        forge.append({
            'level': lv['lv'],
            'unlock': unlock(lv),
            'nodes': [{'names': plain(text.all(n['名称'])), 'description': plain(text.all(n.get('描述'))),
                       'unlock': unlock(n)} for n in lv['技能']],
        })
    version = released['versions'][rel['version']]
    availability = rel.get('availability', {})
    date = availability.get('date', version['notice']['date'])
    if rel.get('unnamed') or rel.get('part') == 'II' or availability.get('item', 'weapon') != 'weapon':
        date = None
    return {
        'id': w['id'],
        'slug': slugify(names['en']),
        'names': names,
        'range': text.all(w['类型'][0] + '武器'),
        'kind': text.all(w['类型'][-1]),
        'type': text.all(w['类型'][1]),
        'damageType': text.all(w['伤害类型']),
        'critRate': w['暴击'],
        'critDamage': w['暴伤'],
        'triggerRate': w['触发'],
        'magazine': w.get('弹匣'),
        'maxAmmo': w.get('最大弹药'),
        'smelting': {'text': plain(text.all(smelt[0])), 'values': smelt[1:]},
        'description': plain(text.all(w.get('描述'))),
        'ascension': [[{'names': text.all(m), 'count': n} for m, n in stage.items()] for stage in w['突破']],
        'calamity': forge,
        **({'unlockNames': unlock_names} if forge else {}),
        'version': rel['version'],
        'versionFrom': rel.get('versionFrom', 'notice'),
        'dataVersion': rel.get('dataVersion'),
        'unnamed': rel.get('unnamed', False),
        'date': date,
        **{key: rel[key] for key in ('availability', 'part', 'noticeName') if key in rel},
        'notice': version['notice'],
    }


def main():
    pin, data, tables = load()
    text = Text(tables)
    released = json.loads((ROOT / 'records/released.json').read_text('utf-8'))
    by_id = {str(c['id']): c for c in data['char']}
    weapons = {str(w['id']): w for w in data['weapon']}
    associated = {}
    unlockable = {w['名称'] for w in data['extra-weapons'] if w.get('消耗')}
    # Validate the full roster before replacing any records on a new pin.
    characters = []
    for cid in released['characters']:
        if cid not in by_id:
            sys.exit(f'released character {cid} is not in the data at {pin["commit"][:10]}')
        rec = character(by_id[cid], text, released, unlockable)
        enrich_character(rec, by_id[cid], text)
        if 'associatedWeaponId' in rec:
            wid = str(rec['associatedWeaponId'])
            if wid not in released['weapons']:
                sys.exit(f'character {cid}: unlisted weapon {wid}')
            names = plain(text.all(weapons[wid]['名称']))
            rec['associatedWeapon'] = {'slug': slugify(names['en']), 'names': names}
            associated.setdefault(wid, []).append({'slug': rec['slug'], 'names': rec['names']})
        rec['data'] = {'repo': pin['repo'], 'commit': pin['commit'], 'file': 'packages/data/d/char.data.ts'}
        characters.append(rec)
    out = ROOT / 'records/characters'
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob('*.json'):
        old.unlink()
    for rec in characters:
        (out / f'{rec["slug"]}.json').write_text(json.dumps(rec, ensure_ascii=False, indent=1) + '\n', 'utf-8')
        print('wrote', rec['slug'], file=sys.stderr)
    out = ROOT / 'records/weapons'
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob('*.json'):
        old.unlink()
    for wid in released['weapons']:
        if wid not in weapons:
            sys.exit(f'released weapon {wid} is not in the data at {pin["commit"][:10]}')
        rec = weapon(weapons[wid], text, released)
        enrich_weapon(rec, weapons[wid], text)
        if wid in associated:
            rec['associatedCharacters'] = associated[wid]
        rec['data'] = {'repo': pin['repo'], 'commit': pin['commit'], 'file': 'packages/data/d/weapon.data.ts'}
        (out / f'{rec["slug"]}.json').write_text(json.dumps(rec, ensure_ascii=False, indent=1) + '\n', 'utf-8')
    # Weapons and Demon Wedges of the released versions, one entry per Simplified Chinese name
    # (Demon Wedges of several series and qualities share a name and its translations).
    newest = max(released['versions'], key=vkey)
    names = {'_about': 'Names of the weapons and Demon Wedges (魔之楔) of the released versions in each language, from the client data at the commit of records/pins.json; one entry per Simplified Chinese name. Written by pipeline/build_records.py; pipeline/build_community.py resolves the {weapon:X} and {mod:X} placeholders of the community claims against it.'}
    for key, rows in (('weapons', data['weapon']), ('mods', data['mod'])):
        seen = {}
        for r in rows:
            if vkey(r['版本']) <= vkey(newest) and r['名称'] not in seen:
                seen[r['名称']] = {'names': text.all(r['名称']), 'version': r['版本']}
            elif r['名称'] in seen and vkey(r['版本']) < vkey(seen[r['名称']]['version']):
                seen[r['名称']]['version'] = r['版本']
        names[key] = [seen[n] for n in sorted(seen)]
    (ROOT / 'records/names.json').write_text(json.dumps(names, ensure_ascii=False, indent=1) + '\n', 'utf-8')
    # Every character of the data with its names, released or not, for the unreleased-name
    # check of scripts/check-dist.mjs. Local only: cache/ is not committed.
    cands = [{'id': c['id'], 'names': text.all(c['名称'])} for c in data['char']]
    wcands = [{'id': w['id'], 'names': plain(text.all(w['名称']))} for w in data['weapon']]
    (ROOT / 'cache/candidates.json').write_text(json.dumps({'characters': cands, 'weapons': wcands}, ensure_ascii=False) + '\n', 'utf-8')


if __name__ == '__main__':
    main()
