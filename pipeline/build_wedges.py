"""Write the Demon Wedge records and pages in every language.

Reads the client data at the commit of records/pins.json (cache/dna-builder/, pipeline/fetch_data.py)
and the `wedges` map of records/released.json (pipeline/release_wedges.py). Writes
records/wedges/<slug>.json, one per in-game name (series and name: 不死鸟之炽灼, "Phoenix's Blaze"),
holding one row per quality and element; src/content/docs/[<lang>/]demon-wedges/ with a page per
name, a page per series and an index; and the `wedges` list of src/sidebar.json. Never edit the
written pages by hand. Run it before pipeline/build_sections.py.

What the data stores and how it is shown:
- 耐受 (Tolerance) and every bonus that is one number are the values at max level: the data file says
  so of a bonus ("满级数值"), and one wedge checked in the game shows its Tolerance at +5 and,
  five less, at +0. A bonus or effect value given per level is shown at every level, from +0.
- A bonus key needs the client's name in every language (BONUS_NAMES for the element ATK keys, whose
  names the client gives inside its sentences). A bonus whose value the effect text already gives is
  left to the text; a key without a client name stays out only where the effect text gives its value
  (pipeline/release_wedges.py holds the rest out).
- 生效 is a bonus that applies only under the condition the effect text states; it is shown as the
  element effect where the text gives no value.
- Left out: 技能替换 (attack multipliers of move-variant wedges: their units are not stated), 消耗,
  icons, and how a wedge is obtained (it changes between versions).

Usage: python3 -I pipeline/build_wedges.py
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_pages import DOCS, LOCALES, ROOT, TODAY, cell, frontmatter, link, vkey  # noqa: E402
from build_records import Text, plain, slugify  # noqa: E402
from build_sections import T as ST, data_sources, ko, notice_source, quote, smelt_text  # noqa: E402

LANGS = [lang for lang, _ in LOCALES]
# The gameplay video that shows a wedge's Tolerance at +5/5 and at +0/5 as the data gives them
# (SOURCES.md): every page that says "at max level" cites it.
VIDEO = {'url': 'https://www.youtube.com/watch?v=1L5VOZDYJz8', 'title': {
    'en': 'Gameplay video: HOW DO DEMON WEDGES WORK? IN DEPTH EXPLANATION GUIDE! (YouTube, 2025-11-03)',
    'zh-TW': '遊戲影片：HOW DO DEMON WEDGES WORK? IN DEPTH EXPLANATION GUIDE!（YouTube，2025-11-03，英文）',
    'zh-CN': '游戏视频：HOW DO DEMON WEDGES WORK? IN DEPTH EXPLANATION GUIDE!（YouTube，2025-11-03，英文）',
    'ja': 'ゲーム動画：HOW DO DEMON WEDGES WORK? IN DEPTH EXPLANATION GUIDE!（YouTube、2025-11-03、英語）',
    'ko': '게임 영상: HOW DO DEMON WEDGES WORK? IN DEPTH EXPLANATION GUIDE!(YouTube, 2025-11-03, 영어)',
}}


def video(lang):
    return {'title': VIDEO['title'][lang], 'url': VIDEO['url']}
ELEMENTS = ['光', '暗', '水', '火', '雷', '风']
# Element ATK: the client names it only inside sentences such as 自身及协战同伴火属性攻击+{%}
# ("Pyro ATK +{%}", 火屬性攻擊, 火属性攻撃, 불 속성 공격); check_labels() finds each in the client text.
ATK = {'en': '{e} ATK', 'zh-TW': '{e}攻擊', 'zh-CN': '{e}攻击', 'ja': '{e}攻撃', 'ko': '{e} 공격'}
# Other bonus keys the client names only inside one of its sentences: the zh-CN sentence (a key of
# translations.data.ts) and, per language, a pattern on that sentence whose groups, joined by the
# template, give the name. Each name is read from the client's sentence at run time, and the zh-CN
# reading must give the key back. The sentence states the unit: 切割、贯穿、震荡攻击提高3.0% and
# 射线长度增加90.0% are percent (the ranged-weapon sentence, as the wedge is for ranged weapons; the
# Mournful Howl skill's Beam Length is a skill's label and is not used); 闪避次数+4 is a count.
_SSS = '切割、贯穿、震荡攻击提高<Highlight>3.0%</>'
_SSS_RE = {
    'en': (r'^\+<Highlight>[\d.]+%</> (\w+), (\w+), and (\w+) (ATK)$', '{} {}'),
    'zh-TW': (r'^(.+?)、(.+?)、(.+?)(攻擊)提高', '{}{}'),
    'zh-CN': (r'^(.+?)、(.+?)、(.+?)(攻击)提高', '{}{}'),
    'ja': (r'^(.+?)、(.+?)、(.+?)(攻撃力)が', '{}{}'),
    'ko': (r'^(.+?), (.+?), (.+?) (공격력) ', '{} {}'),
}
_BEAM = '[磨砺]额外获得效果：层数上限+5。且普通远程武器射线长度增加90.0%。'
_DODGE = '闪避次数+4，[优雅怒意]效果倍率增加30%。'
SENTENCE_NAMES = {
    **{k: (_SSS, {lang: (pat, tpl, i) for lang, (pat, tpl) in _SSS_RE.items()}) for i, k in enumerate(['切割攻击', '贯穿攻击', '震荡攻击'])},
    '射线长度': (_BEAM, {
        'en': (r'Standard Ranged Weapon (Beam Length) also increases', '{}', None),
        'zh-TW': (r'普通遠端武器(射線長度)增加', '{}', None),
        'zh-CN': (r'普通远程武器(射线长度)增加', '{}', None),
        'ja': (r'通常遠隔武器の(射線の長さ)が', '{}', None),
        'ko': (r'일반 원거리 무기의 (광선 길이)가', '{}', None),
    }),
    '闪避次数': (_DODGE, {
        'en': (r"'s (Dodge Attempts) by \d", '{}', None),
        'zh-TW': (r'^(閃避次數)\+4', '{}', None),
        'zh-CN': (r'^(闪避次数)\+4', '{}', None),
        'ja': (r'^(回避回数)\+4', '{}', None),
        'ko': (r'^(회피 횟수)\+4', '{}', None),
    }),
}
# Values the data gives as a count, not a fraction: Tolerance Cap, Sanity restored and Dodge Attempts
# (the client's sentence: 闪避次数+4).
ABSOLUTE = {'最大耐受', '神智回复', '闪避次数'}
# Quality: the client's word for each, from the strings of the Demon Wedge achievements (首次获得蓝色品质魔之楔
# "Obtain any Blue-tier Demon Wedge…"); white has none and takes 白色品质. Green has no string: no green wedge is listed.
QUALITY_KEYS = {'白': '白色品质', '蓝': '首次获得蓝色品质魔之楔', '紫': '首次获得紫色品质魔之楔', '金': '首次获得金色品质魔之楔'}
QUALITY_FROM = {
    'en': r'Obtain any (.+?) Demon Wedge', 'zh-TW': r'首次獲得(.+?)魔之楔', 'zh-CN': r'首次获得(.+?)魔之楔',
    'ja': r'^(.+?)の魔の楔を', 'ko': r'첫 (.+?) 악마의 쐐기',
}
QUALITY_ORDER = ['白', '蓝', '紫', '金']
# Track: the client writes it in the effect texts (仅当装备D趋向的魔之楔… "aligned to Track D", Dルーン, D 성향).
TRACK = {'en': 'Track {t}', 'zh-TW': '{t}趨向', 'zh-CN': '{t}趋向', 'ja': '{t}ルーン', 'ko': '{t} 성향'}
POSSESSIVE = {'en': "'s", 'zh-TW': '之', 'zh-CN': '之', 'ja': 'の', 'ko': '의'}

W = {
    'en': {
        'wedge': 'Demon Wedge', 'section': 'Demon Wedges',
        'desc': '{name} is a {wedge} for {slot}, added in version {v}.',
        'desc_for': '{slot} ({only})',
        'caveat': 'Purple-tier Demon Wedges reach +5 and Golden-tier ones +10; Tolerance and bonuses are given at max level.',
        'levels': 'Bonus at every level, from +0',
        'caveat_unnamed': 'No version notice lists {rows}; its version is the one the data file mod.data.ts gives.',
        'cols': ['Quality', 'Element', 'Track', 'Tolerance at max level', 'Bonus at max level', 'Element effect', 'Version'],
        'effect': 'Effect, values from +0', 'none': '—',
        'series_desc': 'The {series} series has {n} Demon Wedges up to version {v}.',
        'index_title': 'Demon Wedges',
        'index_desc': 'Duet Night Abyss has {n} Demon Wedges in {k} series up to version {v}.',
        'index_caveat': 'Tolerance and bonuses on these pages are the values at max level, as the client data stores them.',
        'index_cols': ['Series', 'Demon Wedges'],
        'data_mod': 'Client data, Demon Wedges (mod.data.ts) at {c}',
        'sep': ', ',
    },
    'zh-TW': {
        'wedge': '魔之楔', 'section': '魔之楔',
        'desc': '{name}是用於{slot}的{wedge}，{v} 版加入。',
        'desc_for': '{slot}（{only}）',
        'caveat': '紫色品質的魔之楔最高 +5，金色品質最高 +10；耐受與加成皆為滿級數值。',
        'levels': '各級加成（從 +0 起）',
        'caveat_unnamed': '各版本公告都沒有列出{rows}；其版本取自資料檔 mod.data.ts。',
        'cols': ['品質', '屬性', '趨向', '滿級耐受', '滿級加成', '屬性效果', '版本'],
        'effect': '效果（數值從 +0 起）', 'none': '—',
        'series_desc': '至 {v} 版，{series}系列共有 {n} 種魔之楔。',
        'index_title': '魔之楔',
        'index_desc': '至 {v} 版，《二重螺旋》共有 {k} 個系列、{n} 種魔之楔。',
        'index_caveat': '各頁的耐受與加成為用戶端資料所存的滿級數值。',
        'index_cols': ['系列', '魔之楔'],
        'data_mod': '用戶端資料，魔之楔（mod.data.ts），提交 {c}',
        'sep': '、',
    },
    'zh-CN': {
        'wedge': '魔之楔', 'section': '魔之楔',
        'desc': '{name}是用于{slot}的{wedge}，{v} 版加入。',
        'desc_for': '{slot}（{only}）',
        'caveat': '紫色品质的魔之楔最高 +5，金色品质最高 +10；耐受与加成皆为满级数值。',
        'levels': '各级加成（从 +0 起）',
        'caveat_unnamed': '各版本公告都没有列出{rows}；其版本取自数据文件 mod.data.ts。',
        'cols': ['品质', '属性', '趋向', '满级耐受', '满级加成', '属性效果', '版本'],
        'effect': '效果（数值从 +0 起）', 'none': '—',
        'series_desc': '至 {v} 版，{series}系列共有 {n} 种魔之楔。',
        'index_title': '魔之楔',
        'index_desc': '至 {v} 版，《二重螺旋》共有 {k} 个系列、{n} 种魔之楔。',
        'index_caveat': '各页的耐受与加成为客户端数据所存的满级数值。',
        'index_cols': ['系列', '魔之楔'],
        'data_mod': '客户端数据，魔之楔（mod.data.ts），提交 {c}',
        'sep': '、',
    },
    'ja': {
        'wedge': '魔の楔', 'section': '魔の楔',
        'desc': '{name}は{slot}用の{wedge}で、バージョン{v}で追加された。',
        'desc_for': '{slot}（{only}）',
        'caveat': '紫ランクの魔の楔は +5、レジェンダリーは +10 が最大。コストと効果値は最大レベルの値。',
        'levels': 'レベルごとの効果値（+0 から）',
        'caveat_unnamed': '{rows}はどのバージョンのお知らせにも載っていない。バージョンはデータファイル mod.data.ts による。',
        'cols': ['品質', '属性', 'ルーン', '最大レベルのコスト', '最大レベルの効果値', '属性効果', 'バージョン'],
        'effect': '効果（数値は +0 から）', 'none': '—',
        'series_desc': 'バージョン{v}までの{series}シリーズの魔の楔は{n}種。',
        'index_title': '魔の楔',
        'index_desc': 'デュエットナイトアビスの魔の楔は、バージョン{v}まで{k}シリーズ{n}種。',
        'index_caveat': '各ページのコストと効果値は、クライアントデータが持つ最大レベルの値。',
        'index_cols': ['シリーズ', '魔の楔'],
        'data_mod': 'クライアントデータ、魔の楔（mod.data.ts）、コミット {c}',
        'sep': '、',
    },
    'ko': {
        'wedge': '악마의 쐐기', 'section': '악마의 쐐기',
        'desc': '{name}은(는) {slot}용 {wedge}(으)로, {v} 버전에 추가되었다.',
        'desc_for': '{slot}({only})',
        'caveat': '보라색 등급 악마의 쐐기는 +5, 금색 등급은 +10이 최대이며, 내성과 보너스는 최대 레벨 값이다.',
        'levels': '레벨별 보너스(+0부터)',
        'caveat_unnamed': '어느 버전 공지에도 실려 있지 않은 악마의 쐐기: {rows}. 버전은 데이터 파일 mod.data.ts를 따른다.',
        'cols': ['품질', '속성', '성향', '최대 레벨 내성', '최대 레벨 보너스', '속성 효과', '버전'],
        'effect': '효과(수치는 +0부터)', 'none': '—',
        'series_desc': '{v} 버전까지 {series} 시리즈의 악마의 쐐기는 {n}종이다.',
        'index_title': '악마의 쐐기',
        'index_desc': '듀엣 나이트 어비스의 악마의 쐐기는 {v} 버전까지 {k}개 시리즈 {n}종이다.',
        'index_caveat': '각 페이지의 내성과 보너스는 클라이언트 데이터에 저장된 최대 레벨 값이다.',
        'index_cols': ['시리즈', '악마의 쐐기'],
        'data_mod': '클라이언트 데이터, 악마의 쐐기(mod.data.ts), 커밋 {c}',
        'sep': ', ',
    },
}


def wslug(en):
    return slugify(en.replace('Ⅲ', 'III'))


def num(v):
    return f'{round(v, 4):g}'


def pct(v):
    return f'{round(v * 100, 2):g}%'


def fmt(key, v):
    """A bonus value as the client prints it (ATK+75%, Tolerance Cap+30): the max-level value, and,
    where the data gives one value per level, every level from +0 (None otherwise)."""
    # No unit accompanies Projectile Explosion Range. Keep the number without a
    # sign or percent conversion and label it as a raw field in every edition.
    if key == '子弹爆炸范围':
        return num(v), None
    f = num if key in ABSOLUTE else pct
    vals = v if isinstance(v, list) else [v]
    sign = '-' if vals[0] < 0 else '+'
    return sign + f(abs(vals[-1])), (sign + ' / '.join(f(abs(x)) for x in vals) if len(vals) > 1 else None)


def effect_numbers(eff):
    """How many times the effect text gives each max-level value (percent as a fraction)."""
    out = {}
    for vals in eff[1:]:
        for s in vals[-1:]:
            m = re.match(r'(-?[\d.]+)(%?)$', str(s))
            if m:
                v = round(float(m.group(1)) / (100 if m.group(2) else 1), 6)
                out[v] = out.get(v, 0) + 1
    return out


def text_gives(w, given):
    """Only omit a tied bonus when the effect explicitly identifies it."""
    by_value = {}
    for k, v in (w.get('加成') or {}).items():
        top = round((v if isinstance(v, list) else [v])[-1], 6)
        if given.get(top):
            by_value.setdefault(top, []).append(k)
    out = set()
    for top, keys in by_value.items():
        if len(keys) <= given[top]:
            out.update(keys)
            continue
        # The same 30% or 55% applies to both Skill Intensity and Summon DMG.
        # The #1 sentence names only the latter. Keep all keys for an unknown tie.
        if '召唤物伤害' in keys and w['效果'][0].startswith('自身召唤物造成的伤害提高#1。'):
            out.add('召唤物伤害')
    return out


class Labels:
    def __init__(self, text, tables):
        self.text = text
        self.all_text = {lang: '\n'.join(tables[lang].values()) if lang in tables else '' for lang in LANGS}
        self.quality = {}
        for q, key in QUALITY_KEYS.items():
            names = text.all(key)
            row = {}
            for lang in LANGS:
                s = names.get(lang)
                m = re.search(QUALITY_FROM[lang], s or '') if q != '白' else None
                row[lang] = m.group(1) if m else s
                if not row[lang]:
                    sys.exit(f'no {lang} client name for quality {q}')
            self.quality[q] = row
        self.element = {e: plain(text.all(e + '属性')) for e in ELEMENTS}
        self.element['风']['en'] = self.element['风']['en'] or 'Anemo'

    def bonus(self, key):
        m = re.match(r'(.)属性攻击$', key)
        if m:
            out = {lang: ATK[lang].format(e=self.element[m.group(1)][lang] if lang != 'zh-CN' else m.group(1) + '属性') for lang in LANGS}
            for lang, s in out.items():
                if lang != 'zh-CN' and s not in self.all_text[lang]:
                    sys.exit(f'{lang} client text lacks {s!r}')
            return out
        if key in SENTENCE_NAMES:
            return self.sentence_name(key)
        names = plain(self.text.all(key))
        return names if all(names.get(lang) for lang in LANGS) else None

    def sentence_name(self, key):
        sentence, pats = SENTENCE_NAMES[key]
        out = {}
        for lang in LANGS:
            s = sentence if lang == 'zh-CN' else self.text.tables[lang].get(sentence)
            pat, tpl, i = pats[lang]
            m = re.search(pat, s or '')
            if not m:
                sys.exit(f'{lang} client sentence for {key} does not give its name: {s!r}')
            g = m.groups()
            out[lang] = tpl.format(g[i], g[-1]) if i is not None else tpl.format(g[0])
        if out['zh-CN'] != key:
            sys.exit(f'the client sentence names {out["zh-CN"]!r}, not {key}')
        return out


def full_names(series, name, ko_space):
    """The in-game name: series (with its possessive, as the client gives it) and name. The Korean
    series string ends in a space where the client separates it from the name (불사조의 작열)."""
    out = {}
    for lang in LANGS:
        s, n = series.get(lang), name.get(lang)
        if not s or not n:
            out[lang] = None
            continue
        if lang == 'en':
            out[lang] = s.strip() + ' ' + n.strip()
        elif lang == 'zh-CN':
            out[lang] = s + ('之' if (series.get('zh-TW') or '').endswith('之') else '') + n
        elif lang == 'ko':
            out[lang] = s.strip() + (' ' if ko_space else '') + n.strip()
        else:
            out[lang] = s.strip() + n.strip()
    out['en'] = re.sub(r'\s+', ' ', out['en'])
    return out


def series_label(series):
    """The series without the possessive the client adds to join it to a name."""
    out = {}
    for lang in LANGS:
        s = (series.get(lang) or '').strip()
        p = POSSESSIVE[lang]
        out[lang] = s[:-len(p)].strip() if s.endswith(p) else s
    return out


def records(data, tables, released, pin):
    text = Text(tables)
    labels = Labels(text, tables)
    chars = {c['id']: c for c in data['char']}
    rel = released['wedges']
    pages = {}
    for w in sorted(data['mod'], key=lambda w: w['id']):
        r = rel.get(str(w['id']))
        if not r:
            continue
        series = plain(text.all(w['系列']))
        name = plain(text.all(w['名称']))
        full = full_names(series, name, (tables['ko'].get(w['系列']) or '').endswith(' '))
        if not full['en']:
            sys.exit(f'wedge {w["id"]}: no English name')
        key = (w['系列'], w['名称'])
        page = pages.get(key)
        if not page:
            slot = plain(text.all(w['类型']))
            only = None
            lim = w.get('限定')
            if isinstance(lim, int):
                if str(lim) not in released['characters']:
                    sys.exit(f'wedge {w["id"]}: for character {lim}, which is not released')
                only = plain(text.all(chars[lim]['名称']))
            elif lim:
                only = plain(text.all(lim))
            page = pages[key] = {
                'slug': wslug(full['en']), 'series': w['系列'], 'name': w['名称'],
                'names': full, 'seriesNames': series_label(series), 'slot': slot, 'only': only, 'rows': [],
            }
        eff = w.get('效果')
        given = text_gives(w, effect_numbers(eff)) if eff else set()
        bonus = []
        for k, v in (w.get('加成') or {}).items():
            if k in given:
                continue  # the effect text gives this value
            label = labels.bonus(k)
            if not label:
                if eff:
                    continue  # no client name; the effect text carries the fact
                sys.exit(f'wedge {w["id"]}: bonus {k} has no client name')
            top, levels = fmt(k, v)
            if k == '子弹爆炸范围':
                units = {'en': 'raw value', 'zh-TW': '原始值', 'zh-CN': '原始值', 'ja': '元の値', 'ko': '원시 값'}
                label = {lang: f'{name} ({units[lang]}) ' for lang, name in label.items()}
            bonus.append({'key': k, 'label': label, 'value': top, 'levels': levels})
        cond = []
        if w.get('生效') and not (eff and '#' in eff[0]):
            for k, v in w['生效'].items():
                if k == '条件':
                    continue
                label = labels.bonus(k)
                if not label:
                    sys.exit(f'wedge {w["id"]}: element effect {k} has no client name')
                top, levels = fmt(k, v)
                cond.append({'key': k, 'label': label, 'value': top, 'levels': levels})
        version = released['versions'][r['version']]
        page['rows'].append({
            'id': w['id'],
            'quality': labels.quality[w['品质']], 'qualityKey': w['品质'],
            'element': labels.element[w['属性']] if w.get('属性') else None,
            'track': w.get('极性'),
            'tolerance': w['耐受'],
            'bonus': bonus,
            'elementEffect': cond,
            'effect': {'text': plain(text.all(eff[0])), 'values': eff[1:]} if eff else None,
            'version': r['version'], 'versionFrom': r.get('versionFrom', 'notice'), 'unnamed': r.get('unnamed', False),
            'date': version['notice']['date'], 'notice': version['notice'],
        })
    slugs = {}
    for p in pages.values():
        if p['slug'] in slugs:
            sys.exit(f'two Demon Wedge pages share the slug {p["slug"]}')
        slugs[p['slug']] = p
        p['rows'].sort(key=lambda r: (QUALITY_ORDER.index(r['qualityKey']), ELEMENTS.index(next(e for e in ELEMENTS if labels.element[e] == r['element'])) if r['element'] else -1))
        p['data'] = {'repo': pin['repo'], 'commit': pin['commit'], 'file': 'packages/data/d/mod.data.ts'}
    return list(pages.values())


def reviewed(page):
    return any(row['id'] in (41727, 51727, 33411, 53009) or any(b['key'] in SENTENCE_NAMES for b in row['bonus'])
               for row in page['rows'])


def wedge_page(p, lang, dir_, latest, series_slug):
    t, s = W[lang], ST[lang]
    name = p['names'].get(lang) or p['names']['en']
    slot = p['slot'].get(lang) or p['slot']['en']
    if p['only']:
        slot = t['desc_for'].format(slot=slot, only=p['only'].get(lang) or p['only']['en'])
    first = min((r['version'] for r in p['rows']), key=vkey)
    desc = t['desc'].format(name=name, wedge=t['wedge'], slot=slot, v=first)
    unnamed = [r for r in p['rows'] if r['unnamed']]
    if unnamed:
        rows = t['sep'].join(f"{name} ({r['quality'][lang]}{', ' + r['element'][lang] if r['element'] else ''})" if lang in ('en', 'ko')
                             else f"{name}（{r['quality'][lang]}{'、' + r['element'][lang] if r['element'] else ''}）" for r in unnamed)
        caveat = t['caveat_unnamed'].format(rows=rows)
    else:
        caveat = t['caveat']
    if lang == 'ko':
        desc, caveat = ko(desc), ko(caveat)
    aliases = []
    for other in LANGS:
        n = p['names'].get(other)
        if n and n != name and n not in aliases:
            aliases.append(n)
    notices = sorted({json.dumps(r['notice'], sort_keys=True): r['notice'] for r in p['rows'] if r['versionFrom'] == 'notice'}.values(), key=lambda n: n['date'])
    fm = {
        'title': name,
        'description': desc,
        'appliesTo': s['applies'].format(v=latest, c=p['data']['commit'][:10]),
        'caveat': caveat,
        'lastVerified': '2026-12-20' if reviewed(p) else TODAY,
        'aliases': aliases,
        'sources': [notice_source(s, n) for n in notices] + data_sources(s, p, [('data_mod', 'mod.data.ts'), ('data_text', 'translations.data.ts')]) + [video(lang)],
    }
    has_elem = any(r['element'] for r in p['rows'])
    has_cond = any(r['elementEffect'] for r in p['rows'])
    cols = [t['cols'][0]] + ([t['cols'][1]] if has_elem else []) + t['cols'][2:5] + ([t['cols'][5]] if has_cond else []) + [t['cols'][6]]
    body = ['| ' + ' | '.join(cols) + ' |', '|' + ' --- |' * len(cols)]
    for r in p['rows']:
        bonus = t['sep'].join(b['label'][lang] + b['value'] for b in r['bonus']) or t['none']
        cells = [r['quality'][lang]] + ([r['element'][lang] if r['element'] else t['none']] if has_elem else [])
        cells += [TRACK[lang].format(t=r['track']) if r['track'] else t['none'], str(r['tolerance']), bonus]
        if has_cond:
            cells.append(t['sep'].join(b['label'][lang] + b['value'] for b in r['elementEffect']) or t['none'])
        cells.append(r['version'])
        body.append('| ' + ' | '.join(cell(c) for c in cells) + ' |')
    body.append('')
    # Values by level: one line per quality (and element, where they differ) that has them.
    lv = {}
    for r in p['rows']:
        parts = [b['label'][lang] + (b['levels'] or b['value']) for b in r['bonus'] + r['elementEffect'] if b['levels']]
        if parts:
            lv.setdefault(t['sep'].join(parts), []).append(r)
    if lv:
        body.append(f"## {t['levels']}\n")
        for txt, rows in lv.items():
            body.append(f"- {group_label(t, lang, rows, p, len(lv) > 1) or t['none']}: {txt}" if lang in ('en', 'ko') else f"- {group_label(t, lang, rows, p, len(lv) > 1) or t['none']}：{txt}")
        body.append('')
    effects = {}
    for r in p['rows']:
        if r['effect']:
            txt = r['effect']['text'].get(lang) or r['effect']['text']['en']
            effects.setdefault(smelt_text(txt, r['effect']['values']), []).append(r)
    if effects:
        body.append(f"## {t['effect']}\n")
        for txt, rows in effects.items():
            if len(effects) > 1:
                body.append(f'**{group_label(t, lang, rows, p, True)}**\n')
            body.append(quote(txt))
    return frontmatter(fm) + '\n\n' + '\n'.join(body).rstrip() + '\n'


def group_label(t, lang, rows, p, needed):
    """The qualities of some rows, and their elements where not every element of the page is among them."""
    quals = list(dict.fromkeys(r['quality'][lang] for r in rows))
    elems = list(dict.fromkeys(r['element'][lang] for r in rows if r['element']))
    some = elems and len(elems) < len({r['element']['en'] for r in p['rows'] if r['element']})
    if not needed and not some and len(quals) == len({r['qualityKey'] for r in p['rows']}):
        quals = [r['quality'][lang] for r in rows][:1] if len(quals) == 1 else quals
    paren = (f" ({t['sep'].join(elems)})" if lang in ('en', 'ko') else f"（{t['sep'].join(elems)}）") if some else ''
    return t['sep'].join(quals) + paren


def series_page(group, lang, dir_, latest):
    t, s = W[lang], ST[lang]
    sname = group[0]['seriesNames'].get(lang) or group[0]['seriesNames']['en']
    n = sum(len(p['rows']) for p in group)
    desc = t['series_desc'].format(series=sname, n=n, v=latest)
    if lang == 'ko':
        desc = ko(desc)
    aliases = []
    for other in LANGS:
        a = group[0]['seriesNames'].get(other)
        if a and a != sname and a not in aliases:
            aliases.append(a)
    fm = {
        'title': sname,
        'description': desc,
        'appliesTo': s['applies'].format(v=latest, c=group[0]['data']['commit'][:10]),
        'caveat': t['index_caveat'],
        'lastVerified': '2026-12-20' if any(map(reviewed, group)) else TODAY,
        'aliases': aliases,
        'sources': data_sources(s, group[0], [('data_mod', 'mod.data.ts'), ('data_text', 'translations.data.ts')]) + [video(lang)],
    }
    # One list per slot type, so that every wedge's link falls within the first 5,000 characters
    # (Fenrir has 46): a heading names the slot once instead of a column on every row.
    by_slot = {}
    for p in group:
        by_slot.setdefault(p['slot'].get(lang) or p['slot']['en'], []).append(p)
    body = []
    for slot, ps in by_slot.items():
        if len(by_slot) > 1:
            body.append(f'## {slot}\n')
        for p in ps:
            name = p['names'].get(lang) or p['names']['en']
            only = f" ({p['only'].get(lang) or p['only']['en']})" if p['only'] and lang in ('en', 'ko') else (f"（{p['only'].get(lang) or p['only']['en']}）" if p['only'] else '')
            body.append(f"- [{name}]({link(dir_, 'demon-wedges/' + p['slug'])}){only}")
        body.append('')
    return frontmatter(fm) + '\n\n' + '\n'.join(body).rstrip() + '\n'


def index_page(groups, lang, dir_, latest):
    t, s = W[lang], ST[lang]
    n = sum(len(p['rows']) for g in groups.values() for p in g)
    first = next(iter(groups.values()))[0]
    fm = {
        'title': t['index_title'],
        'description': t['index_desc'].format(n=n, k=len(groups), v=latest),
        'appliesTo': s['applies'].format(v=latest, c=first['data']['commit'][:10]),
        'caveat': t['index_caveat'],
        'lastVerified': '2026-12-20',
        'sources': data_sources(s, first, [('data_mod', 'mod.data.ts'), ('data_text', 'translations.data.ts')]) + [video(lang)],
    }
    body = ['| ' + ' | '.join(t['index_cols']) + ' |', '| --- | --- |']
    for slug, g in groups.items():
        sname = g[0]['seriesNames'].get(lang) or g[0]['seriesNames']['en']
        body.append(f"| [{cell(sname)}]({link(dir_, 'demon-wedges/' + slug)}) | {sum(len(p['rows']) for p in g)} |")
    return frontmatter(fm) + '\n\n' + '\n'.join(body) + '\n'


def main():
    pin = json.loads((ROOT / 'records/pins.json').read_text('utf-8'))['dna-builder']
    base = ROOT / 'cache/dna-builder' / pin['commit']
    if not base.exists():
        sys.exit(f'{base} is missing: run pipeline/fetch_data.py first')
    data = {k: json.loads((base / f'{k}.json').read_text('utf-8')) for k in ['char', 'mod']}
    tables = {lang: json.loads((base / f'translations-{t}.json').read_text('utf-8')) for lang, t in {'zh-TW': 'Tc', 'en': 'En', 'ja': 'Ja', 'ko': 'Ko'}.items()}
    released = json.loads((ROOT / 'records/released.json').read_text('utf-8'))
    latest = max(released['versions'], key=vkey)
    for lang in LANGS:
        ST[lang]['data_mod'] = W[lang]['data_mod']
    pages = records(data, tables, released, pin)
    out = ROOT / 'records/wedges'
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob('*.json'):
        old.unlink()
    for p in pages:
        (out / f"{p['slug']}.json").write_text(json.dumps(p, ensure_ascii=False, indent=1) + '\n', 'utf-8')
    # Series in the order of the client's ids; within a series, by the first id.
    groups = {}
    for p in sorted(pages, key=lambda p: p['rows'][0]['id']):
        groups.setdefault(wslug(p['seriesNames']['en']), []).append(p)
    for slug in groups:
        if slug in {p['slug'] for p in pages} or slug == 'index':
            sys.exit(f'series slug {slug} is also a page')
    for lang, dir_ in LOCALES:
        base_dir = (DOCS / dir_ / 'demon-wedges') if dir_ else (DOCS / 'demon-wedges')
        base_dir.mkdir(parents=True, exist_ok=True)
        for old in base_dir.glob('*.md'):
            old.unlink()
        for slug, g in groups.items():
            (base_dir / f'{slug}.md').write_text(series_page(g, lang, dir_, latest), 'utf-8')
            for p in g:
                (base_dir / f"{p['slug']}.md").write_text(wedge_page(p, lang, dir_, latest, slug), 'utf-8')
        (base_dir / 'index.md').write_text(index_page(groups, lang, dir_, latest), 'utf-8')
    # Every Demon Wedge name of the data, listed or not, for the unreleased-name check of
    # scripts/check-dist.mjs (local only: cache/ is not committed).
    text = Text(tables)
    every = {}
    for w in data['mod']:
        k = (w['系列'], w['名称'])
        if k not in every:
            every[k] = {'ids': [], 'names': full_names(plain(text.all(w['系列'])), plain(text.all(w['名称'])), (tables['ko'].get(w['系列']) or '').endswith(' '))}
        every[k]['ids'].append(w['id'])
    cpath = ROOT / 'cache/candidates.json'
    cands = json.loads(cpath.read_text('utf-8')) if cpath.exists() else {'characters': []}
    cands['wedges'] = list(every.values())
    cpath.write_text(json.dumps(cands, ensure_ascii=False) + '\n', 'utf-8')
    side = ROOT / 'src/sidebar.json'
    lists = json.loads(side.read_text('utf-8'))
    lists['wedges'] = [{'slug': slug, 'label': g[0]['seriesNames'], 'wedges': [p['slug'] for p in g]} for slug, g in groups.items()]
    side.write_text(json.dumps(lists, indent=1) + '\n', 'utf-8')
    n = sum(len(p['rows']) for p in pages)
    print(f'wrote {n} Demon Wedges on {len(pages)} pages in {len(groups)} series, {len(LOCALES)} languages', file=sys.stderr)


if __name__ == '__main__':
    main()
