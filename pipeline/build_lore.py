"""Write the Geniemon, enemy, profile and story pages in every language from the client data.

Reads the pinned data files in cache/ (pipeline/fetch_data.py): pet, monster, charext, charvoice,
questchain, quest, npc (the speakers' names) and the translation tables; records/released.json (`geniemons`, `enemies`,
`story` from pipeline/release_lore.py, `characters`); records/characters/. Writes
src/content/docs/[<lang>/]geniemons/, enemies/, profiles/ and story/; records/geniemons.json,
records/enemies.json, records/profiles.json and records/story.json (what the pages list, for the
checks); records/lore-text.json (the game text these pages show, which the prose ledger does not
read). Never edit the written pages by hand: change this script and run it again.

Game text is shown as the client gives it in each language: the Simplified pages from the client's
own Simplified text, the other languages from the client's table of that language. An absent
Traditional Chinese string is the Simplified one (the import tool leaves out a string that equals
it); an absent Japanese string is the Simplified one where the client's own Japanese text uses it,
otherwise unknown; an absent English or Korean string is unknown. A line of punctuation only ("……！")
is the same in every language. A Geniemon skill text unknown in a
language is left out in that language; a profile entry, voice line or story quest whose text is
unknown in a language stops the run (every page exists in every language).

Usage: python3 -I pipeline/build_lore.py   (after build_pages.py and release_lore.py)
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_pages import DOCS, LOCALES, PROFILE_TITLE, ROOT, TODAY, cell, frontmatter, link, name_in  # noqa: E402
from build_sections import data_sources, ko, notice_source  # noqa: E402
from pet_details import PetDetails  # noqa: E402
from story_details import DATA_LABELS, IMPRESSION, LABELS, choice_targets, strip_game_markup  # noqa: E402

CODE = {'zh-TW': 'Tc', 'en': 'En', 'ja': 'Ja', 'ko': 'Ko'}
SECTIONS = ('geniemons', 'enemies', 'profiles', 'story')
PREFIX = re.compile(r'^(奇迹|锐意|闪亮|梦幻|灿烂)')

T = {
    'en': {
        'applies': 'Duet Night Abyss {v}, global service; names, values and game text from the client data at commit {c}',
        'data_abyss': 'Client data, Abyss seasons (abyss.data.ts) at {c}', 'data_pet': 'Client data, Geniemons (pet.data.ts) at {c}', 'data_monster': 'Client data, enemies (monster.data.ts) at {c}',
        'data_ext': 'Client data, character profiles (charext.data.ts) at {c}', 'data_voice': 'Client data, voice lines (charvoice.data.ts) at {c}',
        'data_chain': 'Client data, quest chains (questchain.data.ts) at {c}', 'data_quest': 'Client data, quest dialogue (quest.data.ts) at {c}',
        'data_text': 'Client text in five languages (translations.data.ts) at {c}', 'notice': '{title}',
        'gamewith': 'GameWith: {title}', 'gw_bosses': 'Story Bosses List', 'gw_genie': 'Geniemon Pet Map Location & Upgrade Guide',
        'item': 'Item', 'value': 'Value', 'basic': 'Basic information', 'quality': 'Quality', 'star': '{n}-Star', 'maxlv': 'Maximum level',
        'cd': 'Active skill cooldown', 'sec': '{n} s', 'active': 'Active skill', 'passive': 'Passive', 'flavour': 'Description',
        'g_desc': '{name} is a {q}-Star Geniemon with a maximum level of {lv}.',
        'g_caveat': 'A skill value that changes is given as the five values of the client data, in its order, separated by slashes.',
        'g_index_title': 'Geniemons', 'g_index_desc': 'Duet Night Abyss Geniemons: {n} with skills, {lo}-Star to {hi}-Star, and {m} Inactive Geniemons.',
        'g_index_caveat': 'Inactive Geniemons have no skills; the other Geniemons each have an active skill and a passive.',
        'g_list': 'Geniemons with skills', 'g_inactive': 'Inactive Geniemons', 'g_col': ['Geniemon', 'Quality', 'Maximum level'],
        'e_title': 'Enemies', 'e_desc': 'Duet Night Abyss enemies by type: {b} bosses, {e} elite and {o} other enemies.',
        'e_caveat': 'The type is the client data’s class of the enemy: a boss, an elite enemy, or neither.',
        'e_boss': 'Bosses', 'e_elite': 'Elite enemies', 'e_other': 'Other enemies', 'e_col': 'Name',
        'p_desc': '{name} has {a} profile entries and {v} voice lines.',
        'p_caveat': 'Each profile entry unlocks under the condition the table gives: a character level, and for some entries a quest.',
        'p_entries': 'Profile entries', 'p_unlock': 'Unlocks', 'p_entry': 'Entry', 'p_voice': 'Voice lines',
        'p_index_title': 'Character profiles', 'p_index_desc': 'Profiles and voice lines of the {n} Duet Night Abyss characters up to version {v}.',
        'p_index_caveat': 'Profile entries unlock with character level and, for some entries, a quest.',
        'p_col': ['Character', 'Profile entries', 'Voice lines'],
        's_title': '{name}', 's_desc_ep': '{name} is a quest of {chapter}, {number}: {episode}.', 's_desc': '{name} is a quest of {chapter}.',
        's_caveat': 'The game fills in names in braces such as {nickname}.',
        's_index_title': 'Story', 's_index_desc': 'Duet Night Abyss story quests: {n} quest chains of {k} chapters with their dialogue.',
        's_index_caveat': 'The dialogue is the client’s text in each language; a name in braces, such as {nickname}, is one the game fills in.',
        's_col': ['Quest', 'Part'], 'and': ', ',
    },
    'zh-TW': {
        'applies': '《二重螺旋》{v} 版，國際服；名稱、數值與遊戲文字取自提交 {c} 的用戶端資料',
        'data_abyss': '用戶端資料：深淵賽季（abyss.data.ts），提交 {c}', 'data_pet': '用戶端資料：魔靈（pet.data.ts），提交 {c}', 'data_monster': '用戶端資料：敵人（monster.data.ts），提交 {c}',
        'data_ext': '用戶端資料：角色檔案（charext.data.ts），提交 {c}', 'data_voice': '用戶端資料：角色語音（charvoice.data.ts），提交 {c}',
        'data_chain': '用戶端資料：任務鏈（questchain.data.ts），提交 {c}', 'data_quest': '用戶端資料：任務對白（quest.data.ts），提交 {c}',
        'data_text': '用戶端五種語言文字（translations.data.ts），提交 {c}', 'notice': '{title}（英文）',
        'gamewith': 'GameWith：{title}（英文）', 'gw_bosses': 'Story Bosses List', 'gw_genie': 'Geniemon Pet Map Location & Upgrade Guide',
        'item': '項目', 'value': '內容', 'basic': '基本資料', 'quality': '品質', 'star': '{n} 星', 'maxlv': '最高等級',
        'cd': '主動技能冷卻時間', 'sec': '{n} 秒', 'active': '主動技能', 'passive': '被動', 'flavour': '描述',
        'g_desc': '{name}是 {q} 星魔靈，最高等級 {lv}。',
        'g_caveat': '會變化的技能數值依用戶端資料的順序列出其五個值，以斜線分隔。',
        'g_index_title': '魔靈', 'g_index_desc': '《二重螺旋》的魔靈：有技能的 {n} 隻，{lo} 星到 {hi} 星，以及 {m} 隻失活魔靈。',
        'g_index_caveat': '失活魔靈沒有技能；其他魔靈各有一個主動技能與一個被動。',
        'g_list': '有技能的魔靈', 'g_inactive': '失活魔靈', 'g_col': ['魔靈', '品質', '最高等級'],
        'e_title': '敵人列表', 'e_desc': '《二重螺旋》的敵人依類型分：首領 {b} 名、精英 {e} 名、其他 {o} 名。',
        'e_caveat': '類型是用戶端資料對敵人的分類：首領、精英，或兩者皆非。',
        'e_boss': '首領', 'e_elite': '精英敵人', 'e_other': '其他敵人', 'e_col': '名稱',
        'p_desc': '{name}有 {a} 則檔案與 {v} 句語音。',
        'p_caveat': '每則檔案依表中的條件解鎖：角色等級，部分檔案另需完成任務。',
        'p_entries': '檔案', 'p_unlock': '解鎖條件', 'p_entry': '檔案', 'p_voice': '語音',
        'p_index_title': '角色檔案', 'p_index_desc': '《二重螺旋》至 {v} 版 {n} 名角色的檔案與語音。',
        'p_index_caveat': '檔案隨角色等級解鎖，部分檔案另需完成任務。',
        'p_col': ['角色', '檔案', '語音'],
        's_title': '{name}', 's_desc_ep': '{name}是{chapter}{number}「{episode}」的任務。', 's_desc': '{name}是{chapter}的任務。',
        's_caveat': '對白是用戶端的繁體中文文字；大括號裡的名稱（如 {nickname}）由遊戲代入。',
        's_index_title': '劇情', 's_index_desc': '《二重螺旋》的劇情任務：{k} 個篇章的 {n} 條任務鏈與其對白。',
        's_index_caveat': '對白是用戶端各語言的文字；大括號裡的名稱（如 {nickname}）由遊戲代入。',
        's_col': ['任務', '章節'], 'and': '、',
    },
    'zh-CN': {
        'applies': '《二重螺旋》{v} 版，国际服；名称、数值与游戏文字取自提交 {c} 的客户端数据',
        'data_abyss': '客户端数据：深渊赛季（abyss.data.ts），提交 {c}', 'data_pet': '客户端数据：魔灵（pet.data.ts），提交 {c}', 'data_monster': '客户端数据：敌人（monster.data.ts），提交 {c}',
        'data_ext': '客户端数据：角色档案（charext.data.ts），提交 {c}', 'data_voice': '客户端数据：角色语音（charvoice.data.ts），提交 {c}',
        'data_chain': '客户端数据：任务链（questchain.data.ts），提交 {c}', 'data_quest': '客户端数据：任务对白（quest.data.ts），提交 {c}',
        'data_text': '客户端五种语言文字（translations.data.ts），提交 {c}', 'notice': '{title}（英文）',
        'gamewith': 'GameWith：{title}（英文）', 'gw_bosses': 'Story Bosses List', 'gw_genie': 'Geniemon Pet Map Location & Upgrade Guide',
        'item': '项目', 'value': '内容', 'basic': '基本资料', 'quality': '品质', 'star': '{n} 星', 'maxlv': '最高等级',
        'cd': '主动技能冷却时间', 'sec': '{n} 秒', 'active': '主动技能', 'passive': '被动', 'flavour': '描述',
        'g_desc': '{name}是 {q} 星魔灵，最高等级 {lv}。',
        'g_caveat': '会变化的技能数值按客户端数据的顺序列出其五个值，以斜线分隔。',
        'g_index_title': '魔灵', 'g_index_desc': '《二重螺旋》的魔灵：有技能的 {n} 只，{lo} 星到 {hi} 星，以及 {m} 只失活魔灵。',
        'g_index_caveat': '失活魔灵没有技能；其他魔灵各有一个主动技能与一个被动。',
        'g_list': '有技能的魔灵', 'g_inactive': '失活魔灵', 'g_col': ['魔灵', '品质', '最高等级'],
        'e_title': '敌人列表', 'e_desc': '《二重螺旋》的敌人按类型分：首领 {b} 名、精英 {e} 名、其他 {o} 名。',
        'e_caveat': '类型是客户端数据对敌人的分类：首领、精英，或两者都不是。',
        'e_boss': '首领', 'e_elite': '精英敌人', 'e_other': '其他敌人', 'e_col': '名称',
        'p_desc': '{name}有 {a} 则档案与 {v} 句语音。',
        'p_caveat': '每则档案按表中的条件解锁：角色等级，部分档案另需完成任务。',
        'p_entries': '档案', 'p_unlock': '解锁条件', 'p_entry': '档案', 'p_voice': '语音',
        'p_index_title': '角色档案', 'p_index_desc': '《二重螺旋》至 {v} 版 {n} 名角色的档案与语音。',
        'p_index_caveat': '档案随角色等级解锁，部分档案另需完成任务。',
        'p_col': ['角色', '档案', '语音'],
        's_title': '{name}', 's_desc_ep': '{name}是{chapter}{number}“{episode}”的任务。', 's_desc': '{name}是{chapter}的任务。',
        's_caveat': '对白是客户端的简体中文文字；大括号里的名称（如 {nickname}）由游戏代入。',
        's_index_title': '剧情', 's_index_desc': '《二重螺旋》的剧情任务：{k} 个篇章的 {n} 条任务链与其对白。',
        's_index_caveat': '对白是客户端各语言的文字；大括号里的名称（如 {nickname}）由游戏代入。',
        's_col': ['任务', '章节'], 'and': '、',
    },
    'ja': {
        'applies': 'デュエットナイトアビス {v}、グローバル版。名称・数値・ゲーム内テキストはコミット {c} のクライアントデータによる',
        'data_abyss': 'クライアントデータ：アビスのシーズン（abyss.data.ts）、コミット {c}', 'data_pet': 'クライアントデータ：ジェネモン（pet.data.ts）、コミット {c}', 'data_monster': 'クライアントデータ：敵（monster.data.ts）、コミット {c}',
        'data_ext': 'クライアントデータ：キャラクタープロファイル（charext.data.ts）、コミット {c}', 'data_voice': 'クライアントデータ：ボイス（charvoice.data.ts）、コミット {c}',
        'data_chain': 'クライアントデータ：クエストチェーン（questchain.data.ts）、コミット {c}', 'data_quest': 'クライアントデータ：クエストの会話（quest.data.ts）、コミット {c}',
        'data_text': 'クライアントの5言語テキスト（translations.data.ts）、コミット {c}', 'notice': '{title}（英語）',
        'gamewith': 'GameWith：{title}（英語）', 'gw_bosses': 'Story Bosses List', 'gw_genie': 'Geniemon Pet Map Location & Upgrade Guide',
        'item': '項目', 'value': '内容', 'basic': '基本情報', 'quality': '品質', 'star': '星{n}', 'maxlv': '最大レベル',
        'cd': 'アクティブスキルのクールタイム', 'sec': '{n}秒', 'active': 'アクティブスキル', 'passive': 'パッシブ', 'flavour': '説明',
        'g_desc': '{name}は星{q}のジェネモンで、最大レベルは {lv}。',
        'g_caveat': '変化するスキルの数値は、クライアントデータの5つの値をその順に、スラッシュで区切って示す。',
        'g_index_title': 'ジェネモン', 'g_index_desc': 'デュエットナイトアビスのジェネモン：スキルを持つ {n} 体（星{lo}〜星{hi}）と非活性化ジェネモン {m} 体。',
        'g_index_caveat': '非活性化ジェネモンにスキルはなく、ほかのジェネモンはアクティブスキルとパッシブを1つずつ持つ。',
        'g_list': 'スキルを持つジェネモン', 'g_inactive': '非活性化ジェネモン', 'g_col': ['ジェネモン', '品質', '最大レベル'],
        'e_title': '敵一覧', 'e_desc': 'デュエットナイトアビスの敵はボス {b} 体、精鋭 {e} 体、その他 {o} 体。',
        'e_caveat': 'タイプはクライアントデータによる敵の分類で、ボス、精鋭、そのどちらでもないもの。',
        'e_boss': 'ボス', 'e_elite': '精鋭の敵', 'e_other': 'その他の敵', 'e_col': '名称',
        'p_desc': '{name}のプロファイルは {a} 件、ボイスは {v} 件。',
        'p_caveat': 'プロファイルの各項目は表の条件で解放される。キャラクターレベルのほか、一部はクエストの完了も必要。',
        'p_entries': 'プロファイル', 'p_unlock': '解放条件', 'p_entry': '項目', 'p_voice': 'ボイス',
        'p_index_title': 'キャラクタープロファイル', 'p_index_desc': 'デュエットナイトアビスのバージョン {v} までのキャラクター {n} 人のプロファイルとボイス。',
        'p_index_caveat': 'プロファイルはキャラクターレベルで解放され、一部はクエストの完了も必要。',
        'p_col': ['キャラクター', 'プロファイル', 'ボイス'],
        's_title': '{name}', 's_desc_ep': '{name}は{chapter} {number}「{episode}」のクエスト。', 's_desc': '{name}は{chapter}のクエスト。',
        's_caveat': '会話はクライアントの日本語テキスト。波括弧の名前（{nickname} など）はゲームが当てはめる。',
        's_index_title': 'ストーリー', 's_index_desc': 'デュエットナイトアビスのストーリークエスト：{k} 編の {n} 本のクエストチェーンとその会話。',
        's_index_caveat': '会話はクライアントの各言語のテキスト。波括弧の名前（{nickname} など）はゲームが当てはめる。',
        's_col': ['クエスト', '章'], 'and': '、',
    },
    'ko': {
        'applies': '듀엣 나이트 어비스 {v}, 글로벌 서버. 이름·수치·게임 텍스트는 커밋 {c}의 클라이언트 데이터 기준',
        'data_abyss': '클라이언트 데이터: 심연 시즌(abyss.data.ts), 커밋 {c}', 'data_pet': '클라이언트 데이터: 마령(pet.data.ts), 커밋 {c}', 'data_monster': '클라이언트 데이터: 적(monster.data.ts), 커밋 {c}',
        'data_ext': '클라이언트 데이터: 캐릭터 자료(charext.data.ts), 커밋 {c}', 'data_voice': '클라이언트 데이터: 음성(charvoice.data.ts), 커밋 {c}',
        'data_chain': '클라이언트 데이터: 퀘스트 체인(questchain.data.ts), 커밋 {c}', 'data_quest': '클라이언트 데이터: 퀘스트 대화(quest.data.ts), 커밋 {c}',
        'data_text': '클라이언트 5개 언어 텍스트(translations.data.ts), 커밋 {c}', 'notice': '{title}(영어)',
        'gamewith': 'GameWith: {title}(영어)', 'gw_bosses': 'Story Bosses List', 'gw_genie': 'Geniemon Pet Map Location & Upgrade Guide',
        'item': '항목', 'value': '내용', 'basic': '기본 정보', 'quality': '품질', 'star': '{n}성', 'maxlv': '최대 레벨',
        'cd': '액티브 스킬 재사용 대기시간', 'sec': '{n}초', 'active': '액티브 스킬', 'passive': '패시브', 'flavour': '설명',
        'g_desc': '{name}은(는) {q}성 마령으로, 최대 레벨은 {lv}이다.',
        'g_caveat': '변하는 스킬 수치는 클라이언트 데이터의 다섯 값을 그 순서대로 슬래시로 구분해 표시한다.',
        'g_index_title': '마령', 'g_index_desc': '듀엣 나이트 어비스의 마령: 스킬이 있는 {n}마리({lo}성~{hi}성)와 비활성 마령 {m}마리.',
        'g_index_caveat': '비활성 마령은 스킬이 없고, 다른 마령은 액티브 스킬과 패시브를 하나씩 가진다.',
        'g_list': '스킬이 있는 마령', 'g_inactive': '비활성 마령', 'g_col': ['마령', '품질', '최대 레벨'],
        'e_title': '적 목록', 'e_desc': '듀엣 나이트 어비스의 적은 보스 {b}명, 정예 {e}명, 그 밖의 적 {o}명이다.',
        'e_caveat': '유형은 클라이언트 데이터의 적 분류로, 보스, 정예, 또는 둘 다 아닌 것이다.',
        'e_boss': '보스', 'e_elite': '정예 적', 'e_other': '기타 적', 'e_col': '이름',
        'p_desc': '{name}의 자료는 {a}개, 음성은 {v}개다.',
        'p_caveat': '각 자료는 표의 조건으로 해제된다. 캐릭터 레벨이며, 일부 자료는 퀘스트 완료도 필요하다.',
        'p_entries': '자료', 'p_unlock': '해제 조건', 'p_entry': '항목', 'p_voice': '음성',
        'p_index_title': '캐릭터 자료', 'p_index_desc': '듀엣 나이트 어비스 {v} 버전까지의 캐릭터 {n}명의 자료와 음성.',
        'p_index_caveat': '자료는 캐릭터 레벨로 해제되며, 일부는 퀘스트 완료도 필요하다.',
        'p_col': ['캐릭터', '자료', '음성'],
        's_title': '{name}', 's_desc_ep': '{name}은(는) {chapter} {number} 「{episode}」의 퀘스트다.', 's_desc': '{name}은(는) {chapter}의 퀘스트다.',
        's_caveat': '대화는 클라이언트의 한국어 텍스트이며, 중괄호 안의 이름({nickname} 등)은 게임이 채워 넣는다.',
        's_index_title': '스토리', 's_index_desc': '듀엣 나이트 어비스의 스토리 퀘스트: {k}개 편의 퀘스트 체인 {n}개와 그 대화.',
        's_index_caveat': '대화는 클라이언트의 각 언어 텍스트이며, 중괄호 안의 이름({nickname} 등)은 게임이 채워 넣는다.',
        's_col': ['퀘스트', '장'], 'and': ', ',
    },
}


for lang, (npc_source, char_source) in DATA_LABELS.items():
    T[lang].update(data_npc=npc_source, data_char=char_source)


class Text:
    """The client's text in each language, by the rules of the module docstring."""

    def __init__(self, cache):
        self.cache = cache
        self.tr = {c: self.load(f'translations-{c}.json') for c in CODE.values()}
        self.tables = {}
        ja = list(self.tr['Ja'].values())
        for stem in ('charext', 'charvoice', 'quest'):
            self.tables[stem] = {c: self.load(f'{stem}-{c}.json') for c in CODE.values()}
            ja += self.tables[stem]['Ja'].values()
        self.ja = '\n'.join(ja)
        self.npc = {n['id']: n for n in self.load('npc.json')}

    def load(self, name):
        return json.loads((self.cache / name).read_text('utf-8'))

    def _pick(self, table, key, zh, lang):
        if lang == 'zh-CN' or zh is None:
            return zh
        got = table[CODE[lang]].get(key)
        if got is not None:
            return got
        if lang == 'zh-TW' or not re.search(r'[\u4e00-\u9fffA-Za-z]', re.sub(r'\{[^{}]*\}', '', strip_markup(zh))):
            # Absent in Traditional Chinese, or a line of punctuation only, which every language writes alike.
            return zh
        if lang == 'ja' and strip_markup(zh) in self.ja:
            return zh
        return None

    def name(self, zh, lang):
        return self._pick(self.tr, zh, zh, lang)

    def row(self, stem, key, zh, lang):
        return self._pick(self.tables[stem], key, zh, lang)


def strip_markup(s):
    """The client's inline markup (<H>…</>, <W>, <blue>) is left out; its text stays."""
    return strip_game_markup(s)


def game(s):
    """Game text for Markdown: markup removed, gender choices shown as both forms, characters Markdown reads escaped."""
    s = strip_markup(s)
    s = re.sub(r'\{[^{}:：]+[:：]([^{}|]*)\|([^{}]*)\}', r'\1/\2', s)
    s = s.replace('\\', '\\\\')
    return re.sub(r'([*_`\[\]<>#])', r'\\\1', s)


def quote(s):
    lines = [game(line.strip()) for line in s.replace('\\n', '\n').split('\n') if line.strip()]
    return '\n>\n'.join('> ' + line for line in lines)


def num(x):
    s = f'{x:.4f}'.rstrip('0').rstrip('.')
    return s if s not in ('', '-0') else '0'


def fill(text, values):
    """The client's skill text with each {} or {%} replaced by its values, in the data's order."""
    marks = list(re.finditer(r'\{%?\}', text))
    if len(marks) != len(values):
        raise SystemExit(f'skill text has {len(marks)} values to fill, the data {len(values)}: {text}')
    out, at = [], 0
    for m, vals in zip(marks, values):
        shown = [num(v * 100) + '%' if m.group() == '{%}' else num(v) for v in vals]
        out.append(text[at:m.start()] + ('/'.join(shown) if len(set(shown)) > 1 else shown[0]))
        at = m.end()
    return ''.join(out) + text[at:]


def slug_of(en):
    s = re.sub(r'[^a-z0-9]+', '-', en.lower().replace('ⅱ', 'ii').replace('ⅲ', 'iii').replace('ⅰ', 'i')).strip('-')
    if not s:
        raise SystemExit(f'no slug for {en!r}')
    return s


def names_of(text, zh):
    out = {}
    for lang, _ in LOCALES:
        n = text.name(zh, lang)
        if n:
            out[lang] = n
    if 'en' not in out:
        raise SystemExit(f'no English client name for {zh}')
    return out


def aliases(names, title):
    out = []
    for lang, _ in LOCALES:
        n = names.get(lang)
        if n and n != title and n not in out:
            out.append(n)
    return out


def section_dir(dir_, section):
    return (DOCS / dir_ / section) if dir_ else (DOCS / section)


def evidence_sources(t, ev):
    if ev['by'] == 'notice':
        return [notice_source(t, ev['notice'])]
    if ev['by'] == 'secondary':
        key = 'gw_bosses' if ev['url'].endswith('71352') else 'gw_genie'
        return [{'title': t['gamewith'].format(title=t[key]), 'url': ev['url']}]
    return []


def unique_sources(items):
    seen, out = set(), []
    for s in items:
        if s['url'] not in seen:
            seen.add(s['url'])
            out.append(s)
    return out


# ---------------------------------------------------------------- Geniemons

def geniemons(text, released, rec, latest):
    pets = text.load('pet.json')
    ok = released['geniemons']
    listed, inactive = {}, {}
    for p in pets:
        kind = PREFIX.sub('', p['名称']).split('·')[0]
        if kind not in ok:
            continue
        if p['类型'] == 2:
            inactive.setdefault(p['名称'], p)
        elif p['类型'] == 1 and p.get('主动') and p['名称'] not in listed:
            listed[p['名称']] = dict(p, kind=kind)
    pages = []
    for zh, p in listed.items():
        names = names_of(text, zh)
        pages.append({'zh': zh, 'slug': slug_of(names['en']), 'names': names, 'quality': p['品质'], 'maxLevel': p['最大等级'],
                      'cd': p['主动'].get('cd'), 'active': p['主动'], 'passive': p.get('被动'), 'description': p['描述'],
                      'evidence': ok[p['kind']]})
    pages.sort(key=lambda g: (-g['quality'], g['slug']))
    if len({g['slug'] for g in pages}) != len(pages):
        raise SystemExit('two Geniemons share a slug')
    inactive_rows = [{'zh': zh, 'names': names_of(text, zh), 'quality': p['品质'], 'evidence': ok[PREFIX.sub('', zh).split('·')[0]]}
                     for zh, p in inactive.items()]
    return pages, inactive_rows


def geniemon_page(g, text, lang, rec, latest, pet_details, dir_):
    t = T[lang]
    name = name_in(g['names'], lang)
    desc = t['g_desc'].format(name=name, q=g['quality'], lv=g['maxLevel'])
    caveat = t['g_caveat']
    if lang == 'ko':
        desc = ko(desc)
    fm = {
        'title': name, 'description': desc, 'appliesTo': t['applies'].format(v=latest, c=rec['data']['commit'][:10]),
        'caveat': caveat, 'lastVerified': '2026-12-20', 'aliases': aliases(g['names'], name),
        'sources': data_sources(t, rec, [('data_pet', 'pet.data.ts'), ('data_text', 'translations.data.ts')]) + evidence_sources(t, g['evidence']),
    }
    rows = [(t['quality'], t['star'].format(n=g['quality'])), (t['maxlv'], str(g['maxLevel']))]
    if g['cd']:
        rows.append((t['cd'], t['sec'].format(n=num(g['cd']))))
    body = [f"## {t['basic']}\n", f"| {t['item']} | {t['value']} |\n| --- | --- |"] + [f'| {cell(a)} | {cell(b)} |' for a, b in rows] + ['']
    for key, label in (('active', 'active'), ('passive', 'passive')):
        skill = g.get(key)
        if not skill:
            continue
        s = text.name(skill['描述'], lang)
        if s:
            body += [f'## {t[label]}\n', quote(fill(s, skill.get('值') or [])), '']
    body += pet_details.page_sections(g, lang, dir_)
    d = text.name(g['description'], lang)
    if d:
        body += [f"## {t['flavour']}\n", quote(d), '']
    return frontmatter(fm) + '\n\n' + '\n'.join(body).rstrip() + '\n'


def geniemon_index(pages, inactive, lang, dir_, rec, latest, pet_details):
    t = T[lang]
    qs = [g['quality'] for g in pages]
    desc = t['g_index_desc'].format(n=len(pages), lo=min(qs), hi=max(qs), m=len(inactive))
    evid = unique_sources(s for g in pages + inactive for s in evidence_sources(t, g['evidence']))
    fm = {
        'title': t['g_index_title'], 'description': desc, 'appliesTo': t['applies'].format(v=latest, c=rec['data']['commit'][:10]),
        'caveat': t['g_index_caveat'], 'lastVerified': '2026-12-20',
        'sources': data_sources(t, rec, [('data_pet', 'pet.data.ts'), ('data_text', 'translations.data.ts'),
                                        ('data_quest', 'quest.data.ts'), ('data_chain', 'questchain.data.ts')]) + evid,
    }
    # One row per quality, so that every Geniemon's link falls within the first 5,000 characters.
    body = [f"## {t['g_list']}\n", f"| {t['g_col'][1]} | {t['g_col'][0]} |", '| --- | --- |']
    for qual in sorted({g['quality'] for g in pages}, reverse=True):
        names = t['and'].join(f"[{cell(name_in(g['names'], lang))}]({link(dir_, 'geniemons/' + g['slug'])})" for g in pages if g['quality'] == qual)
        body.append(f"| {t['star'].format(n=qual)} | {names} |")
    body += pet_details.index_sections(lang, dir_)
    return frontmatter(fm) + '\n\n' + '\n'.join(body).rstrip() + '\n'


# ---------------------------------------------------------------- Enemies

def enemies(text, released):
    ok = released['enemies']
    rows, seen = [], set()
    for m in text.load('monster.json'):
        if 'gallery' not in m.get('source', []) or m['n'] not in ok or m['n'] in seen:
            continue
        seen.add(m['n'])
        kind = 'boss' if m.get('t') == 'Boss' else 'elite' if m.get('t') in ('Elite_Monster', 'Rescue_Elite_Monster') else 'other'
        rows.append({'zh': m['n'], 'names': names_of(text, m['n']), 'type': kind, 'evidence': ok[m['n']]})
    return rows


def enemy_page(rows, lang, rec, latest):
    t = T[lang]
    by = {k: [r for r in rows if r['type'] == k] for k in ('boss', 'elite', 'other')}
    desc = t['e_desc'].format(b=len(by['boss']), e=len(by['elite']), o=len(by['other']))
    evid = unique_sources(s for r in rows for s in evidence_sources(t, r['evidence']))
    has_abyss = any(r['evidence']['by'] == 'abyss' for r in rows)
    files = [('data_monster', 'monster.data.ts'), ('data_text', 'translations.data.ts')]
    fm = {
        'title': t['e_title'], 'description': desc, 'appliesTo': t['applies'].format(v=latest, c=rec['data']['commit'][:10]),
        'caveat': t['e_caveat'], 'lastVerified': '2026-12-20',
        'sources': data_sources(t, rec, files) + (data_sources(t, rec, [('data_abyss', 'abyss.data.ts')]) if has_abyss else []) + evid,
    }
    order = [lang] + [l for l, _ in LOCALES if l != lang]
    head = [LABEL[l] for l in order]
    body = []
    for k, label in (('boss', 'e_boss'), ('elite', 'e_elite'), ('other', 'e_other')):
        if not by[k]:
            continue
        body += [f'## {t[label]}\n', '| ' + ' | '.join(head) + ' |', '|' + ' --- |' * len(head)]
        for r in by[k]:
            body.append('| ' + ' | '.join(cell(r['names'].get(l, '—')) for l in order) + ' |')
        body.append('')
    return frontmatter(fm) + '\n\n' + '\n'.join(body).rstrip() + '\n'


# The language of each name column, in that language.
LABEL = {'en': 'English', 'zh-TW': '繁體中文', 'zh-CN': '简体中文', 'ja': '日本語', 'ko': '한국어'}


# ---------------------------------------------------------------- Profiles and voice lines

def profiles(text, chars):
    ext = text.load('charext.json')
    voice = text.load('charvoice.json')
    by_id = {c['id']: c for c in chars}
    out = []
    for c in chars:
        entries = [e for e in ext if e['charId'] == c['id']]
        lines = [v for v in voice if v['charId'] == c['id'] and not v.get('hide') and (v.get('companioCharId') is None or v['companioCharId'] in by_id)]
        out.append({'char': c, 'entries': sorted(entries, key=lambda e: e['id']), 'voice': sorted(lines, key=lambda v: v['id']),
                    'companions': {v['companioCharId']: by_id[v['companioCharId']] for v in lines if v.get('companioCharId') is not None}})
    return out


def profile_text(text, stem, row, field, lang):
    got = text.row(stem, f"{row['id']}#{field}", row[field], lang)
    if got is None:
        raise SystemExit(f'{stem} {row["id"]}#{field}: no client text in {lang}')
    return got


def profile_page(p, text, lang, rec, latest):
    t = T[lang]
    c = p['char']
    name = name_in(c['names'], lang)
    title = PROFILE_TITLE[lang].format(name=name)
    locale = dict(LOCALES)[lang]
    desc = t['p_desc'].format(name=name, a=len(p['entries']), v=len(p['voice']))
    if lang == 'ko':
        desc = ko(desc)
    titles = [PROFILE_TITLE[l].format(name=name_in(c['names'], l)) for l, _ in LOCALES]
    fm = {
        'title': title, 'description': desc, 'appliesTo': t['applies'].format(v=latest, c=rec['data']['commit'][:10]),
        'caveat': t['p_caveat'], 'lastVerified': '2026-12-20', 'aliases': [x for x in dict.fromkeys(titles) if x != title],
        'sources': data_sources(t, rec, [('data_ext', 'charext.data.ts'), ('data_voice', 'charvoice.data.ts'), ('data_char', 'char.data.ts'), ('data_text', 'translations.data.ts')]),
    }
    body = [f"- [{game(name)}]({link(locale, 'characters/' + c['slug'])})", '',
            f"## {t['p_entries']}\n", f"| {t['p_entry']} | {t['p_unlock']} |", '| --- | --- |']
    for e in p['entries']:
        body.append(f"| {cell(game(profile_text(text, 'charext', e, 'name', lang)))} | {cell(game(profile_text(text, 'charext', e, 'unlock', lang)))} |")
    body.append('')
    for e in p['entries']:
        body += [f"### {game(profile_text(text, 'charext', e, 'name', lang))}\n", quote(profile_text(text, 'charext', e, 'text', lang)), '']
    body.append(f"## {t['p_voice']}\n")
    for v in p['voice']:
        body.append(f"### {game(profile_text(text, 'charvoice', v, 'name', lang))}\n")
        if other := p['companions'].get(v.get('companioCharId')):
            body += [f"- [{game(name_in(other['names'], lang))}]({link(locale, 'characters/' + other['slug'])})", '']
        body += [quote(profile_text(text, 'charvoice', v, 'text', lang)), '']
    return frontmatter(fm) + '\n\n' + '\n'.join(body).rstrip() + '\n'


def profile_index(ps, lang, dir_, rec, latest):
    t = T[lang]
    fm = {
        'title': t['p_index_title'], 'description': t['p_index_desc'].format(n=len(ps), v=latest),
        'appliesTo': t['applies'].format(v=latest, c=rec['data']['commit'][:10]), 'caveat': t['p_index_caveat'], 'lastVerified': TODAY,
        'sources': data_sources(t, rec, [('data_ext', 'charext.data.ts'), ('data_voice', 'charvoice.data.ts')]),
    }
    body = ['| ' + ' | '.join(t['p_col']) + ' |', '| --- | --- | --- |']
    for p in ps:
        c = p['char']
        body.append(f"| [{cell(name_in(c['names'], lang))}]({link(dir_, 'profiles/' + c['slug'])}) | {len(p['entries'])} | {len(p['voice'])} |")
    return frontmatter(fm) + '\n\n' + '\n'.join(body) + '\n'


# ---------------------------------------------------------------- Story

def story(text, released):
    chains = {c['id']: c for c in text.load('questchain.json')}
    quests = {s['id']: s for s in text.load('quest.json')}
    out = []
    for cid, info in released['story'].items():
        c = chains[int(cid)]
        names = names_of(text, c['name'])
        out.append({'id': c['id'], 'slug': slug_of(names['en']), 'names': names, 'chapter': names_of(text, c['chapterName']),
                    'number': names_of(text, c['chapterNumber']) if c.get('chapterNumber') else None,
                    'episode': names_of(text, c['episode']) if c.get('episode') and c['episode'] != c['name'] else None,
                    'quests': quests[c['id']]['quests'], 'notice': info['notice'], 'npc': c.get('npc')})
    if len({s['slug'] for s in out}) != len(out):
        raise SystemExit('two story chains share a slug')
    order = list(dict.fromkeys(c['chapterName'] for c in chains.values()))
    out.sort(key=lambda s: (order.index(chains[s['id']]['chapterName']), s['id']))
    return out


def dialogue(text, d, lang, node_id, links, titles, depth=0):
    """One line of dialogue, or a choice and the choices under it, as blockquote lines."""
    out = []
    if 'content' in d and 'type' not in d:
        key = f"{d['id']}#option" if depth else str(d['id'])
        line = text.row('quest', key, d.get('content', ''), lang)
        if line is None:
            raise SystemExit(f'quest line {key}: no client text in {lang}')
        title = titles.get((node_id, d['id']))
        line = game(line).replace('\n', '<br>').rstrip()
        if depth:
            notes = []
            for field in ('impr', 'imprCheck'):
                if field in d:
                    _, category, value = d[field]
                    label = text.name(IMPRESSION[category], lang)
                    if label is None:
                        raise SystemExit(f'no client translation for {category} in {lang}')
                    if field == 'impr':
                        notes.append(f"{text.name('印象', lang)} · {label} +{value}")
                    else:
                        notes.append(f'{LABELS[lang][2]} · {label} {value}')
            if target := links.get((node_id, d.get('next'))):
                notes.append(target)
            suffix = ' (' + ' · '.join(notes) + ')' if notes else ''
            prefix = f'**{title}** · ' if title else ''
            out.append('> ' + '  ' * (depth - 1) + '- ' + prefix + line + suffix)
        elif line.strip():
            # The speaker: the line's own speaker name, else the name of its NPC (npc.data.ts).
            if d.get('speakerName'):
                who = text.row('quest', f"{d['id']}#speaker", d['speakerName'], lang)
            else:
                npc_name = text.npc.get(d.get('npc'), {}).get('name')
                who = text.name(npc_name, lang) if npc_name else None
                if npc_name and who is None:
                    raise SystemExit(f"NPC {d['npc']} ({npc_name}): no client name in {lang}")
            who = strip_markup(who).strip()
            sep = ': ' if lang in ('en', 'ko') else '：'
            if title:
                out += [f'### {title}', '']
            out.append('> ' + (f'**{game(who)}**{sep}' if who else '') + line)
    for o in d.get('options') or []:
        out += dialogue(text, o, lang, node_id, links, titles, depth + 1)
    return out


def investigation_rows(story):
    """Associate each question with the clue records it explicitly references."""
    nodes = [node for quest in story['quests'] for node in quest.get('nodes') or []]
    clues = {clue['id']: clue for node in nodes for clue in node.get('answers') or []}
    for node in nodes:
        for question in node.get('questions') or []:
            answers = [clues[key] for key in question['answers'] if key in clues and clues[key]['qid'] == question['id']]
            yield question, answers


def investigations(story, text, lang):
    body = []
    for question, clues in investigation_rows(story):
        if not body:
            body += [f"## {LABELS[lang][1]}", '']
        body += [quote(profile_text(text, 'quest', question, 'tips', lang)), '']
        for clue in clues:
            name = profile_text(text, 'quest', clue, 'name', lang)
            desc = profile_text(text, 'quest', clue, 'desc', lang)
            body += [f"### {game(name)}", '', quote(desc), '']
    return body


def story_page(s, text, lang, rec, latest):
    t = T[lang]
    name = name_in(s['names'], lang)
    chapter = name_in(s['chapter'], lang)
    if s['number'] and s['episode']:
        desc = t['s_desc_ep'].format(name=name, chapter=chapter, number=name_in(s['number'], lang), episode=name_in(s['episode'], lang))
    else:
        desc = t['s_desc'].format(name=name, chapter=chapter)
    if lang == 'ko':
        desc = ko(desc)
    fm = {
        'title': name, 'description': desc, 'appliesTo': t['applies'].format(v=latest, c=rec['data']['commit'][:10]),
        'caveat': t['s_caveat'], 'lastVerified': '2026-12-20', 'aliases': aliases(s['names'], name),
        'sources': [notice_source(t, s['notice'])] + data_sources(t, rec, [('data_chain', 'questchain.data.ts'), ('data_quest', 'quest.data.ts'), ('data_npc', 'npc.data.ts'), ('data_text', 'translations.data.ts')]),
    }
    body = []
    if s['npc'] is not None:
        npc_name = text.name(text.npc[s['npc']]['name'], lang)
        if npc_name is None:
            raise SystemExit(f"quest NPC {s['npc']}: no client name in {lang}")
        body += [f"- **{LABELS[lang][0]}** · {game(npc_name.strip())}", '']
    page = link(dict(LOCALES)[lang], 'story/' + s['slug'])
    branch_number = 1
    for q in s['quests']:
        # A quest without a name (a chain's opening) has no heading of its own.
        qname = text.row('quest', f"{q['id']}#name", q['name'], lang) if q['name'] else ''
        if qname is None:
            raise SystemExit(f"quest {q['id']}: no client name in {lang}")
        # Each line is its own quotation, with the choices that follow it: one long quotation would be
        # taken for the article by a readability-style extractor. The skin joins a run of them into one panel.
        links, titles = choice_targets(q, lang, page, branch_number)
        branch_number += len(titles)
        blocks = []
        for node in q.get('nodes') or []:
            for d in node.get('dialogues') or []:
                if block := dialogue(text, d, lang, node['id'], links, titles):
                    blocks.append(block)
        objective = text.row('quest', f"{q['id']}#desc", q.get('desc'), lang)
        if not blocks and not objective:
            continue
        if qname:
            body.append(f'## {game(qname)}\n')
        if objective:
            body += [quote(objective), '']
        for b in blocks:
            body += b + ['']
    body += investigations(s, text, lang)
    return frontmatter(fm) + '\n\n' + '\n'.join(line.rstrip() for line in body).rstrip() + '\n'


def story_index(ss, lang, dir_, rec, latest):
    t = T[lang]
    chapters = list(dict.fromkeys(name_in(s['chapter'], lang) for s in ss))
    desc = t['s_index_desc'].format(n=len(ss), k=len(chapters))
    if lang == 'ko':
        desc = ko(desc)
    fm = {
        'title': t['s_index_title'], 'description': desc, 'appliesTo': t['applies'].format(v=latest, c=rec['data']['commit'][:10]),
        'caveat': t['s_index_caveat'], 'lastVerified': '2026-12-20',
        'sources': unique_sources([notice_source(t, s['notice']) for s in sorted(ss, key=lambda s: s['notice']['date'])])
        + data_sources(t, rec, [('data_chain', 'questchain.data.ts'), ('data_quest', 'quest.data.ts'), ('data_text', 'translations.data.ts')]),
    }
    body = []
    for ch in chapters:
        body += [f'## {cell(ch)}\n', '| ' + ' | '.join(t['s_col']) + ' |', '| --- | --- |']
        for s in ss:
            if name_in(s['chapter'], lang) != ch:
                continue
            part = ''
            if s['number'] and s['episode']:
                part = f"{name_in(s['number'], lang)}: {name_in(s['episode'], lang)}" if lang in ('en', 'ko') else f"{name_in(s['number'], lang)}「{name_in(s['episode'], lang)}」"
            body.append(f"| [{cell(name_in(s['names'], lang))}]({link(dir_, 'story/' + s['slug'])}) | {cell(part)} |")
        body.append('')
    return frontmatter(fm) + '\n\n' + '\n'.join(body).rstrip() + '\n'


# ---------------------------------------------------------------- main

def main():
    pin = json.loads((ROOT / 'records/pins.json').read_text('utf-8'))['dna-builder']
    cache = ROOT / 'cache/dna-builder' / pin['commit']
    text = Text(cache)
    released = json.loads((ROOT / 'records/released.json').read_text('utf-8'))
    latest = max(released['versions'], key=lambda v: tuple(int(x) for x in v.split('.')))
    rec = {'data': {'repo': pin['repo'], 'commit': pin['commit']}}
    side = json.loads((ROOT / 'src/sidebar.json').read_text('utf-8'))
    chars = [json.loads((ROOT / 'records/characters' / f'{s}.json').read_text('utf-8')) for s in side['characters']]

    g_pages, g_inactive = geniemons(text, released, rec, latest)
    e_rows = enemies(text, released)
    p_list = profiles(text, chars)
    s_list = story(text, released)
    pet_details = PetDetails(text, g_pages, g_inactive, s_list, PREFIX, game, quote)

    for lang, dir_ in LOCALES:
        for section in SECTIONS:
            base = section_dir(dir_, section)
            base.mkdir(parents=True, exist_ok=True)
            for old in base.glob('*.md'):
                old.unlink()
        gb = section_dir(dir_, 'geniemons')
        for g in g_pages:
            (gb / f"{g['slug']}.md").write_text(geniemon_page(g, text, lang, rec, latest, pet_details, dir_), 'utf-8')
        (gb / 'index.md').write_text(geniemon_index(g_pages, g_inactive, lang, dir_, rec, latest, pet_details), 'utf-8')
        (section_dir(dir_, 'enemies') / 'index.md').write_text(enemy_page(e_rows, lang, rec, latest), 'utf-8')
        pb = section_dir(dir_, 'profiles')
        for p in p_list:
            (pb / f"{p['char']['slug']}.md").write_text(profile_page(p, text, lang, rec, latest), 'utf-8')
        (pb / 'index.md').write_text(profile_index(p_list, lang, dir_, rec, latest), 'utf-8')
        sb = section_dir(dir_, 'story')
        for s in s_list:
            (sb / f"{s['slug']}.md").write_text(story_page(s, text, lang, rec, latest), 'utf-8')
        (sb / 'index.md').write_text(story_index(s_list, lang, dir_, rec, latest), 'utf-8')

    # What the pages list, for the checks (no game text beyond names).
    def dump(path, value):
        (ROOT / path).write_text(json.dumps(value, ensure_ascii=False, indent=1) + '\n', 'utf-8')
    dump('records/geniemons.json', {'_about': 'Written by pipeline/build_lore.py: the Geniemons the pages list, keyed by the client name.',
                                    'pages': [{k: g[k] for k in ('zh', 'slug', 'names', 'quality', 'maxLevel')} for g in g_pages],
                                    'inactive': [{k: g[k] for k in ('zh', 'names', 'quality')} for g in g_inactive]})
    dump('records/enemies.json', {'_about': 'Written by pipeline/build_lore.py: the enemies the page lists.',
                                  'enemies': [{k: r[k] for k in ('zh', 'names', 'type')} for r in e_rows]})
    dump('records/profiles.json', {'_about': 'Written by pipeline/build_lore.py: the profile pages, with their counts.',
                                   'profiles': [{'slug': p['char']['slug'], 'id': p['char']['id'], 'entries': len(p['entries']), 'voice': len(p['voice'])} for p in p_list]})
    dump('records/story.json', {'_about': 'Written by pipeline/build_lore.py: the story pages.',
                                'chains': [{'id': s['id'], 'slug': s['slug'], 'names': s['names'], 'chapter': s['chapter']} for s in s_list]})
    # The game text of these pages' headings and table cells, in each language: the prose ledger
    # does not read it (scripts/prose-site.mjs), and the unreleased-name check counts it as released text.
    lore = {}
    for lang, dir_ in LOCALES:
        strings = set(pet_details.lore_strings(lang))
        for g in g_pages + g_inactive:
            strings.add(name_in(g['names'], lang))
        for r in e_rows:
            strings.update(r['names'].values())
        for p in p_list:
            for e in p['entries']:
                strings.add(game(profile_text(text, 'charext', e, 'name', lang)))
                strings.add(game(profile_text(text, 'charext', e, 'unlock', lang)))
            for v in p['voice']:
                strings.add(game(profile_text(text, 'charvoice', v, 'name', lang)))
        for s in s_list:
            if s['npc'] is not None:
                strings.add(game(text.name(text.npc[s['npc']]['name'], lang).strip()))
            for _, clues in investigation_rows(s):
                strings.update(game(profile_text(text, 'quest', clue, 'name', lang)) for clue in clues)
            strings.update([name_in(s['names'], lang), name_in(s['chapter'], lang)])
            for part in ('number', 'episode'):
                if s[part]:
                    strings.add(name_in(s[part], lang))
            for q in s['quests']:
                if q['name']:
                    strings.add(game(text.row('quest', f"{q['id']}#name", q['name'], lang)))
        lore[dir_ or 'en'] = sorted(x for x in strings if x)
    dump('records/lore-text.json', lore)

    side['geniemons'] = [g['slug'] for g in g_pages]
    side['story'] = [s['slug'] for s in s_list]
    (ROOT / 'src/sidebar.json').write_text(json.dumps(side, indent=1) + '\n', 'utf-8')
    print(f'wrote {len(g_pages)} Geniemons (+{len(g_inactive)} inactive), {len(e_rows)} enemies, {len(p_list)} profiles, '
          f'{len(s_list)} story chains in {len(LOCALES)} languages', file=sys.stderr)


if __name__ == '__main__':
    main()
