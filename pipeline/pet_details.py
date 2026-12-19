"""Additional Geniemon tables and links from the pinned client literals."""

from collections import defaultdict

from build_pages import cell, link, name_in
from pagetext import slug


LABELS = {
    'en': {
        'same': 'Other Geniemons of the same kind', 'alteration': 'Altered form',
        'tutorial': 'Unlocking Geniemons', 'inactive': 'Inactive Geniemons', 'name': 'Geniemon',
        'level': 'Maximum level', 'weight_set': 'Trait weight set', 'pool': '{n} trait ranks',
        'weights': 'Inactive Geniemon trait weights', 'star': '{n}★', 'quality': 'Quality',
        'effect': 'Effect', 'upgrade': 'Upgrades to',
        'weight_note': 'These numbers are relative weights. A Geniemon name can occur in both sets.',
        'excluded': 'The {pool} set has no weights for {traits}.',
    },
    'zh-TW': {
        'same': '同種魔靈', 'alteration': '異化型態',
        'tutorial': '魔靈解鎖', 'inactive': '失活魔靈', 'name': '魔靈',
        'level': '等級上限', 'weight_set': '潛質權重組', 'pool': '{n} 個潛質階級',
        'weights': '失活魔靈潛質權重', 'star': '{n} 星', 'quality': '品質',
        'effect': '效果', 'upgrade': '升階後品質',
        'weight_note': '各組數值為相對權重。同一魔靈名稱可出現在兩組。',
        'excluded': '「{pool}」組沒有{traits}的權重。',
    },
    'zh-CN': {
        'same': '同种魔灵', 'alteration': '异化形态',
        'tutorial': '魔灵解锁', 'inactive': '失活魔灵', 'name': '魔灵',
        'level': '等级上限', 'weight_set': '潜质权重组', 'pool': '{n} 个潜质阶级',
        'weights': '失活魔灵潜质权重', 'star': '{n} 星', 'quality': '品质',
        'effect': '效果', 'upgrade': '升阶后品质',
        'weight_note': '各组数值为相对权重。同一魔灵名称可出现在两组。',
        'excluded': '“{pool}”组没有{traits}的权重。',
    },
    'ja': {
        'same': '同種のジェネモン', 'alteration': '異化形態',
        'tutorial': 'ジェネモンの解放', 'inactive': '非活性化ジェネモン', 'name': 'ジェネモン',
        'level': 'レベル上限', 'weight_set': 'ポテンシャルの重みセット', 'pool': '{n} 段階分',
        'weights': '非活性化ジェネモンのポテンシャルの重み', 'star': '★{n}', 'quality': 'レア度',
        'effect': '効果', 'upgrade': '昇格後のレア度',
        'weight_note': '各数値は相対的な重みを表す。同じ名前のジェネモンが両方の組に含まれる場合がある。',
        'excluded': '「{pool}」のセットには{traits}の重みがない。',
    },
    'ko': {
        'same': '같은 종류의 마령', 'alteration': '변이 형태',
        'tutorial': '마령 해금', 'inactive': '비활성 마령', 'name': '마령',
        'level': '최대 레벨', 'weight_set': '잠재력 가중치 집합', 'pool': '{n}개 단계',
        'weights': '비활성 마령의 잠재력 가중치', 'star': '{n}성', 'quality': '등급',
        'effect': '효과', 'upgrade': '승급 후 등급',
        'weight_note': '각 수치는 상대적인 가중치다. 같은 이름의 마령이 두 집합에 모두 속할 수 있다.',
        'excluded': '‘{pool}’ 집합에는 {traits}의 가중치가 없다.',
    },
}

TUTORIAL_CHAIN = 200103
TUTORIAL_STEP = 20010305


def table(headers, rows):
    return [
        '| ' + ' | '.join(headers) + ' |',
        '| ' + ' | '.join(['---'] * len(headers)) + ' |',
        *('| ' + ' | '.join(row) + ' |' for row in rows),
        '',
    ]


class PetDetails:
    def __init__(self, text, pages, inactive, stories, prefix, game, quote):
        self.text = text
        self.game = game
        self.quote = quote
        self.pages = {g['zh']: g for g in pages}
        self.by_kind = defaultdict(list)
        self.kind = lambda name: prefix.sub('', name).split('·', 1)[0]
        for g in pages:
            self.by_kind[self.kind(g['zh'])].append(g)

        pets = text.load('pet.json')
        self.alterations = defaultdict(dict)
        by_id = {p['id']: p for p in pets}
        for p in pets:
            target = by_id.get(p.get('异化'))
            if target and p['名称'] != target['名称'] and p['名称'] in self.pages and target['名称'] in self.pages:
                self.alterations[p['名称']][target['名称']] = self.pages[target['名称']]

        self.traits = {r['id']: r for r in text.load('petEntrys.json')}
        self.trait_groups = defaultdict(list)
        top_traits = {}
        for r in self.traits.values():
            self.trait_groups[r['bid']].append(r)
            if r['r'] == 5:
                top_traits[r['name']] = r
            if r.get('upid') and self.traits[r['upid']]['bid'] != r['bid']:
                raise ValueError(f"Geniemon trait {r['id']} upgrades to a different trait")

        weights = text.load('petToEntey.json')
        inactive_names = {g['zh'] for g in inactive}
        inactive_records = defaultdict(list)
        for p in pets:
            if p['类型'] == 2 and p['名称'] in inactive_names:
                inactive_records[p['名称']].append(p)
        self.weight_sets = {}
        self.inactive_groups = defaultdict(list)
        for g in inactive:
            records = inactive_records[g['zh']]
            (description,) = {p['描述'] for p in records}
            (level,) = {p['最大等级'] for p in records}
            weight_sets = set()
            for p in records:
                pool = {int(i): w for i, w in weights[str(p['id'])].items()}
                if self.weight_sets.setdefault(len(pool), pool) != pool:
                    raise ValueError(f"Same-sized Geniemon weight sets differ for {p['id']}")
                weight_sets.add(len(pool))
            suffix = g['zh'].partition('·')[2]
            named_trait = top_traits[suffix] if suffix else None
            self.inactive_groups[description].append((g, level, sorted(weight_sets), named_trait))

        self.tutorial = next((s for s in stories if s['id'] == TUTORIAL_CHAIN), None)
        self.tutorial_step = (
            next(q for q in self.tutorial['quests'] if q['id'] == TUTORIAL_STEP) if self.tutorial else None
        )

    def _client(self, raw, lang):
        value = self.text.name(raw, lang)
        if not value:
            raise ValueError(f'No Geniemon text in {lang} for {raw!r}')
        return self.game(value)

    def _trait_link(self, trait, lang, dir_):
        title = self._client(trait['name'], lang)
        return f"[{cell(title)}]({link(dir_, 'geniemons')}#{slug(title)})"

    def _tutorial_text(self, lang):
        step = self.tutorial_step
        return self.text.row('quest', f"{step['id']}#desc", step['desc'], lang)

    def lore_strings(self, lang):
        strings = {self._client(r['name'], lang) for r in self.traits.values()}
        strings.update(
            self.game(effect) for r in self.traits.values()
            if (effect := self.text.name(r['desc'], lang))
        )
        return strings

    def page_sections(self, g, lang, dir_):
        t = LABELS[lang]
        out = []
        alterations = self.alterations.get(g['zh'], {})
        others = (other for other in self.by_kind[self.kind(g['zh'])]
                  if other != g and other['zh'] not in alterations)
        for label, related in (
            ('alteration', alterations.values()),
            ('same', others),
        ):
            links = [
                f"[{cell(name_in(other['names'], lang))}]({link(dir_, 'geniemons/' + other['slug'])})"
                for other in related
            ]
            if links:
                out += [f"## {t[label]}\n", *[f'- {ref}' for ref in links], '']
        return out

    def _weight_sections(self, lang, dir_):
        t = LABELS[lang]
        qualities = sorted({r['r'] for r in self.traits.values()})
        rows = []
        for quality in qualities:
            values = [t['star'].format(n=quality)]
            for weights in self.weight_sets.values():
                (weight,) = {value for i, value in weights.items() if self.traits[i]['r'] == quality}
                values.append(str(weight))
            rows.append(values)
        pools = [t['pool'].format(n=size) for size in self.weight_sets]
        out = [
            f"## {t['weights']}\n",
            *table([t['quality'], *pools], rows),
            t['weight_note'],
            '',
        ]
        for pool, weights in zip(pools, self.weight_sets.values()):
            excluded = [group[0] for group in self.trait_groups.values() if all(r['id'] not in weights for r in group)]
            if any(any(r['id'] not in weights for r in group) and
                   any(r['id'] in weights for r in group) for group in self.trait_groups.values()):
                raise ValueError(f'Weight set {pool} omits only some ranks of a Geniemon trait')
            if excluded:
                names = ', '.join(self._trait_link(r, lang, dir_) for r in excluded)
                out += [t['excluded'].format(pool=pool, traits=names), '']
        return out

    def index_sections(self, lang, dir_):
        t = LABELS[lang]
        trait_label = self._client('魔灵潜质', lang)
        out = ['']
        if self.tutorial:
            ref = link(dir_, 'story/' + self.tutorial['slug'])
            name = cell(name_in(self.tutorial['names'], lang))
            desc = self._tutorial_text(lang)
            if not desc:
                raise ValueError(f'No Geniemon tutorial text in {lang}')
            out += [f"## {t['tutorial']}\n", f'- [{name}]({ref})', '', self.quote(desc), '']
        out.append(f"## {t['inactive']}\n")
        for desc, group in self.inactive_groups.items():
            rendered = self.text.name(desc, lang)
            if rendered:
                out += [self.quote(rendered), '']
            rows = []
            for g, level, pools, trait in group:
                rows.append([
                    cell(name_in(g['names'], lang)),
                    t['star'].format(n=g['quality']),
                    str(level),
                    self._trait_link(trait, lang, dir_) if trait else '—',
                    ' / '.join(t['pool'].format(n=size) for size in pools),
                ])
            out += table([t['name'], t['quality'], t['level'], trait_label, t['weight_set']], rows)
        out += self._weight_sections(lang, dir_)
        out.append(f'## {trait_label}\n')
        for traits in self.trait_groups.values():
            name = self._client(traits[0]['name'], lang)
            out.append(f'### {name}\n')
            rows = []
            for r in sorted(traits, key=lambda r: r['r']):
                higher = self.traits.get(r.get('upid'))
                effect = self.text.name(r['desc'], lang)
                rows.append([
                    t['star'].format(n=r['r']),
                    cell(self.game(effect)) if effect else '—',
                    t['star'].format(n=higher['r']) if higher else '—',
                ])
            out += table([t['quality'], t['effect'], t['upgrade']], rows)
        return out
