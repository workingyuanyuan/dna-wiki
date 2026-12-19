"""Write the character pages and the character index in every language from records/.

Reads records/characters/*.json (pipeline/build_records.py) and records/art.json, and writes
src/content/docs/[<lang>/]characters/ and src/sidebar.json. Never edit the written pages by hand:
change the record or this script and run it again.

Usage: python3 -I pipeline/build_pages.py
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / 'src/content/docs'
TODAY = '2026-12-10'
LOCALES = [('en', ''), ('zh-TW', 'zh-tw'), ('zh-CN', 'zh-cn'), ('ja', 'ja'), ('ko', 'ko')]
STEAM = 'https://store.steampowered.com/news/app/3950020/view/'
# A character's profile page (pipeline/build_lore.py): its title, and the row that links it here.
PROFILE_TITLE = {'en': '{name}: Profile', 'zh-TW': '{name}檔案', 'zh-CN': '{name}档案', 'ja': '{name}のプロファイル', 'ko': '{name} 자료'}
PROFILE_ROW = {'en': 'Profile and voice lines', 'zh-TW': '檔案與語音', 'zh-CN': '档案与语音', 'ja': 'プロファイルとボイス', 'ko': '자료와 음성'}

T = {
    'en': {
        'basic': 'Basic information', 'item': 'Item', 'value': 'Value',
        'element': 'Element', 'proficiency': 'Weapon proficiency', 'roles': 'Roles', 'faction': 'Faction',
        'title': 'Title', 'birthplace': 'Birthplace', 'birthday': 'Birthday',
        'cv': {'zh': 'Voice actor (Chinese)', 'ja': 'Voice actor (Japanese)', 'en': 'Voice actor (English)', 'ko': 'Voice actor (Korean)'},
        'added': 'Version added', 'get': 'How obtained',
        'upgrade_title': 'Skill upgrade materials', 'upgrade_scope': 'Each upgrade cost applies separately to **{0}**, **{1}** and **{2}**.',
        'upgrade_step': 'Upgrade order', 'upgrade_materials': 'Materials per skill', 'upgrade_total': 'Total per skill',
        'skills': 'Skills', 'introns': 'Introns', 'weapon': 'Consonance weapon',
        'types': {'damage': 'Damage skill', 'buff': 'Buff skill', 'passive': 'Passive', 'partner': 'Combat Partner', 'healing': 'Healing', 'summon': 'Summon', 'control': 'Control'},
        'ascension': 'Ascension', 'stage': 'Stage', 'materials': 'Materials', 'times': '{name} ×{n}',
        'intron': 'Intron {n}', 'and': ', ',
        'desc': '{name} is {a} {element} character using {weapons}, added in version {version}.',
        'desc_story': '{name} is {a} {element} form of the protagonist, added in version {version}.',
        'letter': 'Free with “{letter}” from Covert Commissions, or bought in the Shop',
        'story_get': 'Completing Chapter Twilight, Chapter 2',
        'applies': 'Duet Night Abyss {v}, global service; names and game text from the client data at commit {c}',
        'caveat_letter': '{name} is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop.',
        'caveat_story': 'This form is not obtained from a Secret Letter or the Shop: it comes with the story, from Chapter Twilight, Chapter 2.',
        'caveat_quoted': ' The version notice names the character "{q}" in quotes; the client names her {name}.',
        'notice': '{title}', 'part': {'I': 'Part I', 'II': 'Part II'},
        'data_char': 'Client data, characters (char.data.ts) at {c}',
        'data_text': 'Client text in five languages (translations.data.ts) at {c}',
        'art_page': 'Official site (global): Characters', 'art_file': 'Image file',
        'month': ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],
        'bday': '{m} {d}',
        'index_title': 'Characters', 'index_desc': 'Duet Night Abyss has {n} playable characters up to version {v}, not counting the protagonist.',
        'index_caveat': 'Characters are not pulled from a gacha: each comes free with its Secret Letter or from the Shop, except the protagonist, who comes with the story.',
        'col': ['Character', 'Element', 'Weapon proficiency', 'Faction', 'Version', 'Date'],
        'list': 'All characters',
    },
    'zh-TW': {
        'basic': '基本資料', 'item': '項目', 'value': '內容',
        'element': '屬性', 'proficiency': '武器精通', 'roles': '定位', 'faction': '陣營',
        'title': '稱號', 'birthplace': '出生地', 'birthday': '生日',
        'cv': {'zh': '中文配音', 'ja': '日文配音', 'en': '英文配音', 'ko': '韓文配音'},
        'added': '推出版本', 'get': '取得方式',
        'upgrade_title': '技能升級材料', 'upgrade_scope': '**{0}**、**{1}** 和 **{2}** 各自消耗下列材料。',
        'upgrade_step': '升級順序', 'upgrade_materials': '單一技能所需材料', 'upgrade_total': '單一技能合計',
        'skills': '技能', 'introns': '溯源', 'weapon': '同律武器',
        'types': {'damage': '傷害技能', 'buff': '增益技能', 'passive': '被動', 'partner': '協戰', 'healing': '治療', 'summon': '召喚', 'control': '控制'},
        'ascension': '突破', 'stage': '階段', 'materials': '材料', 'times': '{name} ×{n}',
        'intron': '溯源 {n}', 'and': '、',
        'desc': '{name}是{element}角色，使用{weapons}，於 {version} 版推出。',
        'desc_story': '{name}是主角的{element}形態，於 {version} 版推出。',
        'letter': '以委託密函的「{letter}」免費獲得，或在商店購買',
        'story_get': '完成泊暮篇第二章',
        'applies': '《二重螺旋》{v} 版，國際服；名稱與遊戲文字取自提交 {c} 的用戶端資料',
        'caveat_letter': '{name}不是抽卡取得：經委託密函取得其密函即可免費獲得，也可在商店購買。',
        'caveat_story': '這個形態不由密函或商店取得，而是隨劇情在泊暮篇第二章獲得。',
        'caveat_quoted': '版本公告以引號寫作 "{q}"，用戶端的名稱是{name}。',
        'notice': '{title}（英文）', 'part': {'I': '上半', 'II': '下半'},
        'data_char': '用戶端資料：角色（char.data.ts），提交 {c}',
        'data_text': '用戶端五種語言文字（translations.data.ts），提交 {c}',
        'art_page': '官方網站（國際版）：角色', 'art_file': '圖檔',
        'bday': '{mm} 月 {d} 日',
        'index_title': '角色列表', 'index_desc': '《二重螺旋》至 {v} 版共有 {n} 名可操作角色，不含主角。',
        'index_caveat': '角色不是抽卡取得：每名角色都能以其密函免費獲得或在商店購買；主角則隨劇情獲得。',
        'col': ['角色', '屬性', '武器精通', '陣營', '版本', '日期'],
        'list': '所有角色',
    },
    'zh-CN': {
        'basic': '基本资料', 'item': '项目', 'value': '内容',
        'element': '属性', 'proficiency': '武器精通', 'roles': '定位', 'faction': '阵营',
        'title': '称号', 'birthplace': '出生地', 'birthday': '生日',
        'cv': {'zh': '中文配音', 'ja': '日文配音', 'en': '英文配音', 'ko': '韩文配音'},
        'added': '推出版本', 'get': '获得方式',
        'upgrade_title': '技能升级材料', 'upgrade_scope': '**{0}**、**{1}** 和 **{2}** 各自消耗以下材料。',
        'upgrade_step': '升级顺序', 'upgrade_materials': '单个技能所需材料', 'upgrade_total': '单个技能合计',
        'skills': '技能', 'introns': '溯源', 'weapon': '同律武器',
        'types': {'damage': '伤害技能', 'buff': '增益技能', 'passive': '被动', 'partner': '协战', 'healing': '治疗', 'summon': '召唤', 'control': '控制'},
        'ascension': '突破', 'stage': '阶段', 'materials': '材料', 'times': '{name} ×{n}',
        'intron': '溯源 {n}', 'and': '、',
        'desc': '{name}是{element}角色，使用{weapons}，于 {version} 版推出。',
        'desc_story': '{name}是主角的{element}形态，于 {version} 版推出。',
        'letter': '以委托密函的「{letter}」免费获得，或在商店购买',
        'story_get': '完成泊暮篇第二章',
        'applies': '《二重螺旋》{v} 版，国际服；名称与游戏文字取自提交 {c} 的客户端数据',
        'caveat_letter': '{name}不是抽卡获得：经委托密函获得其密函即可免费获得，也可在商店购买。',
        'caveat_story': '这个形态不由密函或商店获得，而是随剧情在泊暮篇第二章获得。',
        'caveat_quoted': '版本公告以引号写作 "{q}"，客户端的名称是{name}。',
        'notice': '{title}（英文）', 'part': {'I': '上半', 'II': '下半'},
        'data_char': '客户端数据：角色（char.data.ts），提交 {c}',
        'data_text': '客户端五种语言文字（translations.data.ts），提交 {c}',
        'art_page': '官方网站（国际版）：角色', 'art_file': '图档',
        'bday': '{mm} 月 {d} 日',
        'index_title': '角色列表', 'index_desc': '《二重螺旋》至 {v} 版共有 {n} 名可操作角色，不含主角。',
        'index_caveat': '角色不是抽卡获得：每名角色都能以其密函免费获得或在商店购买；主角则随剧情获得。',
        'col': ['角色', '属性', '武器精通', '阵营', '版本', '日期'],
        'list': '所有角色',
    },
    'ja': {
        'basic': '基本情報', 'item': '項目', 'value': '内容',
        'element': '属性', 'proficiency': '武器熟練', 'roles': 'ロール', 'faction': '陣営',
        'title': '称号', 'birthplace': '出身地', 'birthday': '誕生日',
        'cv': {'zh': '声優（中国語）', 'ja': '声優（日本語）', 'en': '声優（英語）', 'ko': '声優（韓国語）'},
        'added': '実装バージョン', 'get': '入手方法',
        'upgrade_title': 'スキル強化素材', 'upgrade_scope': '**{0}**、**{1}**、**{2}** の強化には、それぞれ以下の素材が必要。',
        'upgrade_step': '強化順', 'upgrade_materials': 'スキルごとの必要素材', 'upgrade_total': 'スキルごとの合計',
        'skills': 'スキル', 'introns': 'オリジン', 'weapon': '同調武器',
        'types': {'damage': 'ダメージスキル', 'buff': '強化スキル', 'passive': 'パッシブ', 'partner': '戦友', 'healing': '回復', 'summon': '召喚', 'control': '制御'},
        'ascension': '限界突破', 'stage': '段階', 'materials': '素材', 'times': '{name} ×{n}',
        'intron': 'オリジン {n}', 'and': '、',
        'desc': '{name}は{weapons}を使う{element}のキャラクターで、バージョン {version} で実装された。',
        'desc_story': '{name}は主人公の{element}の姿で、バージョン {version} で実装された。',
        'letter': '依頼密書の「{letter}」で無料入手、またはショップで購入',
        'story_get': '「黄昏の碇泊」第2章のクリア',
        'applies': 'デュエットナイトアビス {v}、グローバル版。名前とゲームのテキストはコミット {c} のクライアントデータによる',
        'caveat_letter': '{name}はガチャで引くキャラクターではない：依頼密書で密書を入手すれば無料で手に入り、ショップでも購入できる。',
        'caveat_story': 'この姿は密書やショップでは入手できず、ストーリーの「黄昏の碇泊」第2章で手に入る。',
        'caveat_quoted': 'バージョンのお知らせ（英語版）は引用符付きで "{q}" と書くが、クライアントでの名前は{name}である。',
        'notice': '{title}（英語）', 'part': {'I': '前半', 'II': '後半'},
        'data_char': 'クライアントデータ：キャラクター（char.data.ts）、コミット {c}',
        'data_text': 'クライアントの5言語テキスト（translations.data.ts）、コミット {c}',
        'art_page': '公式サイト（グローバル版）：キャラクター', 'art_file': '画像ファイル',
        'bday': '{mm}月{d}日',
        'index_title': 'キャラクター一覧', 'index_desc': '『デュエットナイトアビス』では、バージョン {v} までに主人公を除き {n} 人のキャラクターが実装された。',
        'index_caveat': 'キャラクターはガチャで引くものではない：それぞれの密書で無料入手するか、ショップで購入する。主人公はストーリーで手に入る。',
        'col': ['キャラクター', '属性', '武器熟練', '陣営', 'バージョン', '日付'],
        'list': 'すべてのキャラクター',
    },
    'ko': {
        'basic': '기본 정보', 'item': '항목', 'value': '내용',
        'element': '속성', 'proficiency': '무기 숙련', 'roles': '역할', 'faction': '진영',
        'title': '칭호', 'birthplace': '출생지', 'birthday': '생일',
        'cv': {'zh': '성우(중국어)', 'ja': '성우(일본어)', 'en': '성우(영어)', 'ko': '성우(한국어)'},
        'added': '출시 버전', 'get': '획득 방법',
        'upgrade_title': '스킬 강화 재료', 'upgrade_scope': '**{0}**, **{1}**, **{2}** 강화 시 각 스킬에 아래 재료가 필요하다.',
        'upgrade_step': '강화 순서', 'upgrade_materials': '스킬별 필요 재료', 'upgrade_total': '스킬별 합계',
        'skills': '스킬', 'introns': '근원', 'weapon': '동조 무기',
        'types': {'damage': '대미지 스킬', 'buff': '버프 스킬', 'passive': '패시브', 'partner': '협력', 'healing': '치료', 'summon': '소환', 'control': '제어'},
        'ascension': '돌파', 'stage': '단계', 'materials': '재료', 'times': '{name} ×{n}',
        'intron': '근원 {n}', 'and': ', ',
        'desc': '{name}은(는) {weapons}을(를) 쓰는 {element} 캐릭터로, {version} 버전에 출시되었다.',
        'desc_story': '{name}은(는) 주인공의 {element} 형태로, {version} 버전에 출시되었다.',
        'letter': '의뢰 편지의 「{letter}」로 무료 획득, 또는 상점에서 구매',
        'story_get': '황혼의 정박편 제2장 완료',
        'applies': '듀엣 나이트 어비스 {v}, 글로벌 서버. 이름과 게임 텍스트는 커밋 {c}의 클라이언트 데이터',
        'caveat_letter': '{name}은(는) 뽑기로 얻는 캐릭터가 아니다: 의뢰 편지로 편지를 얻으면 무료로 얻을 수 있고, 상점에서도 살 수 있다.',
        'caveat_story': '이 형태는 편지나 상점으로 얻지 않고, 스토리의 황혼의 정박편 제2장에서 얻는다.',
        'caveat_quoted': ' 버전 공지(영어판)는 따옴표를 붙여 "{q}"라고 쓰지만 클라이언트의 이름은 {name}이다.',
        'notice': '{title}(영어)', 'part': {'I': '전반', 'II': '후반'},
        'data_char': '클라이언트 데이터: 캐릭터(char.data.ts), 커밋 {c}',
        'data_text': '클라이언트 5개 언어 텍스트(translations.data.ts), 커밋 {c}',
        'art_page': '공식 사이트(글로벌판): 캐릭터', 'art_file': '이미지 파일',
        'bday': '{mm}월 {d}일',
        'index_title': '캐릭터 목록', 'index_desc': '듀엣 나이트 어비스의 플레이어블 캐릭터는 {v} 버전까지 주인공을 제외하고 {n}명이다.',
        'index_caveat': '캐릭터는 뽑기로 얻지 않는다: 각자의 편지로 무료로 얻거나 상점에서 산다. 주인공은 스토리로 얻는다.',
        'col': ['캐릭터', '속성', '무기 숙련', '진영', '버전', '날짜'],
        'list': '모든 캐릭터',
    },
}


def q(s):
    return json.dumps(s, ensure_ascii=False)


def cell(s):
    return (s or '').replace('|', '\\|').replace('\n', '<br>')


def name_in(rec_names, lang):
    # A name the client lacks in this language stays as the English page writes it.
    return rec_names.get(lang) or rec_names['en']


def frontmatter(fields):
    out = ['---']
    for k, v in fields.items():
        if v is None:
            continue
        if isinstance(v, list):
            out.append(f'{k}:')
            for item in v:
                if isinstance(item, dict):
                    out.append(f'  - title: {q(item["title"])}')
                    out.append(f'    url: {item["url"]}')
                else:
                    out.append(f'  - {q(item)}')
        elif k == 'lastVerified':
            out.append(f'{k}: {v}')
        else:
            out.append(f'{k}: {q(v)}')
    out.append('---')
    return '\n'.join(out)


def link(dir_, path):
    return f'/{dir_}/{path}/' if dir_ else f'/{path}/'


def birthday(lang, mmdd):
    if not mmdd:
        return None
    m, d = (int(x) for x in mmdd.split('-'))
    t = T[lang]
    return t['bday'].format(m=t.get('month', [''] * 12)[m - 1], mm=m, d=d)


def article(word):
    return 'an' if word[:1].lower() in 'aeiou' else 'a'


def ko_particles(text):
    """Choose 은/는, 을/를, 이/가 and 과/와 by whether the syllable before ends in a consonant."""
    pairs = {'은(는)': ('은', '는'), '을(를)': ('을', '를'), '이(가)': ('이', '가'), '과(와)': ('과', '와')}

    def pick(m):
        ch, pair = m.group(1), pairs[m.group(2)]
        if not '가' <= ch <= '힣':
            return m.group(0)
        return ch + (pair[0] if (ord(ch) - 0xAC00) % 28 else pair[1])

    return re.sub(r'(.)(은\(는\)|을\(를\)|이\(가\)|과\(와\))', pick, text)


# A character proficient with every weapon type (Kezhou), in the answer line.
ALL_WEAPONS = {'en': 'all weapon types', 'zh-TW': '全部類型的武器', 'zh-CN': '全部类型的武器', 'ja': '全タイプの武器', 'ko': '모든 유형의 무기'}


def vkey(v):
    return tuple(int(x) for x in v.split('.'))


def version_of(rec, lang):
    """The version, and its half when the notice names one."""
    v = rec['version']
    if rec.get('part'):
        v += (', ' if lang == 'en' else ' ') + T[lang]['part'][rec['part']]
    return v


def added(rec, lang):
    """The version, its half, and the day the character came."""
    v = version_of(rec, lang)
    if not rec.get('date'):
        return v
    return f"{v}（{rec['date']}）" if lang in ('zh-TW', 'zh-CN', 'ja') else f"{v} ({rec['date']})"


SKILL_UPGRADES_VERIFIED = {'cf0dd61f26ad3878a77a01c418651ae96119875b': '2026-12-20'}


def skill_upgrade_table(rec, lang):
    t = T[lang]
    costs = rec['skillUpgrades']
    names = {s['id']: name_in(s['names'], lang) for s in rec['skills']}
    scope = t['upgrade_scope'].format(*(names[sid] for sid in costs['skillIds']))
    body = [f"## {t['upgrade_title']}\n", scope + '\n',
            f"| {t['upgrade_step']} | {t['upgrade_materials']} |", '| --- | --- |']

    def row(label, counts):
        mats = t['and'].join(t['times'].format(name=name_in(costs['materials'][key], lang), n=count)
                             for key, count in counts.items())
        return f'| {label} | {cell(mats)} |'

    # The client gives the order of the upgrades but no starting level.
    totals = {}
    for i, step in enumerate(costs['steps'], 1):
        body.append(row(i, step))
        for key, count in step.items():
            totals[key] = totals.get(key, 0) + count
    body += [row(t['upgrade_total'], totals), '']
    return body


def joined(lang, items):
    return T[lang]['and'].join(items)


def character_page(rec, lang, dir_, art):
    t = T[lang]
    name = name_in(rec['names'], lang)
    commit = rec['data']['commit'][:10]
    weapons = [w.get(lang) or w['en'] for w in rec['proficiency']]
    story = rec['slug'].startswith('dreamt-of-one')
    element = rec['element'][lang]
    if story:
        desc = t['desc_story'].format(name=name, a=article(element), element=element, version=rec['version'])
    else:
        if [w['zh-CN'] for w in rec['proficiency']] == ['全部类型']:
            wl = ALL_WEAPONS[lang]
        else:
            wl = 'the ' + ' and '.join(weapons) if lang == 'en' else joined(lang, weapons)
        desc = t['desc'].format(name=name, a=article(element), element=element, weapons=wl, version=rec['version'])
    if story:
        caveat = t['caveat_story']
    else:
        caveat = t['caveat_letter'].format(name=name)
    if (rec.get('noticeName') or '').startswith('"'):
        caveat += t['caveat_quoted'].format(q=rec['noticeName'].strip('"'), name=name)
    if lang == 'ko':
        desc, caveat = ko_particles(desc), ko_particles(caveat)
    sources = [
        {'title': t['notice'].format(title=rec['notice']['title']), 'url': rec['notice']['url']},
        {'title': t['data_char'].format(c=commit), 'url': f"https://github.com/{rec['data']['repo']}/blob/{rec['data']['commit']}/packages/data/d/char.data.ts"},
        {'title': t['data_text'].format(c=commit), 'url': f"https://github.com/{rec['data']['repo']}/blob/{rec['data']['commit']}/packages/data/d/translations.data.ts"},
    ]
    aliases = []
    for other, _ in LOCALES:
        n = rec['names'].get(other)
        if n and n != name and n not in aliases:
            aliases.append(n)
    if (rec.get('noticeName') or '').startswith('"'):
        aliases.append(rec['noticeName'].strip('"'))
    fm = {
        'title': name,
        'description': desc,
        'appliesTo': t['applies'].format(v=LATEST, c=commit),
        'caveat': caveat,
        'lastVerified': max(TODAY, SKILL_UPGRADES_VERIFIED.get(rec['data']['commit'], TODAY)),
        'effectiveDate': rec['date'],
        'aliases': aliases,
        'art': [{'title': t['art_page'], 'url': art['page']}, {'title': t['art_file'], 'url': art['file']}] if art else None,
        'sources': sources,
    }
    body = []
    if art:
        body.append(f'![{name}](/art/characters/{rec["slug"]}.webp)\n')
    rows = [(t['element'], element), (t['proficiency'], joined(lang, weapons))]
    if rec['roles']:
        rows.append((t['roles'], joined(lang, [r.get(lang) or r['en'] for r in rec['roles']])))
    if rec['faction'].get(lang):
        rows.append((t['faction'], rec['faction'][lang]))
    if rec['title'].get(lang):
        rows.append((t['title'], rec['title'][lang]))
    if rec['birthplace'].get(lang):
        rows.append((t['birthplace'], rec['birthplace'][lang]))
    if rec.get('birthday'):
        rows.append((t['birthday'], birthday(lang, rec['birthday'])))
    for k in ['zh', 'ja', 'en', 'ko']:
        if rec['voice'].get(k):
            rows.append((t['cv'][k], rec['voice'][k]))
    rows.append((t['added'], added(rec, lang)))
    rows.append((t['get'], t['story_get'] if story else t['letter'].format(letter=rec['letter'].get(lang) or rec['letter']['en'])))
    if not story:
        rows.append((PROFILE_ROW[lang], f"[{PROFILE_TITLE[lang].format(name=name)}]({link(dir_, 'profiles/' + rec['slug'])})"))
    body.append(f"## {t['basic']}\n")
    body.append(f"| {t['item']} | {t['value']} |\n| --- | --- |")
    body += [f'| {cell(a)} | {cell(b)} |' for a, b in rows]
    body.append('')
    # Keep the complete cost table ahead of the longer skill descriptions.
    body += skill_upgrade_table(rec, lang)
    body.append(f"## {t['skills']}\n")
    for s in rec['skills']:
        sname = s['names'].get(lang) or s['names']['en']
        kind = t['types'].get(s['type'], s['type'])
        text = s['description'].get(lang)
        body.append(f'### {sname}\n')
        body.append(f'{kind}\n')
        if text:
            lines = [line.strip() for line in text.replace('\\n', '\n').split('\n') if line.strip()]
            body.append('\n>\n'.join('> ' + line for line in lines) + '\n')
    if rec['introns']:
        body.append(f"## {t['introns']}\n")
        body.append(f"| {t['introns']} | |\n| --- | --- |".replace('| |', f"| {t['value']} |"))
        for i, it in enumerate(rec['introns'], 1):
            text = it.get(lang)
            if text:
                body.append(f"| {t['intron'].format(n=i)} | {cell(text)} |")
        body.append('')
    if rec.get('ascension'):
        # The same table as a weapon's Ascension (pipeline/build_sections.py); a material the
        # client does not name in a language stays as the English page writes it.
        body.append(f"## {t['ascension']}\n")
        body.append(f"| {t['stage']} | {t['materials']} |\n| --- | --- |")
        for i, stage in enumerate(rec['ascension'], 1):
            mats = t['and'].join(t['times'].format(name=m['names'].get(lang) or m['names']['en'], n=m['count']) for m in stage)
            body.append(f'| {i} | {cell(mats)} |')
        body.append('')
    return frontmatter(fm) + '\n\n' + '\n'.join(body).rstrip() + '\n'


def index_page(recs, lang, dir_):
    t = T[lang]
    commit = recs[0]['data']['commit'][:10]
    fm = {
        'title': t['index_title'],
        'description': t['index_desc'].format(n=len(recs), v=LATEST),
        'appliesTo': t['applies'].format(v=LATEST, c=commit),
        'caveat': t['index_caveat'],
        'lastVerified': TODAY,
        'sources': [
            {'title': t['data_char'].format(c=commit), 'url': f"https://github.com/{recs[0]['data']['repo']}/blob/{recs[0]['data']['commit']}/packages/data/d/char.data.ts"},
            {'title': t['data_text'].format(c=commit), 'url': f"https://github.com/{recs[0]['data']['repo']}/blob/{recs[0]['data']['commit']}/packages/data/d/translations.data.ts"},
        ] + [{'title': t['notice'].format(title=title), 'url': u} for _, u, title in sorted({(vkey(r['version']), r['notice']['url'], r['notice']['title']) for r in recs})],
    }
    body = [f"## {t['list']}\n", '| ' + ' | '.join(t['col']) + ' |', '| --- | --- | --- | --- | --- | --- |']
    for r in recs:
        name = name_in(r['names'], lang)
        weapons = joined(lang, [w.get(lang) or w['en'] for w in r['proficiency']])
        body.append(f"| [{cell(name)}]({link(dir_, 'characters/' + r['slug'])}) | {cell(r['element'][lang])} | {cell(weapons)} | {cell(r['faction'].get(lang) or '')} | {cell(version_of(r, lang))} | {r.get('date') or ''} |")
    return frontmatter(fm) + '\n\n' + '\n'.join(body) + '\n'


LATEST = None


def main():
    global LATEST
    released = json.loads((ROOT / 'records/released.json').read_text('utf-8'))
    LATEST = max(released['versions'], key=lambda v: tuple(int(x) for x in v.split('.')))
    art = json.loads((ROOT / 'records/art.json').read_text('utf-8'))
    recs = [json.loads(p.read_text('utf-8')) for p in sorted((ROOT / 'records/characters').glob('*.json'))]
    # Newest first, in the sidebar and the list.
    order = lambda r: (vkey(r['version']), r.get('part') or '', r['id'])
    recs.sort(key=order, reverse=True)
    for lang, dir_ in LOCALES:
        base = DOCS / dir_ / 'characters' if dir_ else DOCS / 'characters'
        base.mkdir(parents=True, exist_ok=True)
        for old in base.glob('*.md'):
            old.unlink()
        for r in recs:
            (base / f"{r['slug']}.md").write_text(character_page(r, lang, dir_, art.get(r['slug'])), 'utf-8')
        (base / 'index.md').write_text(index_page(recs, lang, dir_), 'utf-8')
    # The other lists of the sidebar (weapons, versions) are pipeline/build_sections.py's.
    side = ROOT / 'src/sidebar.json'
    lists = json.loads(side.read_text('utf-8')) if side.exists() else {}
    lists['characters'] = [r['slug'] for r in recs]
    side.write_text(json.dumps(lists, indent=1) + '\n', 'utf-8')
    print(f'wrote {len(recs)} characters in {len(LOCALES)} languages', file=sys.stderr)


if __name__ == '__main__':
    main()
