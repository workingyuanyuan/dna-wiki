"""Labels and field handling for quest choices and investigations."""

from collections import defaultdict
import re

from pagetext import slug


DATA_LABELS = {
    'en': ('Client data, NPCs (npc.data.ts) at {c}', 'Client data, characters (char.data.ts) at {c}'),
    'zh-TW': ('用戶端資料：劇情人物（npc.data.ts），提交 {c}', '用戶端資料：角色（char.data.ts），提交 {c}'),
    'zh-CN': ('客户端数据：剧情人物（npc.data.ts），提交 {c}', '客户端数据：角色（char.data.ts），提交 {c}'),
    'ja': ('クライアントデータ：NPC（npc.data.ts）、コミット {c}', 'クライアントデータ：キャラクター（char.data.ts）、コミット {c}'),
    'ko': ('클라이언트 데이터: NPC(npc.data.ts), 커밋 {c}', '클라이언트 데이터: 캐릭터(char.data.ts), 커밋 {c}'),
}

LABELS = {
    'en': ('Quest NPC', 'Investigation', 'Impression check', 'Branch'),
    'zh-TW': ('任務人物', '調查', '印象檢定', '分支'),
    'zh-CN': ('任务人物', '调查', '印象检定', '分支'),
    'ja': ('クエストNPC', '調査', '印象判定', '分岐'),
    'ko': ('퀘스트 NPC', '조사', '인상 판정', '분기'),
}

IMPRESSION = {'Empathy': '共情', 'Chaos': '混沌', 'Morality': '道德', 'Wisdom': '才智', 'Benefit': '功利'}


def strip_game_markup(s):
    """Drop formatting and ruby readings, keeping the words they annotate."""
    return re.sub(r'</?[A-Za-z]*>|<(?:up text|Default note)="[^"]*">', '', s or '')


def each_dialogue(rows):
    for row in rows:
        yield row
        yield from each_dialogue(row.get('options') or [])


def choice_targets(quest, lang, page, first_number):
    """Resolve a choice within its node first, then to a unique target in its step."""
    occurrences = defaultdict(list)
    requests = set()
    standalone = set()
    for node in quest.get('nodes') or []:
        rows = node.get('dialogues') or []
        standalone.update((node['id'], row['id']) for row in rows)
        for row in each_dialogue(rows):
            if row.get('content', '').strip() and 'type' not in row:
                occurrences[row['id']].append(node['id'])
            requests.update((node['id'], opt['next']) for opt in row.get('options') or [] if 'next' in opt)
    destinations = {}
    for node_id, next_id in requests:
        matches = occurrences[next_id]
        if matches.count(node_id) == 1:
            target_node = node_id
        elif len(matches) == 1:
            target_node = matches[0]
        else:
            continue
        destinations[node_id, next_id] = target_node, next_id
    endpoints = set(destinations.values())
    titles = {}
    for node in quest.get('nodes') or []:
        for row in each_dialogue(node.get('dialogues') or []):
            key = node['id'], row['id']
            if key in endpoints:
                titles[key] = f"{LABELS[lang][3]} {first_number + len(titles)}"
    links = {
        source: f"[{titles[target]}]({page}#{slug(titles[target])})" if target in standalone else titles[target]
        for source, target in destinations.items()
    }
    return links, titles
