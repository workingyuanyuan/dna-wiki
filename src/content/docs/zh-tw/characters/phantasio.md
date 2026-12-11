---
title: "幻景"
description: "幻景是暗屬性角色，使用重劍、霰彈槍，於 1.0 版推出。"
appliesTo: "《二重螺旋》1.8 版，國際服；名稱與遊戲文字取自提交 cf0dd61f26 的用戶端資料"
caveat: "幻景不是抽卡取得：經委託密函取得其密函即可免費獲得，也可在商店購買。"
lastVerified: 2026-12-10
effectiveDate: "2025-10-28"
aliases:
  - "Phantasio"
  - "ファンタジオ"
  - "환상"
art:
  - title: "官方網站（國際版）：角色"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "圖檔"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-hj.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)（英文）"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "用戶端資料：角色（char.data.ts），提交 cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "用戶端五種語言文字（translations.data.ts），提交 cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![幻景](/art/characters/phantasio.webp)

## 基本資料

| 項目 | 內容 |
| --- | --- |
| 屬性 | 暗屬性 |
| 武器精通 | 重劍、霰彈槍 |
| 定位 | 輸出 |
| 陣營 | 無陣營 |
| 稱號 | 無名歌者 |
| 出生地 | 海伯利亞帝國 |
| 生日 | 10 月 9 日 |
| 中文配音 | 吕思衡 |
| 日文配音 | KENN |
| 英文配音 | Jack Ayres |
| 韓文配音 | 장서화 |
| 推出版本 | 1.0（2025-10-28） |
| 取得方式 | 以委託密函的「密函：幻景」免費獲得，或在商店購買 |
| 檔案與語音 | [幻景檔案](/zh-tw/profiles/phantasio/) |

## 技能

### 宣敘調

傷害技能

> 對面前範圍內的敵人造成暗屬性傷害，並附加5層「柔板」，最多疊加10層，疊加時刷新剩餘時間。
>
> 「化身為獸」狀態中，此技能被替換為「詠歎調」。

### 幕啟

增益技能

> 進入「化身為獸」狀態。「化身為獸」狀態中持續消耗神智，神智下降為0時退出「化身為獸」狀態。
>
> 「化身為獸」狀態中，無法使用武器。
>
> 近戰攻擊被替換為「狂怒的銳爪」，進行最多四段的連續攻擊，造成暗屬性傷害；在空中釋放時，落地並對周圍範圍內的敵人造成暗屬性傷害。
>
> 遠程攻擊被替換為「悲慟的鳴嘯」，發射能量射線進行攻擊，造成暗屬性傷害。
>
> 「狂怒的銳爪」第三段和「悲慟的鳴嘯」造成傷害時,觸發「二重唱」效果；「狂怒的銳爪」第四段和空中下落造成傷害時，觸發「休止符」效果。

### 舞台演繹

被動

> 「化身為獸」狀態中，基於自身最大神智，提高自身攻擊。
>
> 自身可通過釋放技能獲得「沉浸度」，「沉浸度」上限與最大神智相等。釋放「宣敘調」「詠歎調」時，獲得一定量的「沉浸度」；「化身為獸」狀態中，每秒獲得一定量的「沉浸度」。
>
> 「化身為獸」狀態中「沉浸度」達到上限時，自動進入「化身為獸·獻奉」狀態。

### 協奏曲

被動

> 「狂怒的銳爪」第三段和「悲慟的鳴嘯」造成傷害時，有概率附加1層「柔板」。

### 天平裁決

協戰

> [僅在作為協戰同伴登場時生效]
>
> 自身和暗屬性隊友攻擊提高。

## 溯源

| 溯源 | 內容 |
| --- | --- |
| 溯源 1 | 「二重唱」獲得的「沉浸度」提高至最大神智的1.5%。 |
| 溯源 2 | 釋放「狂怒的銳爪」第三段和「悲慟的鳴嘯」期間受到的傷害降低25%，「協奏曲」附加「柔板」的概率提升至100%。 |
| 溯源 3 | 「宣敘調」等級+2，「舞台演繹」等級+1。 |
| 溯源 4 | [狂怒的銳爪]第四段和空中下落造成傷害時，如果目標帶有10層[柔板]，傷害提高110%。 |
| 溯源 5 | 「幕啟」等級+2，「舞台演繹」等級+1。 |
| 溯源 6 | [急板]額外獲得昂揚提高90%效果；觸發[二重唱]的獲得[沉浸度]效果時，[急板]持續時間延長0.2秒。 |
