"""Dated changes in the global Steam notices cited by the version and weapon pages."""

from build_pages import cell, link, name_in


def phrases(lang):
    index = ('en', 'zh-TW', 'zh-CN', 'ja', 'ko').index(lang)
    return lambda en, tw, cn, ja, ko: (en, tw, cn, ja, ko)[index]


def available(w, lang, versions):
    """When a weapon opens. A `siteNotice` of its version (records/released.json) is the official site's
    edition of the notice, which gives the same clock time in UTC+8 where Steam's gives server time."""
    p = phrases(lang)
    a = w.get('availability')
    if not a:
        if w.get('part') == 'II':
            return p('Part II', '下半期', '下半期', '後半', '후반')
        return w['date'] or ''
    when = a['date']
    if a['timing'] == 'update':
        return p('After the {} update', '{} 更新後', '{} 更新后', '{} 更新後', '{} 업데이트 후').format(when) + ' (UTC+8)'
    when += ' 10:00 ' + p('server time', '伺服器時間', '服务器时间', 'サーバー時間', '서버 시간')
    if versions[w['version']].get('siteNotice'):
        when += p(' (Steam notice), 10:00 UTC+8 (official site notice)', '（Steam 公告）、10:00 UTC+8（官方網站公告）',
                  '（Steam 公告）、10:00 UTC+8（官方网站公告）', '（Steamのお知らせ）、10:00 UTC+8（公式サイトのお知らせ）',
                  '(Steam 공지), 10:00 UTC+8(공식 사이트 공지)')
    if a['item'] != 'weapon':
        where = p('Immersive Theatre · Memento', '沉浸式戲劇 · 觀劇紀念', '沉浸式戏剧 · 观剧纪念', '体験型劇場 · 観劇記念', '몰입형 연극 · 관람 기념')
        if a['item'] == 'blueprint':
            where += ' · ' + p('Blueprint', '設計稿', '设计图', '設計図', '설계도')
        return where + ' · ' + when
    return when


def forging(lang, dir_):
    p = phrases(lang)
    title = p('The Calamity He Wrought', '他帶來的災厄', '他带来的灾厄', '彼がもたらした災厄', '그가 가져온 재앙')
    quest = f"[{title}]({link(dir_, 'story/the-calamity-he-wrought')})"
    return p('After reaching Trial Rank 60, players can complete {} to unlock forging and claim their first Calamity Weapon.',
             '歷練等級達到 60 級後，完成支線任務《{}》即可解鎖災厄武器鍛造並領取首把災厄武器。',
             '历练等级达到 60 级后，完成支线任务《{}》即可解锁灾厄武器锻造并领取首把灾厄武器。',
             '冒険レベル60に到達後、サイドクエスト「{}」をクリアすると、カラミティアームズの鍛造が解放され、最初の1本を受け取れる。',
             '수련 레벨 60에 도달한 뒤 사이드 퀘스트 ‘{}’를 완료하면 재앙 무기 제작이 해금되고 첫 재앙 무기를 받을 수 있다.').format(quest)


def changes(v, lang, dir_, characters):
    p = phrases(lang)
    by_slug = {c['slug']: c for c in characters}

    def names(slugs):
        return p(', ', '、', '、', '、', ', ').join(
            f"[{cell(name_in(by_slug[s]['names'], lang))}]({link(dir_, 'characters/' + s)})" for s in slugs)

    lines = []
    if v == '1.1':
        lines += [p('Mistwharf opened. Its fishing shop sells Inactive Geniemons with the At Peace and Deft traits.',
                    '新增煙津渡。當地的釣魚商店販售帶有悠閑和巧手潛質的失活魔靈。',
                    '新增烟津渡。当地的钓鱼商店出售带有悠闲和巧手潜质的失活魔灵。',
                    '煙津渡が開放され、釣りショップで「のんびり」と「器用」の特性を持つ非活性化ジェネモンが購入可能になった。',
                    '연진 나루터가 열렸다. 낚시 상점에서는 느긋과 능수 잠재력을 지닌 비활성 마령을 판매한다.')]
        lines += [p('Luminous Jellomon joined the Inactive Geniemons.', '新增失活魔靈燦爛搖搖凍。', '新增失活魔灵灿烂摇摇冻。',
                    '非活性化ジェネモンにキラメキ‐ユラユラゼリーが加わった。', '비활성 마령에 찬란한 흔들흔들 젤리가 추가됐다.')]
    if v == '1.2':
        lines += [p('French became available for game text.', '遊戲文字新增法文選項。', '游戏文字新增法语选项。',
                    'ゲームの表示言語にフランス語が加わった。', '게임 텍스트 언어에 프랑스어가 추가됐다.')]
    if v == '1.3':
        lines += [p('First characters with a higher Intron cap', '首批提高溯源上限的角色', '首批提高溯源上限的角色',
                    'オリジン上限引き上げの第1弾', '첫 근원 상한 상향 대상') + ' · ' + names(['hellfire', 'rebecca'])]
    if v == '1.4':
        lines += [p('Flodia Bloomfield Station opened with two areas, Bloomfield Station and Ironworks.',
                    '新增百花車站地圖，包含百花車站與鍛鐵廠。', '新增百花车站地图，包含百花车站与锻铁厂。',
                    '新マップ「フラワー駅」にフラワー駅と鍛鉄工場が登場した。', '신규 블룸필드역 맵에는 블룸필드역과 제철소가 있다.'),
                  forging(lang, dir_),
                  p('The Abyssal Expedition unlock condition names the quest “The Calamity He Brought” in English. At Trial Rank 60 or higher, completing the quest lets players spend an Abyssal Compass to earn Calamity Weapon upgrade materials from these commissions.',
                    '深境委託「探險」的英文解鎖條件將任務寫作「The Calamity He Brought」。歷練等級達 60 級且完成任務後，可消耗深境羅盤接取委託，取得災厄武器強化材料。',
                    '深境委托“探险”的英文解锁条件将任务写作“The Calamity He Brought”。历练等级达 60 级且完成任务后，可消耗深境罗盘接取委托，获得灾厄武器强化材料。',
                    '深境依頼「探検」の英語の解放条件ではクエスト名が「The Calamity He Brought」となっている。冒険レベル60以上でクリア後、深境コンパスを消費して依頼を受け、カラミティアームズの強化素材を獲得できる。',
                    '심층 의뢰 ‘탐험’의 영어 해금 조건에는 퀘스트명이 “The Calamity He Brought”로 적혀 있다. 수련 레벨 60 이상에서 퀘스트를 완료하면 심층 나침반을 사용해 의뢰를 받고 재앙 무기 강화 재료를 얻을 수 있다.')]
        lines += [p('The profile menu now lets players edit, share and import character appearance presets.',
                    '個人資料選單新增角色外觀預設的編輯、分享與匯入功能。', '个人资料菜单新增角色外观预设的编辑、分享与导入功能。',
                    'プロフィールのメニューでキャラクターの外見プリセットを編集、共有、インポートできるようになった。',
                    '프로필 메뉴에서 캐릭터 외형 프리셋을 편집하고 공유하거나 가져올 수 있게 됐다.')]
    if v == '1.5':
        lines += [p('The Guild Shop added Calamity Weapon upgrade materials, including Radiant Crystal.',
                    '協會商店新增璀璨晶塊等災厄武器強化材料。', '协会商店新增璀璨晶块等灾厄武器强化材料。',
                    '協会ショップに燦爛たる晶塊などの災厄武器強化素材が加わった。', '길드 상점에 찬란한 결정 등 재앙 무기 강화 재료가 추가됐다.'),
                  p('Players gained the option to hide Geniemons.', '新增隱藏魔靈的選項。', '新增隐藏魔灵的选项。',
                    'ジェネモンを非表示にできるようになった。', '마령 숨기기 옵션이 추가됐다.')]
    if v == '1.6':
        launch = sorted(c['slug'] for c in characters if c['version'] == '1.0' and c['slug'] not in ('berenica', 'psyche'))
        lines += [p('Mount Arcano opened with Arcano, Arcano Ruins and Mount Arcano Rift.',
                    '新增阿爾卡諾山，包含阿爾卡諾鎮、阿爾卡諾鎮廢墟和阿爾卡諾山裂隙。',
                    '新增阿尔卡诺山，包含阿尔卡诺镇、阿尔卡诺镇废墟和阿尔卡诺山裂隙。',
                    'アルカノ山にアルカノの町、アルカノの町の廃墟、アルカノ山の裂け目が登場した。',
                    '아르카노 산에 아르카노 마을, 아르카노 마을 폐허, 아르카노 산의 균열이 추가됐다.'),
                  p('Characters gained extra Weapon Proficiency. A co-op lobby opened and the At Peace trait on an accompanying Geniemon enabled automatic fishing.',
                    '新增角色額外武器精通與合作大廳。同行魔靈具有悠閑潛質時可自動釣魚。',
                    '新增角色额外武器精通与合作大厅。同行魔灵具有悠闲潜质时可自动钓鱼。',
                    '追加の武器熟練と協力プレイ用ロビーが登場した。同行するジェネモンが「のんびり」を持つと自動釣りが可能になる。',
                    '추가 무기 마스터리와 협동 로비가 도입됐다. 동행 마령에게 느긋 잠재력이 있으면 자동 낚시가 가능하다.'),
                  p('After the prologue, players can choose from the launch characters except Berenica and Psyche.',
                    '完成序章後，可從首發角色中選角，貝蕾妮卡與賽琪除外。','完成序章后，可从首发角色中选角，贝蕾妮卡与赛琪除外。',
                    '序章クリア後、ベレニカとサイキを除くサービス開始時のキャラクターから選べる。',
                    '서장 완료 후 베레니카와 프시케를 제외한 출시 당시 캐릭터 중에서 선택할 수 있다.') + ' ' + names(launch)]
        lines += [p("Chase and Showdown commissions added A Geniemon’s Ballad as a reward. Bounty Rewards exchanges it for a Geniemon Surprise Chest.",
                    '競逐和爭衡委託新增魔靈之歌獎勵，可在懸賞報酬兌換魔靈驚喜禮箱。',
                    '竞逐和争衡委托新增魔灵之歌奖励，可在悬赏报酬兑换魔灵惊喜礼箱。',
                    '競技と角逐の依頼報酬にジェネモンの歌が加わり、懸賞報酬でジェネモンサプライズボックスと交換できるようになった。',
                    '각축전과 쟁패 의뢰 보상으로 마령의 노래가 추가됐다. 현상금 보상에서 마령 깜짝 패키지로 교환할 수 있다.')]
    if v in ('1.6', '1.7'):
        group = ['lisbell', 'berenica', 'camilla'] if v == '1.6' else ['zhiliu', 'yuming']
        lines += [p('Seventh Intron', '第七溯源', '第七溯源', '第7オリジン', '일곱 번째 근원') + ' · ' + names(group)]
    if v == '1.7':
        lines += [p('Players can release Geniemons. Combat tutorials now explain Overflow Damage.',
                    '新增魔靈放生功能與充盈傷害戰鬥教學。','新增魔灵放生功能与充盈伤害战斗教学。',
                    'ジェネモンを逃がす機能とチャージダメージの戦闘チュートリアルが加わった。','마령 방생 기능과 오버차지 대미지 전투 튜토리얼이 추가됐다.')]
    if v == '1.8':
        lines += [p('Key bindings gained a Shooting-Focused option. Mobile display settings gained HDR and Bloom toggles, and the Android shop gained a cart.',
                    '按鍵設定新增專注射擊選項。手機版新增 HDR 與泛光開關，Android 商店新增購物車。',
                    '按键设置新增专注射击选项。手机版新增 HDR 与泛光开关，Android 商店新增购物车。',
                    'キー設定に集中射撃オプションが加わった。モバイル版では HDR とブルームを切り替えられ、Android 版のショップではカートが使える。',
                    '키 설정에 집중 사격 옵션이 추가됐다. 모바일판에서 HDR과 블룸을 전환할 수 있고 Android 상점에 장바구니가 생겼다.')]
    out = ['## ' + p('Gameplay changes', '玩法與功能更新', '玩法与功能更新', '新要素と変更点', '플레이 변경 사항'), '']
    return out + ['- ' + line for line in lines] + [''] if lines else []


def requirements(v, lang):
    """The 1.1, 1.2 and 1.5 recommended specs omit 'or better' on some fields."""
    if v not in ('1.1', '1.2', '1.5', '1.6', '1.7', '1.8'):
        return []
    p = phrases(lang)
    title = p('System requirements', '系統需求', '系统需求', '動作環境', '시스템 요구 사양')
    labels = [p('Platform', '平台', '平台', 'プラットフォーム', '플랫폼'), p('Minimum', '最低', '最低', '最低', '최소'),
              p('Recommended', '建議', '推荐', '推奨', '권장'), p('Free storage', '可用空間', '可用空间', '空き容量', '여유 공간')]
    ram = 8 if v in ('1.1', '1.2') else 12
    plus = '+' if v in ('1.6', '1.7', '1.8') else ''
    better = p(' or better', ' 或更高', ' 或更高', ' 以上', ' 이상')
    rec = better if plus else ''
    chip = f'Dimensity 9000+{rec}'
    if v == '1.8':  # the official site's four editions name the 9000, Steam's notice the 9000+
        chip += p(' (Steam notice) / Dimensity 9000 (official site notice)', '（Steam 公告）/ Dimensity 9000（官方網站公告）',
                  '（Steam 公告）/ Dimensity 9000（官方网站公告）', '（Steamのお知らせ）/ Dimensity 9000（公式サイトのお知らせ）',
                  '(Steam 공지) / Dimensity 9000(공식 사이트 공지)')
    body = [f'## {title}', '', '| ' + ' | '.join(labels) + ' |', '| --- | --- | --- | --- |',
            f'| Android | Android 8+, Snapdragon 845 / Dimensity 1000{better}, RAM ≥ 8 GB | Android 12{plus}, Snapdragon 8 Gen 1 / {chip}, RAM ≥ {ram} GB | ≥ 20 GB |',
            f'| iOS | iPhone 12{better}, iOS 15+ | iPhone 14 Pro{better}, iOS 17{plus} | ≥ 20 GB |',
            f'| PC | Windows 10 (64-bit)+, Core i5 (9th Gen) / Ryzen 5 2600X{better}, GTX 1060 / RX 580{better}, RAM ≥ 16 GB | Windows 10 (64-bit){plus}, Core i7 (10th Gen) / Ryzen 7 3700X{rec}, RTX 2060 / RX 5700 XT{rec}, RAM ≥ 32 GB | ≥ 40 GB |', '']
    both = p('Wired or wireless', '有線或無線', '有线或无线', '有線または無線', '유선 또는 무선')
    wired = p('Wired', '有線', '有线', '有線', '유선')
    wireless = p('Wireless', '無線', '无线', '無線', '무선')
    body += ["| " + p('PC controller', 'PC 控制器', 'PC 手柄', 'PC コントローラー', 'PC 컨트롤러') + ' | ' +
             p('Connection', '連接方式', '连接方式', '接続方式', '연결 방식') + ' |', '| --- | --- |',
             f'| Xbox Series / Xbox Elite | {both} |', f"| DualSense / DualSense Edge | {wireless if v == '1.1' else both} |",
             f"| DUALSHOCK 4 | {wired if v == '1.1' else both} |", '']
    if v != '1.1':
        body += [p('A wired connection is recommended for DualSense and DUALSHOCK 4.',
                   'DualSense 與 DUALSHOCK 4 建議使用有線連接。', 'DualSense 与 DUALSHOCK 4 建议使用有线连接。',
                   'DualSense と DUALSHOCK 4 は有線接続が推奨される。', 'DualSense와 DUALSHOCK 4는 유선 연결을 권장한다.'), '']
    return body
