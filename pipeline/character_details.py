"""Character facts from the pinned literal, excluding fields without a known format."""

import re
from decimal import Decimal


_SLOT = re.compile(r'\{%?\}')
_VALUE_FIELDS = ('值', '值2', '值3')
_SYMBOLIC = re.compile(r'[{}%×+0-9]+')
# The client uses 防御力 as its Japanese DEF label. The duration template has a
# translated 秒 in the client's other Japanese skill templates.
_JAPANESE_FORMATS = {'{%}防御': '{%}防御力', '{%}防御+{}': '{%}防御力+{}', '{}/{}秒': '{}/{}秒'}
_JAPANESE_NAMES = {'不坚忍': '不堅忍'}


def skill_names(value, text):
    names = text.all(value)
    if not names['ja'] and value in _JAPANESE_NAMES:
        names['ja'] = _JAPANESE_NAMES[value]
    return names


def skill_field(raw, text):
    template = raw.get('格式')
    influenced = raw.get('影响')
    toughness = raw.get('削韧')
    boss = raw.get('Boss削韧')
    if not (template or influenced or toughness is not None or boss is not None):
        return None
    field = {'names': skill_names(raw['名称'], text)}
    if template:
        formats = text.all(template)
        if template in _JAPANESE_FORMATS:
            formats['ja'] = formats['ja'] or _JAPANESE_FORMATS[template]
        if _SYMBOLIC.fullmatch(template):
            formats = {lang: form or template for lang, form in formats.items()}
        values = [raw[key] for key in _VALUE_FIELDS if key in raw]
        slots = _SLOT.findall(template)
        if len(values) != len(slots) or any(not f or _SLOT.findall(f) != slots for f in formats.values()):
            raise ValueError(f'{raw["名称"]}: invalid skill format {formats}')
        if len({len(value) for value in values if isinstance(value, list)}) > 1:
            raise ValueError(f'{raw["名称"]}: mismatched skill value arrays')
        field['format'] = formats
        field['values'] = values
    if influenced:
        field['influencedBy'] = [text.all(stat) for stat in influenced.split(',')]
    if toughness is not None:
        field['toughness'] = toughness
    if boss is not None:
        field['bossToughness'] = boss
    return field


def formatted_values(field, lang):
    """Show scalar or aligned compound values without assigning levels to arrays."""
    if 'format' not in field:
        return []
    values = field['values']
    steps = next((len(value) for value in values if isinstance(value, list)), 1)
    result = []
    for i in range(steps):
        operands = iter(value[i] if isinstance(value, list) else value for value in values)

        def replace(slot):
            value = Decimal(str(next(operands)))
            percent = slot.group() == '{%}'
            if percent:
                value *= 100
            return format(value.normalize(), 'f') + ('%' if percent else '')

        result.append(_SLOT.sub(replace, field['format'][lang]))
    return result


def enrich_character(rec, c, text):
    """Add the supported character and skill details to a released character record."""
    affiliation = c.get('势力')
    if affiliation and affiliation not in ('无', c['阵营']):
        rec['affiliation'] = text.all(affiliation)
    rec['combatTags'] = [text.all(tag) for tag in c.get('标签', []) if tag not in ('输出', '辅助', '治疗')]
    if c.get('专武'):
        rec['associatedWeaponId'] = c['专武']
    totals = {}
    for stage in c.get('突破', []):
        for material, count in stage.items():
            totals[material] = totals.get(material, 0) + count
    rec['ascensionTotal'] = [{'names': text.all(m), 'count': n} for m, n in totals.items()]
    seen_terms = set()

    def add_details(record, raw):
        fields = [skill_field(f, text) for f in raw.get('字段', [])]
        record['fields'] = [f for f in fields if f is not None]
        record['terms'] = []
        for term, explanation in raw.get('术语解释', {}).items():
            pair = (term, explanation)
            if pair not in seen_terms:
                record['terms'].append({'names': skill_names(term, text), 'description': text.all(explanation)})
                seen_terms.add(pair)

    for skill, raw in zip(rec['skills'], c['技能'], strict=True):
        if raw.get('类型') == '防御':
            skill['type'] = 'defense'
            skill['typeNames'] = text.all('防御')
        add_details(skill, raw)
        skill['subskills'] = []
        for child in raw.get('子技能', []):
            sub = {'names': skill_names(child.get('名称'), text)}
            add_details(sub, child)
            sub['fields'] = [f for f in sub['fields'] if f not in skill['fields']]
            if child.get('描述') and child['描述'] != raw['描述']:
                sub['description'] = text.all(child['描述'])
            if sub['names']['en'] or sub['fields'] or sub['terms'] or sub.get('description'):
                skill['subskills'].append(sub)
