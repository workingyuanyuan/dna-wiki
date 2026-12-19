"""The attack actions of a weapon (its `技能` in weapon.data.ts): the values whose format the data
states, and the Toughness Damage of each hit.

enrich_weapon(rec, w, text) adds `actions` to a
weapon record written by pipeline/build_records.py; weapon_actions(rec, lang) returns the Markdown
body lines of the section for pipeline/build_sections.py, empty when the weapon has none.

What is taken, and what is held:
- A field's value is shown only when the field states its format (`格式`): {%}×N, {%}×2+{%}
  (with `值2`), {}米, {}秒/发 and {}. A field without a format is a bare number whose unit is not
  stated, so its value is left out. An unknown format stops the script.
- `削韧` (Toughness Damage) is shown as the data gives it, per field, never summed.
- Held: `取消`,
  `连段`, `卡肉`, `延迟` (time fields whose meaning the data does not state), `tag`, `实体`.
- An action without fields (four 蓄力射击) gets no row: an empty action is not a zero.
- The top-level shooting interval has no stated unit and stays out.
- The English client text writes {}秒/发 as "{}shots/s", the other editions as seconds per shot;
  each page writes seconds per shot and says that the client text differs.
"""
import re
from decimal import Decimal

LANGS = ['en', 'zh-TW', 'zh-CN', 'ja', 'ko']

# Formats of a field's value that the helper renders; '{}' and '%' parts are filled in order.
KNOWN = re.compile(r'^(\{%\}×\d+(\+\{%\})?|\{\}米|\{\}秒/发|\{\})$')

L = {
    'en': {'section': 'Attacks', 'values': 'Attack values', 'tough': 'Toughness Damage',
           'attack': 'Attack', 'item': 'Item', 'value': 'Value',
           'boss': 'Boss Toughness Damage', 'interval_unit': '{} s per shot',
           'interval_note': 'The Chinese, Japanese and Korean clients give the firing interval in seconds per shot. The English client labels the same values as shots per second.'},
    'zh-TW': {'section': '攻擊動作', 'values': '攻擊數值', 'tough': '削韌',
              'attack': '攻擊', 'item': '項目', 'value': '數值',
              'boss': '首領削韌', 'interval_note': '中、日、韓文用戶端的射擊間隔單位是秒／發，英文版將相同數值標成發／秒。'},
    'zh-CN': {'section': '攻击动作', 'values': '攻击数值', 'tough': '削韧',
              'attack': '攻击', 'item': '项目', 'value': '数值',
              'boss': '首领削韧', 'interval_note': '中、日、韩文客户端的射击间隔单位是秒／发，英文版将相同数值标成发／秒。'},
    'ja': {'section': '攻撃動作', 'values': '攻撃の数値', 'tough': '靭性削り',
           'attack': '攻撃', 'item': '項目', 'value': '数値',
           'boss': 'ボスへの靭性削り', 'interval_note': '中国語版・日本語版・韓国語版の射撃間隔の単位は秒/発で、英語版では同じ数値に発/秒と表記される。'},
    'ko': {'section': '공격 동작', 'values': '공격 수치', 'tough': '강인도 삭감',
           'attack': '공격', 'item': '항목', 'value': '수치',
           'boss': '보스 강인도 삭감', 'interval_note': '중국어판, 일본어판, 한국어판은 사격 간격을 초/발로 표시하고 영어판은 같은 수치를 발/초로 표시한다.'},
}


def num(x):
    return f'{x:g}'


def pct(x):
    return format((Decimal(str(x)) * 100).normalize(), 'f') + '%'


def render(f, text):
    """The field's value in each language, or None when the data states no format."""
    fmt = f.get('格式')
    if fmt is None:
        return None
    if not KNOWN.match(fmt):
        raise ValueError(f'unknown format {fmt!r} in field {f["名称"]}')
    if fmt.startswith('{%}'):
        values = [f['值'], f['值2']] if '+' in fmt else [f['值']]
        out = fmt
        for v in values:
            out = out.replace('{%}', pct(v), 1)
        return {lang: out for lang in LANGS}
    if fmt == '{}':
        return {lang: num(f['值']) for lang in LANGS}
    res = {}
    for lang in LANGS:
        unit = text.one(lang, fmt)
        if lang == 'en' and fmt == '{}秒/发':
            unit = L['en']['interval_unit']
        if unit is None:
            raise ValueError(f'no {lang} text for format {fmt!r}')
        res[lang] = unit.replace('{}', num(f['值']), 1)
    return res


def enrich_weapon(rec, w, text):
    actions = []
    for s in w.get('技能') or []:
        fields = []
        for f in s.get('字段') or []:
            value = render(f, text)
            tough = f.get('削韧')
            if f.get('格式') == '{}秒/发':
                rec['hasFiringInterval'] = True
            boss = f.get('Boss削韧')
            if value is None and tough is None and boss is None:
                continue
            fields.append({'names': text.all(f['名称']), 'value': value, 'toughness': tough, **({'bossToughness': boss} if boss is not None else {})})
        if fields:
            actions.append({'id': s['id'], 'names': text.all(s['名称']), 'fields': fields})
    rec['actions'] = actions
    return rec


def _name(names, lang):
    return names.get(lang) or names['en']


def _cell(s):
    return (s or '').replace('|', '\\|').replace('\n', '<br>')


def weapon_actions(rec, lang):
    actions = rec.get('actions') or []
    if not actions:
        return []
    t = L[lang]
    out = [f"## {t['section']}", '']
    values = [(a, f) for a in actions for f in a['fields'] if f['value']]
    if values:
        out += [f"### {t['values']}", '', f"| {t['attack']} | {t['item']} | {t['value']} |", '| --- | --- | --- |']
        out += [f"| {_cell(_name(a['names'], lang))} | {_cell(_name(f['names'], lang))} | {_cell(f['value'][lang])} |" for a, f in values]
        out.append('')
        if rec.get('hasFiringInterval'):
            out += [t['interval_note'], '']
    tough = [(a, f) for a in actions for f in a['fields'] if f['toughness'] is not None]
    if tough:
        out += [f"### {t['tough']}", '', f"| {t['attack']} | {t['item']} | {t['tough']} |", '| --- | --- | --- |']
        out += [f"| {_cell(_name(a['names'], lang))} | {_cell(_name(f['names'], lang))} | {f['toughness']} |" for a, f in tough]
        out.append('')
    for a in actions:
        for f in a['fields']:
            if 'bossToughness' in f:
                out += [f"| {t['attack']} | {t['item']} | {t['boss']} |", '| --- | --- | --- |',
                        f"| {_cell(_name(a['names'], lang))} | {_cell(_name(f['names'], lang))} | {f['bossToughness']} |", '']
    return out
