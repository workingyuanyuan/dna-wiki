"""Write the weapon pages, the version pages and their indexes in every language from records/.

Reads records/weapons/*.json and records/characters/*.json (pipeline/build_records.py),
records/wedges/*.json and the `wedges` list of src/sidebar.json (pipeline/build_wedges.py, run
before this) and records/released.json, and writes src/content/docs/[<lang>/]weapons/ and versions/, and the
`weapons` and `versions` lists of src/sidebar.json. Never edit the written pages by hand: change a
record or this script and run it again. Run it after pipeline/build_pages.py and pipeline/build_wedges.py.

Usage: python3 -I pipeline/build_sections.py
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from version_details import available, changes, forging, phrases, requirements
from weapon_actions import weapon_actions

CHECKED = '2026-12-20'
from build_pages import (  # noqa: E402
    DOCS, LOCALES, ROOT, TODAY, WEAPON_LABELS, cell, frontmatter, link, material_index, name_in, pct, q, vkey, weapon_stat_rows,
)
from build_pages import PROFICIENCY_VERIFIED, T as CHARACTER_TEXT, proficiency_source  # noqa: E402

T = {
    'en': {
        'applies': 'Duet Night Abyss {v}, global service; names, values and game text from the client data at commit {c}',
        'data_weapon': 'Client data, weapons (weapon.data.ts) at {c}',
        'data_char': 'Client data, characters (char.data.ts) at {c}',
        'data_text': 'Client text in five languages (translations.data.ts) at {c}',
        'notice': '{title}',
        'basic': 'Basic information', 'item': 'Item', 'value': 'Value',
        'mag': 'Mag Capacity', 'ammo': 'Max Ammo', 'added': 'Version added',
        'w_desc': '{name} is {a} {kind} that deals {damage} damage, added in version {v}.',
        'w_caveat': 'Each value of the Smelting effect is given for every Smelting level, lowest first, separated by slashes.',
        'w_caveat_unnamed': 'No version notice lists {name}; its version, {v}, is the one the data file weapon.data.ts gives.',
        'w_caveat_data': 'The {v} update notice lists {name} as a new weapon; the data file weapon.data.ts gives version {dv}.',
        'w_caveat_calamity': '{name} is a Calamity Weapon: it has no regular Smelting levels, and its Potentials are unlocked through Calamity Smelting.',
        'smelting': 'Smelting', 'calamity': 'Calamity Smelting', 'level': 'Level', 'potential': 'Potential', 'effect': 'Effect',
        'level_materials': 'Materials to unlock each Calamity Smelting level', 'potential_unlock': 'Materials to unlock each Potential', 'per_potential': 'Materials per Potential',
        'flavour': 'Description', 'data_mod': 'Client data, Demon Wedges (mod.data.ts) at {c}',
        'ascension': 'Ascension', 'stage': 'Stage', 'materials': 'Materials', 'times': '{name} ×{n}', 'and': ', ',
        'w_index_title': 'Weapons',
        'w_index_desc': 'Duet Night Abyss has {n} weapons of {k} types up to version {v}.',
        'w_index_caveat': 'Calamity Weapons (Calamity damage) have no regular Smelting levels; Calamity Smelting unlocks their Potentials.',
        'w_col': ['Weapon', 'Weapon type', 'Damage type', 'Version'],
        'w_list': 'All weapons',
        'w_type_caveat': 'There is no weapon gacha: each weapon a version notice adds is free through Forging or bought in the Shop.',
        'w_type_desc': 'Duet Night Abyss has {n} weapons of the {type} type up to version {v}.',
        'w_melee': 'Melee weapons', 'w_ranged': 'Ranged weapons',
        'w_melee_desc': 'Duet Night Abyss has {n} melee weapons of {k} types up to version {v}.',
        'w_ranged_desc': 'Duet Night Abyss has {n} ranged weapons of {k} types up to version {v}.',
        'w_ccol': ['CRIT Chance', 'Trigger'],
        'v_title': 'Version {v}',
        'v_desc_named': 'Version {v}, “{name}”, began on {date}.',
        'v_desc': 'Version {v} began on {date}.',
        'v_desc_launch': 'Version {v} began with the global launch on {date}.',
        'v_caveat_maint': 'The update maintenance ran {m} on all servers.',
        'v_caveat': 'Dates are in UTC+8, the time of the update maintenance on all servers.',
        'v_caveat_launch': 'The date is the global launch; the press release that gives it does not number the version, which the client data names 1.0.',
        'v_name': 'Name', 'v_date': 'Date', 'v_maint': 'Update maintenance',
        'v_chars': 'New characters', 'v_weapons': 'New weapons', 'v_wedges': 'New Demon Wedges', 'v_wcol': ['Series', 'Demon Wedge', 'Quality', 'Element'],
        'c_col': ['Character', 'Element', 'Half', 'Date'], 'part': {'I': 'Part I', 'II': 'Part II'},
        'v_index_title': 'Versions',
        'v_index_desc': 'Duet Night Abyss has had {n} versions, from 1.0 on {first} to {latest} on {last}.',
        'v_index_caveat': 'Dates are in UTC+8, the time of the update maintenance on all servers; version 1.0 is the global launch.',
        'v_col': ['Version', 'Name', 'Date', 'New characters', 'New weapons', 'New Demon Wedges'],
        'v_list': 'All versions',
    },
    'zh-TW': {
        'applies': '《二重螺旋》{v} 版，國際服；名稱、數值與遊戲文字取自提交 {c} 的用戶端資料',
        'data_weapon': '用戶端資料：武器（weapon.data.ts），提交 {c}',
        'data_char': '用戶端資料：角色（char.data.ts），提交 {c}',
        'data_text': '用戶端五種語言文字（translations.data.ts），提交 {c}',
        'notice': '{title}（英文）',
        'basic': '基本資料', 'item': '項目', 'value': '內容',
        'mag': '彈匣容量', 'ammo': '最大彈藥', 'added': '推出版本',
        'w_desc': '{name}是造成{damage}傷害的{kind}，於 {v} 版推出。',
        'w_caveat': '熔煉效果的每個數值依熔煉等級由低到高列出，以斜線分隔。',
        'w_caveat_unnamed': '各版本公告都沒有列出{name}；其版本 {v} 取自資料檔 weapon.data.ts。',
        'w_caveat_data': '{v} 版更新公告把{name}列為新武器；資料檔 weapon.data.ts 標為 {dv} 版。',
        'w_caveat_calamity': '{name}是災厄武器：沒有一般熔煉等級，武器潛能經災厄熔煉解鎖。',
        'smelting': '熔煉', 'calamity': '災厄熔煉', 'level': '等級', 'potential': '潛能', 'effect': '效果',
        'level_materials': '災厄熔煉等級解鎖材料', 'potential_unlock': '單項潛能解鎖材料', 'per_potential': '每項潛能所需材料',
        'flavour': '描述', 'data_mod': '用戶端資料：魔之楔（mod.data.ts），提交 {c}',
        'ascension': '突破', 'stage': '階段', 'materials': '材料', 'times': '{name} ×{n}', 'and': '、',
        'w_index_title': '武器列表',
        'w_index_desc': '《二重螺旋》至 {v} 版共有 {k} 種類型、{n} 把武器。',
        'w_index_caveat': '災厄武器，即傷害類型為災厄的武器，沒有一般熔煉等級：武器潛能經災厄熔煉解鎖。',
        'w_col': ['武器', '武器類型', '傷害類型', '版本'],
        'w_list': '所有武器',
        'w_type_caveat': '武器沒有卡池：版本公告新增的武器都可經鑄造免費取得，或在商店購買。',
        'w_type_desc': '《二重螺旋》至 {v} 版共有 {n} 把{type}。',
        'w_melee': '近戰武器', 'w_ranged': '遠端武器',
        'w_melee_desc': '《二重螺旋》至 {v} 版共有 {k} 種類型、{n} 把近戰武器。',
        'w_ranged_desc': '《二重螺旋》至 {v} 版共有 {k} 種類型、{n} 把遠端武器。',
        'w_ccol': ['暴擊率', '觸發機率'],
        'v_title': '{v} 版',
        'v_desc_named': '{v} 版「{name}」於 {date} 開始。',
        'v_desc': '{v} 版於 {date} 開始。',
        'v_desc_launch': '{v} 版隨國際服於 {date} 正式上線開始。',
        'v_caveat_maint': '所有伺服器的更新維護時間為 {m}。',
        'v_caveat': '日期為 UTC+8，即所有伺服器更新維護的時區。',
        'v_caveat_launch': '這個日期是國際服正式上線日；公布日期的新聞稿沒有寫版本號，用戶端資料標為 1.0。',
        'v_name': '名稱', 'v_date': '日期', 'v_maint': '更新維護',
        'v_chars': '新角色', 'v_weapons': '新武器', 'v_wedges': '新魔之楔', 'v_wcol': ['系列', '魔之楔', '品質', '屬性'],
        'c_col': ['角色', '屬性', '上下半', '日期'], 'part': {'I': '上半', 'II': '下半'},
        'v_index_title': '版本列表',
        'v_index_desc': '《二重螺旋》共有 {n} 個版本，從 {first} 的 1.0 到 {last} 的 {latest}。',
        'v_index_caveat': '日期為 UTC+8，即所有伺服器更新維護的時區；1.0 版是國際服正式上線。',
        'v_col': ['版本', '名稱', '日期', '新角色', '新武器', '新魔之楔'],
        'v_list': '所有版本',
    },
    'zh-CN': {
        'applies': '《二重螺旋》{v} 版，国际服；名称、数值与游戏文字取自提交 {c} 的客户端数据',
        'data_weapon': '客户端数据：武器（weapon.data.ts），提交 {c}',
        'data_char': '客户端数据：角色（char.data.ts），提交 {c}',
        'data_text': '客户端五种语言文字（translations.data.ts），提交 {c}',
        'notice': '{title}（英文）',
        'basic': '基本资料', 'item': '项目', 'value': '内容',
        'mag': '弹匣容量', 'ammo': '最大弹药', 'added': '推出版本',
        'w_desc': '{name}是造成{damage}伤害的{kind}，于 {v} 版推出。',
        'w_caveat': '熔炼效果的每个数值按熔炼等级由低到高列出，以斜线分隔。',
        'w_caveat_unnamed': '各版本公告都没有列出{name}；其版本 {v} 取自数据文件 weapon.data.ts。',
        'w_caveat_data': '{v} 版更新公告把{name}列为新武器；数据文件 weapon.data.ts 标为 {dv} 版。',
        'w_caveat_calamity': '{name}是灾厄武器：没有普通熔炼等级，武器潜能通过灾厄熔炼解锁。',
        'smelting': '熔炼', 'calamity': '灾厄熔炼', 'level': '等级', 'potential': '潜能', 'effect': '效果',
        'level_materials': '灾厄熔炼等级解锁材料', 'potential_unlock': '单项潜能解锁材料', 'per_potential': '每项潜能所需材料',
        'flavour': '描述', 'data_mod': '客户端数据：魔之楔（mod.data.ts），提交 {c}',
        'ascension': '突破', 'stage': '阶段', 'materials': '材料', 'times': '{name} ×{n}', 'and': '、',
        'w_index_title': '武器列表',
        'w_index_desc': '《二重螺旋》至 {v} 版共有 {k} 种类型、{n} 把武器。',
        'w_index_caveat': '灾厄武器，即伤害类型为灾厄的武器，没有普通熔炼等级：武器潜能通过灾厄熔炼解锁。',
        'w_col': ['武器', '武器类型', '伤害类型', '版本'],
        'w_list': '所有武器',
        'w_type_caveat': '武器没有卡池：版本公告新增的武器都可通过铸造免费获得，或在商店购买。',
        'w_type_desc': '《二重螺旋》至 {v} 版共有 {n} 把{type}。',
        'w_melee': '近战武器', 'w_ranged': '远程武器',
        'w_melee_desc': '《二重螺旋》至 {v} 版共有 {k} 种类型、{n} 把近战武器。',
        'w_ranged_desc': '《二重螺旋》至 {v} 版共有 {k} 种类型、{n} 把远程武器。',
        'w_ccol': ['暴击率', '触发概率'],
        'v_title': '{v} 版',
        'v_desc_named': '{v} 版“{name}”于 {date} 开始。',
        'v_desc': '{v} 版于 {date} 开始。',
        'v_desc_launch': '{v} 版随国际服于 {date} 正式上线开始。',
        'v_caveat_maint': '所有服务器的更新维护时间为 {m}。',
        'v_caveat': '日期为 UTC+8，即所有服务器更新维护的时区。',
        'v_caveat_launch': '这个日期是国际服正式上线日；公布日期的新闻稿没有写版本号，客户端数据标为 1.0。',
        'v_name': '名称', 'v_date': '日期', 'v_maint': '更新维护',
        'v_chars': '新角色', 'v_weapons': '新武器', 'v_wedges': '新魔之楔', 'v_wcol': ['系列', '魔之楔', '品质', '属性'],
        'c_col': ['角色', '属性', '上下半', '日期'], 'part': {'I': '上半', 'II': '下半'},
        'v_index_title': '版本列表',
        'v_index_desc': '《二重螺旋》共有 {n} 个版本，从 {first} 的 1.0 到 {last} 的 {latest}。',
        'v_index_caveat': '日期为 UTC+8，即所有服务器更新维护的时区；1.0 版是国际服正式上线。',
        'v_col': ['版本', '名称', '日期', '新角色', '新武器', '新魔之楔'],
        'v_list': '所有版本',
    },
    'ja': {
        'applies': 'デュエットナイトアビス {v}、グローバル版。名称・数値・ゲーム内テキストはコミット {c} のクライアントデータによる',
        'data_weapon': 'クライアントデータ：武器（weapon.data.ts）、コミット {c}',
        'data_char': 'クライアントデータ：キャラクター（char.data.ts）、コミット {c}',
        'data_text': 'クライアントの5言語テキスト（translations.data.ts）、コミット {c}',
        'notice': '{title}（英語）',
        'basic': '基本情報', 'item': '項目', 'value': '内容',
        'mag': '弾倉容量', 'ammo': '最大弾薬', 'added': '追加バージョン',
        'w_desc': '{name}は{damage}ダメージを与える{kind}で、バージョン {v} で追加された。',
        'w_caveat': '製錬効果の各数値は製錬レベルごとに低い順で、スラッシュで区切って示す。',
        'w_caveat_unnamed': '{name}はどのバージョンのお知らせにも載っていない。バージョン {v} はデータファイル weapon.data.ts による。',
        'w_caveat_data': 'バージョン{v}のアップデートのお知らせは{name}を新武器として挙げるが、データファイル weapon.data.ts ではバージョン {dv}。',
        'w_caveat_calamity': '{name}は災厄武器で、通常の製錬レベルはなく、武器潜在能力は災厄製錬で解放する。',
        'smelting': '製錬', 'calamity': '災厄製錬', 'level': 'レベル', 'potential': '潜在能力', 'effect': '効果',
        'level_materials': '災厄製錬の各レベルの解放素材', 'potential_unlock': '潜在能力ごとの解放素材', 'per_potential': '潜在能力1つあたりの素材',
        'flavour': '説明', 'data_mod': 'クライアントデータ：魔の楔（mod.data.ts）、コミット {c}',
        'ascension': '限界突破', 'stage': '段階', 'materials': '素材', 'times': '{name} ×{n}', 'and': '、',
        'w_index_title': '武器一覧',
        'w_index_desc': 'デュエットナイトアビスの武器はバージョン {v} までに {k} タイプ {n} 本。',
        'w_index_caveat': '災厄武器（ダメージタイプが災厄の武器）には通常の製錬レベルがなく、武器潜在能力は災厄製錬で解放する。',
        'w_col': ['武器', '武器タイプ', 'ダメージタイプ', 'バージョン'],
        'w_list': 'すべての武器',
        'w_type_caveat': '武器のガチャはない。バージョンのお知らせで追加された武器は、製造で無料で入手するか、ショップで購入できる。',
        'w_type_desc': 'デュエットナイトアビスの{type}はバージョン {v} までに {n} 本。',
        'w_melee': '近接武器', 'w_ranged': '遠隔武器',
        'w_melee_desc': 'デュエットナイトアビスの近接武器はバージョン {v} までに {k} タイプ {n} 本。',
        'w_ranged_desc': 'デュエットナイトアビスの遠隔武器はバージョン {v} までに {k} タイプ {n} 本。',
        'w_ccol': ['クリティカル率', '発動確率'],
        'v_title': 'バージョン{v}',
        'v_desc_named': 'バージョン{v}「{name}」は {date} に始まった。',
        'v_desc': 'バージョン{v}は {date} に始まった。',
        'v_desc_launch': 'バージョン{v}は {date} のグローバル版正式リリースとともに始まった。',
        'v_caveat_maint': '全サーバーのアップデートメンテナンスは {m}。',
        'v_caveat': '日付は UTC+8 で、全サーバーのアップデートメンテナンスの時間帯による。',
        'v_caveat_launch': 'この日付はグローバル版の正式リリース日。日付を発表したプレスリリースにバージョン番号はなく、クライアントデータでは 1.0。',
        'v_name': '名称', 'v_date': '日付', 'v_maint': 'アップデートメンテナンス',
        'v_chars': '新キャラクター', 'v_weapons': '新武器', 'v_wedges': '新しい魔の楔', 'v_wcol': ['シリーズ', '魔の楔', '品質', '属性'],
        'c_col': ['キャラクター', '属性', '前後半', '日付'], 'part': {'I': '前半', 'II': '後半'},
        'v_index_title': 'バージョン一覧',
        'v_index_desc': 'デュエットナイトアビスのバージョンは {first} の 1.0 から {last} の {latest} まで {n} 個。',
        'v_index_caveat': '日付は UTC+8 で、全サーバーのアップデートメンテナンスの時間帯による。バージョン1.0はグローバル版の正式リリース。',
        'v_col': ['バージョン', '名称', '日付', '新キャラクター', '新武器', '新しい魔の楔'],
        'v_list': 'すべてのバージョン',
    },
    'ko': {
        'applies': '듀엣 나이트 어비스 {v}, 글로벌 서버. 이름·수치·게임 텍스트는 커밋 {c}의 클라이언트 데이터 기준',
        'data_weapon': '클라이언트 데이터: 무기(weapon.data.ts), 커밋 {c}',
        'data_char': '클라이언트 데이터: 캐릭터(char.data.ts), 커밋 {c}',
        'data_text': '클라이언트 5개 언어 텍스트(translations.data.ts), 커밋 {c}',
        'notice': '{title}(영어)',
        'basic': '기본 정보', 'item': '항목', 'value': '내용',
        'mag': '탄창 용량', 'ammo': '최대 탄약', 'added': '추가 버전',
        'w_desc': '{name}은(는) {damage} 대미지를 주는 {kind}(으)로, {v} 버전에 추가되었다.',
        'w_caveat': '용해 효과의 각 수치는 용해 레벨마다 낮은 순서로, 슬래시로 구분해 표시한다.',
        'w_caveat_unnamed': '{name}은(는) 어느 버전 공지에도 실려 있지 않으며, {v} 버전은 데이터 파일 weapon.data.ts를 따른다.',
        'w_caveat_data': '{v} 버전 업데이트 공지는 {name}을(를) 새 무기로 소개하지만, 데이터 파일 weapon.data.ts에는 {dv} 버전으로 되어 있다.',
        'w_caveat_calamity': '{name}은(는) 재앙 무기로, 일반 용해 레벨이 없고 무기 잠재력은 재앙 용해로 해제한다.',
        'smelting': '용해', 'calamity': '재앙 용해', 'level': '레벨', 'potential': '잠재력', 'effect': '효과',
        'level_materials': '재앙 용해 레벨별 해제 재료', 'potential_unlock': '잠재력 하나당 해제 재료', 'per_potential': '잠재력 하나당 필요 재료',
        'flavour': '설명', 'data_mod': '클라이언트 데이터: 악마의 쐐기(mod.data.ts), 커밋 {c}',
        'ascension': '돌파', 'stage': '단계', 'materials': '재료', 'times': '{name} ×{n}', 'and': ', ',
        'w_index_title': '무기 목록',
        'w_index_desc': '듀엣 나이트 어비스의 무기는 {v} 버전까지 {k}개 유형, {n}개다.',
        'w_index_caveat': '재앙 무기, 즉 대미지 유형이 재앙인 무기는 일반 용해 레벨이 없고 무기 잠재력은 재앙 용해로 해제한다.',
        'w_col': ['무기', '무기 유형', '대미지 유형', '버전'],
        'w_list': '모든 무기',
        'w_type_caveat': '무기 뽑기는 없다. 버전 공지로 추가된 무기는 주조로 무료로 얻거나 상점에서 구매할 수 있다.',
        'w_type_desc': '듀엣 나이트 어비스의 {type}은(는) {v} 버전까지 {n}개다.',
        'w_melee': '근접 무기 목록', 'w_ranged': '원거리 무기 목록',
        'w_melee_desc': '듀엣 나이트 어비스의 근접 무기는 {v} 버전까지 {k}개 유형, {n}개다.',
        'w_ranged_desc': '듀엣 나이트 어비스의 원거리 무기는 {v} 버전까지 {k}개 유형, {n}개다.',
        'w_ccol': ['크리티컬 확률', '발동 확률'],
        'v_title': '{v} 버전',
        'v_desc_named': '{v} 버전 「{name}」의 시작일은 {date}이다.',
        'v_desc': '{v} 버전은 {date}에 시작되었다.',
        'v_desc_launch': '{v} 버전은 {date} 글로벌 서버 정식 출시와 함께 시작되었다.',
        'v_caveat_maint': '모든 서버의 업데이트 점검 시간은 {m}이다.',
        'v_caveat': '날짜는 UTC+8로, 모든 서버의 업데이트 점검 시간대다.',
        'v_caveat_launch': '이 날짜는 글로벌 서버 정식 출시일이다. 날짜를 발표한 보도자료에는 버전 번호가 없고, 클라이언트 데이터에서는 1.0이다.',
        'v_name': '이름', 'v_date': '날짜', 'v_maint': '업데이트 점검',
        'v_chars': '새 캐릭터', 'v_weapons': '새 무기', 'v_wedges': '새 악마의 쐐기', 'v_wcol': ['시리즈', '악마의 쐐기', '품질', '속성'],
        'c_col': ['캐릭터', '속성', '전후반', '날짜'], 'part': {'I': '전반', 'II': '후반'},
        'v_index_title': '버전 목록',
        'v_index_desc': '듀엣 나이트 어비스의 버전은 {first}의 1.0부터 {last}의 {latest}까지 {n}개다.',
        'v_index_caveat': '날짜는 UTC+8로 모든 서버의 업데이트 점검 시간대이며, 1.0 버전은 글로벌 서버 정식 출시다.',
        'v_col': ['버전', '이름', '날짜', '새 캐릭터', '새 무기', '새 악마의 쐐기'],
        'v_list': '모든 버전',
    },
}


def ko(text):
    """Choose 은/는, 을/를, 이/가, 과/와 and 으로/로 by the syllable before."""
    pairs = {'은(는)': ('은', '는'), '을(를)': ('을', '를'), '이(가)': ('이', '가'), '과(와)': ('과', '와'), '(으)로': ('으로', '로')}

    def pick(m):
        ch, pair = m.group(1), pairs[m.group(2)]
        if not '가' <= ch <= '힣':
            return m.group(0)
        final = (ord(ch) - 0xAC00) % 28
        if m.group(2) == '(으)로':
            return ch + (pair[0] if final and final != 8 else pair[1])  # ㄹ (8) takes 로
        return ch + (pair[0] if final else pair[1])

    return re.sub(r'(.)(은\(는\)|을\(를\)|이\(가\)|과\(와\)|\(으\)로)', pick, text)


def smelt_text(text, values):
    """The client's Smelting text with each #n replaced by its values at every level, lowest first.
    A bare # (the Traditional Chinese text of Dove of Tomorrow writes "暴擊率+#") stands for the
    first number the text does not use."""
    used = {int(n) for n in re.findall(r'#(\d+)', text)}
    missing = iter(i for i in range(1, len(values) + 1) if i not in used)
    text = re.sub(r'#(?!\d)', lambda m: f'#{next(missing, "")}', text)

    def sub(m):
        i = int(m.group(1)) - 1
        return '/'.join(values[i]) if i < len(values) else m.group(0)
    return re.sub(r'#(\d+)', sub, text)


def quote(text):
    lines = [line.strip() for line in text.replace('\\n', '\n').split('\n') if line.strip()]
    return '\n>\n'.join('> ' + line for line in lines) + '\n'


def data_sources(t, rec, files):
    c = rec['data']['commit']
    base = f"https://github.com/{rec['data']['repo']}/blob/{c}/packages/data/d/"
    return [{'title': t[key].format(c=c[:10]), 'url': base + name} for key, name in files]


def notice_source(t, notice):
    return {'title': t['notice'].format(title=notice['title']), 'url': notice['url']}


def unlock_tables(w, lang):
    t = T[lang]

    def materials(costs):
        return cell(t['and'].join(t['times'].format(name=w['unlockNames'][m][lang], n=n) for m, n in costs.items()))

    levels, potentials = [], []
    for lv in w['calamity']:
        if lv['unlock']:
            levels.append(f"| {lv['level']} | {materials(lv['unlock'])} |")
        # Group only identical costs at the same level. The amount is per Potential.
        groups = {}
        for node in lv['nodes']:
            if node['unlock']:
                cost = materials(node['unlock'])
                groups.setdefault(cost, []).append(node['names'].get(lang) or node['names']['en'])
        for cost, names in groups.items():
            potentials.append(f"| {lv['level']} | {cell(t['and'].join(names))} | {cost} |")
    body = []
    if levels:
        body += [f"### {t['level_materials']}\n", f"| {t['level']} | {t['materials']} |\n| --- | --- |", *levels, '']
    if potentials:
        body += [f"### {t['potential_unlock']}\n",
                 f"| {t['level']} | {t['potential']} | {t['per_potential']} |\n| --- | --- | --- |", *potentials, '']
    return body


def weapon_page(w, lang, dir_, latest, versions):
    p = phrases(lang)
    t = T[lang]
    name = name_in(w['names'], lang)
    kind = w['kind'].get(lang) or w['kind']['en']
    damage = w['damageType'].get(lang) or w['damageType']['en']
    desc = t['w_desc'].format(name=name, a='an' if kind[:1].lower() in 'aeiou' else 'a', kind=kind, damage=damage, v=w['version'])
    calamity = bool(w['calamity'])
    caveat = t['w_caveat_calamity'].format(name=name) if calamity else t['w_caveat']
    if w.get('dataVersion'):
        caveat = t['w_caveat_data'].format(name=name, v=w['version'], dv=w['dataVersion'])
    if w.get('unnamed'):
        caveat = t['w_caveat_unnamed'].format(name=name, v=w['version'])
    if lang == 'ko':
        desc, caveat = ko(desc), ko(caveat)
    aliases = []
    for other, _ in LOCALES:
        n = w['names'].get(other)
        if n and n != name and n not in aliases:
            aliases.append(n)
    if w.get('noticeName'):
        aliases.append(w['noticeName'])
        caveat = p('The 1.3 update lists this shotgun as “{}”.', '1.3 版更新公告中的這把霰彈槍名為「{}」。',
                   '1.3 版更新公告中的这把霰弹枪名为“{}”。', 'バージョン1.3の告知での名称は「{}」。',
                   '1.3 업데이트 공지에 실린 이름은 “{}”이다.').format(w['noticeName'])
    fm = {
        'title': name,
        'description': desc,
        'appliesTo': t['applies'].format(v=latest, c=w['data']['commit'][:10]),
        'caveat': caveat,
        'lastVerified': CHECKED,
        'effectiveDate': w['date'],
        'aliases': aliases,
        'sources': [notice_source(t, w['notice'])] + data_sources(t, w, [('data_weapon', 'weapon.data.ts'), ('data_text', 'translations.data.ts')]),
    }
    rows = weapon_stat_rows(w, lang)
    if w.get('magazine') is not None:
        rows.append((t['mag'], str(w['magazine'])))
    if w.get('maxAmmo') is not None:
        rows.append((t['ammo'], str(w['maxAmmo'])))
    rows.append((t['added'], w['version']))
    when = available(w, lang, versions)
    if (w.get('availability') or {}).get('timing') == 'server10' and versions[w['version']].get('siteNotice'):
        fm['sources'].insert(1, notice_source(t, versions[w['version']]['siteNotice']))
    if when:
        rows.append((p('Availability', '開放時間', '开放时间', '実装時期', '추가 시기'), when))
    if w.get('associatedCharacters'):
        fm['sources'] += data_sources(t, w, [('data_char', 'char.data.ts')])
        links = [f"[{name_in(c['names'], lang)}]({link(dir_, 'characters/' + c['slug'])})" for c in w['associatedCharacters']]
        rows.append((p('Associated character', '關聯角色', '关联角色', '関連キャラクター', '관련 캐릭터'), t['and'].join(links)))
    body = [f"## {t['basic']}\n", f"| {t['item']} | {t['value']} |\n| --- | --- |"]
    body += [f'| {cell(a)} | {cell(b)} |' for a, b in rows]
    body.append('')
    if calamity:
        if w['version'] != '1.4':
            fm['sources'].append(notice_source(t, versions['1.4']['notice']))
        body.extend([forging(lang, dir_), ''])
    text = w['smelting']['text'].get(lang)
    if text:
        body.append(f"## {t['calamity'] if calamity else t['smelting']}\n")
        body.append(quote(smelt_text(text, w['smelting']['values'])))
    if calamity:
        body.append(f"| {t['level']} | {t['potential']} | {t['effect']} |\n| --- | --- | --- |")
        for lv in w['calamity']:
            for n in lv['nodes']:
                nn = n['names'].get(lang) or n['names']['en']
                body.append(f"| {lv['level']} | {cell(nn)} | {cell(n['description'].get(lang) or '')} |")
        body.append('')
        body += unlock_tables(w, lang)
    body += weapon_actions(w, lang)
    body.append(f"## {t['ascension']}\n")
    body.append(f"| {t['stage']} | {t['materials']} |\n| --- | --- |")
    totals = {}
    for stage in w['ascension']:
        for m in stage:
            key = m['names']['zh-CN']
            entry = totals.setdefault(key, {'names': m['names'], 'count': 0})
            entry['count'] += m['count']
    stages = list(enumerate(w['ascension'], 1))
    stages.append((p('Total', '合計', '合计', '合計', '합계'), totals.values()))
    for i, stage in stages:
        mats = t['and'].join(t['times'].format(name=m['names'].get(lang) or m['names']['en'], n=m['count']) for m in stage)
        body.append(f'| {i} | {cell(mats)} |')
    # The client's description of the weapon, as the client gives it in each language.
    flavour = (w.get('description') or {}).get(lang)
    if flavour:
        body.append('')
        body.append(f"## {t['flavour']}\n")
        body.append(quote(flavour))
    return frontmatter(fm) + '\n\n' + '\n'.join(body).rstrip() + '\n'


def weapon_index(ws, lang, dir_, latest):
    t = T[lang]
    kinds = {w['type']['zh-CN'] for w in ws}
    desc = t['w_index_desc'].format(n=len(ws), k=len(kinds), v=latest)
    fm = {
        'title': t['w_index_title'],
        'description': desc,
        'appliesTo': t['applies'].format(v=latest, c=ws[0]['data']['commit'][:10]),
        'caveat': t['w_index_caveat'],
        'lastVerified': CHECKED,
        'sources': data_sources(t, ws[0], [('data_weapon', 'weapon.data.ts'), ('data_text', 'translations.data.ts')])
        + [notice_source(t, n) for n in sorted({json.dumps(w['notice'], sort_keys=True): w['notice'] for w in ws}.values(), key=lambda n: n['date'])],
    }
    # One row per weapon type, so that every weapon's link falls within the first 5,000 characters.
    body = [f"## {t['w_list']}\n", f"| {t['w_col'][1]} | {t['w_col'][0]} |", '| --- | --- |']
    groups = {}
    for w in ws:
        groups.setdefault(w['type']['zh-CN'], []).append(w)
    for group in groups.values():
        kind = f"[{cell(group[0]['type'].get(lang) or group[0]['type']['en'])}]({link(dir_, 'weapons/' + type_slug(group[0]))})"
        links = t['and'].join(f"[{cell(name_in(w['names'], lang))}]({link(dir_, 'weapons/' + w['slug'])})" for w in group)
        body.append(f'| {kind} | {links} |')
    body += material_index(ws, lang, dir_, 'weapons', t['w_col'][0])
    return frontmatter(fm) + '\n\n' + '\n'.join(body) + '\n'


def type_slug(w):
    return re.sub(r'[^a-z0-9]+', '-', w['type']['en'].lower()).strip('-')


def weapon_type_page(ws, chars, lang, dir_, latest):
    """The weapons of one type with the values players compare; every weapon of the type links here."""
    t = T[lang]
    tname = ws[0]['type'].get(lang) or ws[0]['type']['en']
    desc = t['w_type_desc'].format(n=len(ws), type=tname, v=latest)
    if lang == 'ko':
        desc = ko(desc)
    aliases = []
    for other, _ in LOCALES:
        n = ws[0]['type'].get(other)
        if n and n != tname and n not in aliases:
            aliases.append(n)
    fm = {
        'title': tname,
        'description': desc,
        'appliesTo': t['applies'].format(v=latest, c=ws[0]['data']['commit'][:10]),
        'caveat': t['w_index_caveat'] if any(w['calamity'] for w in ws) else t['w_type_caveat'],
        'lastVerified': max(TODAY, PROFICIENCY_VERIFIED.get(ws[0]['data']['commit'], TODAY)),
        'aliases': aliases,
        'sources': data_sources(t, ws[0], [('data_weapon', 'weapon.data.ts'), ('data_text', 'translations.data.ts'),
                                            ('data_char', 'char.data.ts')]) + [proficiency_source(chars[0], lang)],
    }
    kinds = len({w['kind']['zh-CN'] for w in ws}) > 1
    cols = [t['w_col'][0]] + ([t['w_col'][1]] if kinds else []) + [t['w_col'][2], t['w_ccol'][0], WEAPON_LABELS[lang]['critdmg'], t['w_ccol'][1], t['w_col'][3]]
    ranged = any(w['magazine'] is not None or w['maxAmmo'] is not None for w in ws)
    if ranged:
        cols += [t['mag'], t['ammo']]
    body = ['| ' + ' | '.join(cols) + ' |', '|' + ' --- |' * len(cols)]
    for w in ws:
        kind = f" {cell(w['kind'].get(lang) or w['kind']['en'])} |" if kinds else ''
        body.append(f"| [{cell(name_in(w['names'], lang))}]({link(dir_, 'weapons/' + w['slug'])}) |{kind} {cell(w['damageType'].get(lang) or w['damageType']['en'])} | {pct(w['critRate'])} | {pct(w['critDamage'])} | {pct(w['triggerRate'])} | {w['version']} |")
        if ranged:
            body[-1] += ''.join(f' {x if x is not None else "—"} |' for x in (w['magazine'], w['maxAmmo']))
    # Match the weapon class, so both longbows and shortbows use Bow proficiency.
    weapon_type = ws[0]['type']['zh-CN']
    ct = CHARACTER_TEXT[lang]
    body += ['', f"## {ct['proficiency']}\n", f"| {ct['item']} | {ct['roster']} |", '| --- | --- |']
    for key, label in [('proficiency', ct['col'][2]), ('extraProficiency', ct['unlock'])]:
        links = []
        for c in chars:
            types = [w['zh-CN'] for w in c[key]]
            if weapon_type in types or types == ['全部类型']:
                links.append(f"[{cell(name_in(c['names'], lang))}]({link(dir_, 'characters/' + c['slug'])})")
        if links:
            body.append(f"| {label} | {t['and'].join(links)} |")
    return frontmatter(fm) + '\n\n' + '\n'.join(body) + '\n'


def version_slug(v):
    return v.replace('.', '-')


def version_names(v, info):
    """Every language's title of a version page, and the version's own name: the aliases."""
    out = list(dict.fromkeys(T[lang]['v_title'].format(v=v) for lang, _ in LOCALES))
    out.extend(dict.fromkeys(info['names'].values()))
    return out


def part_of(rec, lang):
    return T[lang]['part'][rec['part']] if rec.get('part') else ''


def version_page(v, info, chars, ws, wedges, lang, dir_, latest, commit_rec, characters, versions):
    p = phrases(lang)
    t = T[lang]
    vname = info['names'].get(lang) or info['names'].get('en')
    date = info['notice']['date']
    if v == '1.0':
        desc = t['v_desc_launch'].format(v=v, date=date)
        caveat = t['v_caveat_launch']
    else:
        desc = (t['v_desc_named'] if vname else t['v_desc']).format(v=v, name=vname, date=date)
        caveat = t['v_caveat_maint'].format(m=info['maintenance']) if info.get('maintenance') else t['v_caveat']
    if lang == 'ko':
        desc, caveat = ko(desc), ko(caveat)
    title = t['v_title'].format(v=v)
    sources = [notice_source(t, info['notice'])]
    if info.get('siteNotice'):
        sources.append(notice_source(t, info['siteNotice']))
    if v == '1.6':
        sources.append(notice_source(t, versions['1.0']['notice']))
    if info.get('numberedBy'):
        sources.append(notice_source(t, info['numberedBy']))
    for c in chars:
        if c.get('releasedBy') and c['releasedBy']['url'] not in [s['url'] for s in sources]:
            sources.append(notice_source(t, c['releasedBy']))
    for _, _, r in wedges:
        if r['notice']['url'] not in [s['url'] for s in sources]:
            sources.append(notice_source(t, r['notice']))
    files = ([('data_char', 'char.data.ts')] + ([('data_weapon', 'weapon.data.ts')] if ws else [])
             + ([('data_mod', 'mod.data.ts')] if wedges else []) + [('data_text', 'translations.data.ts')])
    sources += data_sources(t, commit_rec, files)
    fm = {
        'title': title,
        'description': desc,
        'appliesTo': t['applies'].format(v=latest, c=commit_rec['data']['commit'][:10]),
        'caveat': caveat,
        'lastVerified': CHECKED,
        'effectiveDate': date,
        'aliases': [n for n in version_names(v, info) if n != title],
        'sources': sources,
    }
    # The name, the date and the maintenance are in the answer line and the caveat.
    body = []
    if chars:
        body.append(f"## {t['v_chars']}\n")
        halves = any(c.get('part') for c in chars)
        cols = [t['c_col'][0], t['c_col'][1]] + ([t['c_col'][2]] if halves else []) + [t['c_col'][3]]
        body.append('| ' + ' | '.join(cols) + ' |\n|' + ' --- |' * len(cols))
        for c in chars:
            half = f' {part_of(c, lang)} |' if halves else ''
            body.append(f"| [{cell(name_in(c['names'], lang))}]({link(dir_, 'characters/' + c['slug'])}) | {cell(c['element'][lang])} |{half} {c.get('date') or ''} |")
        body.append('')
    if ws:
        body.append(f"## {t['v_weapons']}\n")
        cols = t['w_col'][:3]
        if v != '1.0':
            cols.append(p('Availability', '開放時間', '开放时间', '実装時期', '추가 시기'))
        body.extend(['| ' + ' | '.join(cols) + ' |', '|' + ' --- |' * len(cols)])
        for w in ws:
            body.append(f"| [{cell(name_in(w['names'], lang))}]({link(dir_, 'weapons/' + w['slug'])}) | {cell(w['kind'].get(lang) or w['kind']['en'])} | {cell(w['damageType'].get(lang) or w['damageType']['en'])} |")
            if v != '1.0':
                body[-1] += f' {available(w, lang, versions)} |'
        body.append('')
    if wedges:
        # One line per Demon Wedge page, with the qualities and elements this version adds to it.
        body.append(f"## {t['v_wedges']}\n")
        body.append('| ' + ' | '.join(t['v_wcol']) + ' |\n| --- | --- | --- | --- |')
        pages = {}
        for series, page, r in wedges:
            pages.setdefault(page['slug'], (series, page, []))[2].append(r)
        for series, page, rows in pages.values():
            quals = t['and'].join(dict.fromkeys(r['quality'][lang] for r in rows))
            elems = t['and'].join(dict.fromkeys(r['element'][lang] for r in rows if r['element'])) or '—'
            body.append(f"| [{cell(series['label'][lang])}]({link(dir_, 'demon-wedges/' + series['slug'])}) "
                        f"| [{cell(name_in(page['names'], lang))}]({link(dir_, 'demon-wedges/' + page['slug'])}) | {cell(quals)} | {cell(elems)} |")
        body.append('')
    body += changes(v, lang, dir_, characters)
    body += requirements(v, lang)
    return frontmatter(fm) + '\n\n' + '\n'.join(body).rstrip() + '\n'


def version_index(versions, by_v_chars, by_v_weapons, by_v_wedges, lang, dir_, latest, commit_rec):
    t = T[lang]
    vs = sorted(versions, key=vkey)
    desc = t['v_index_desc'].format(n=len(vs), first=versions[vs[0]]['notice']['date'], latest=vs[-1], last=versions[vs[-1]]['notice']['date'])
    if lang == 'ko':
        desc = ko(desc)
    sources = [notice_source(t, versions[v]['notice']) for v in vs] + data_sources(t, commit_rec, [('data_char', 'char.data.ts'), ('data_weapon', 'weapon.data.ts'), ('data_mod', 'mod.data.ts'), ('data_text', 'translations.data.ts')])
    fm = {
        'title': t['v_index_title'],
        'description': desc,
        'appliesTo': t['applies'].format(v=latest, c=commit_rec['data']['commit'][:10]),
        'caveat': t['v_index_caveat'],
        'lastVerified': CHECKED,
        'sources': sources,
    }
    body = [f"## {t['v_list']}\n", '| ' + ' | '.join(t['v_col']) + ' |', '| --- | --- | --- | --- | --- | --- |']
    for v in reversed(vs):
        info = versions[v]
        chars = t['and'].join(name_in(c['names'], lang) for c in by_v_chars.get(v, []))
        body.append(f"| [{t['v_title'].format(v=v)}]({link(dir_, 'versions/' + version_slug(v))}) | {cell(info['names'].get(lang) or info['names'].get('en') or '')} | {info['notice']['date']} | {cell(chars)} | {len(by_v_weapons.get(v, []))} | {len(by_v_wedges.get(v, []))} |")
    return frontmatter(fm) + '\n\n' + '\n'.join(body) + '\n'


def main():
    released = json.loads((ROOT / 'records/released.json').read_text('utf-8'))
    versions = released['versions']
    latest = max(versions, key=vkey)
    ws = [json.loads(p.read_text('utf-8')) for p in sorted((ROOT / 'records/weapons').glob('*.json'))]
    chars = [json.loads(p.read_text('utf-8')) for p in sorted((ROOT / 'records/characters').glob('*.json'))]
    if {r['data']['commit'] for r in chars + ws} != {ws[0]['data']['commit']}:
        sys.exit('character and weapon data pins differ')
    # Weapons: by type in the client's order of ids, then newest first within a type.
    ws.sort(key=lambda w: (w['id'] // 100, tuple(-x for x in vkey(w['version'])), w['id']))
    chars.sort(key=lambda c: (c.get('part') or '', c.get('date') or '', c['id']))
    by_v_chars, by_v_weapons = {}, {}
    for c in chars:
        by_v_chars.setdefault(c['version'], []).append(c)
    for w in ws:
        # A version page lists what its notice adds; a weapon no notice names is on none.
        if not w.get('unnamed'):
            by_v_weapons.setdefault(w['version'], []).append(w)
    # Demon Wedges (pipeline/build_wedges.py, run before this): each listed row by version, in the
    # order of the sidebar's series and pages. A row no notice names (unnamed) is on no version page.
    side_lists = json.loads((ROOT / 'src/sidebar.json').read_text('utf-8'))
    by_v_wedges = {}
    for series in side_lists.get('wedges', []):
        for slug in series['wedges']:
            page = json.loads((ROOT / 'records/wedges' / f'{slug}.json').read_text('utf-8'))
            for r in page['rows']:
                if not r.get('unnamed'):
                    by_v_wedges.setdefault(r['version'], []).append((series, page, r))
    commit_rec = ws[0]
    for lang, dir_ in LOCALES:
        for section in ('weapons', 'versions'):
            base = (DOCS / dir_ / section) if dir_ else (DOCS / section)
            base.mkdir(parents=True, exist_ok=True)
            for old in base.glob('*.md'):
                old.unlink()
        wbase = (DOCS / dir_ / 'weapons') if dir_ else (DOCS / 'weapons')
        for w in ws:
            (wbase / f"{w['slug']}.md").write_text(weapon_page(w, lang, dir_, latest, versions), 'utf-8')
        (wbase / 'index.md').write_text(weapon_index(ws, lang, dir_, latest), 'utf-8')
        types = {}
        for w in ws:
            types.setdefault(type_slug(w), []).append(w)
        for slug, group in types.items():
            (wbase / f'{slug}.md').write_text(weapon_type_page(group, chars, lang, dir_, latest), 'utf-8')
        vbase = (DOCS / dir_ / 'versions') if dir_ else (DOCS / 'versions')
        for v, info in versions.items():
            (vbase / f'{version_slug(v)}.md').write_text(
                version_page(v, info, by_v_chars.get(v, []), by_v_weapons.get(v, []), by_v_wedges.get(v, []), lang, dir_, latest, commit_rec, chars, versions), 'utf-8')
        (vbase / 'index.md').write_text(version_index(versions, by_v_chars, by_v_weapons, by_v_wedges, lang, dir_, latest, commit_rec), 'utf-8')
    side = ROOT / 'src/sidebar.json'
    lists = json.loads(side.read_text('utf-8'))
    groups = {}
    for w in ws:
        groups.setdefault(type_slug(w), {'slug': type_slug(w), 'label': w['type'], 'weapons': []})['weapons'].append(w['slug'])
    lists['weapons'] = list(groups.values())
    lists['versions'] = [version_slug(v) for v in sorted(versions, key=vkey, reverse=True)]
    side.write_text(json.dumps(lists, indent=1) + '\n', 'utf-8')
    print(f'wrote {len(ws)} weapons and {len(versions)} versions in {len(LOCALES)} languages', file=sys.stderr)


if __name__ == '__main__':
    main()
