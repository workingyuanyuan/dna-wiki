---
title: "琳恩"
description: "琳恩是火屬性角色，使用重劍、雙槍，於 1.0 版推出。"
appliesTo: "《二重螺旋》1.8 版，國際服；名稱與遊戲文字取自提交 cf0dd61f26 的用戶端資料"
caveat: "琳恩不是抽卡取得：經委託密函取得其密函即可免費獲得，也可在商店購買。"
lastVerified: 2026-12-10
effectiveDate: "2025-10-28"
aliases:
  - "Lynn"
  - "リーン"
  - "린"
art:
  - title: "官方網站（國際版）：角色"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "圖檔"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-le.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)（英文）"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "用戶端資料：角色（char.data.ts），提交 cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "用戶端五種語言文字（translations.data.ts），提交 cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![琳恩](/art/characters/lynn.webp)

## 基本資料

| 項目 | 內容 |
| --- | --- |
| 屬性 | 火屬性 |
| 武器精通 | 重劍、雙槍 |
| 定位 | 輸出 |
| 陣營 | 海伯利亞帝國 |
| 稱號 | 封鎖的躁動 |
| 出生地 | 海伯利亞帝國 |
| 生日 | 4 月 17 日 |
| 中文配音 | 常蓉珊 |
| 日文配音 | 佐藤利奈 |
| 英文配音 | Jess Nesling |
| 韓文配音 | 소연 |
| 推出版本 | 1.0（2025-10-28） |
| 取得方式 | 以委託密函的「密函：琳恩」免費獲得，或在商店購買 |
| 檔案與語音 | [琳恩檔案](/zh-tw/profiles/lynn/) |

## 技能

### 致命綻放

傷害技能

> 對面前範圍內的敵人造成火屬性傷害並附加「裂傷」。

### 火藥酬賓

增益技能

> 將遠端武器切換為「漢塞爾與格雷特」，只能使用技能和射擊，且僅可通過[致命綻放]移動。
>
> 進行射擊時，對面前的所有敵人造成傷害。射擊持續期間，自身每隔0.2秒獲得1層攻擊速度提高，最多疊加35層。
>
> 使用「漢塞爾與格雷特」期間，自身受到傷害時不會產生僵直並持續消耗神智，神智下降為0或再次使用此技能時收回「漢塞爾與格雷特」。

### 戰術速射

被動

> 不進行射擊時，自身每秒獲得1層「預裝填」，最多疊加6層。進行射擊時，消耗所有「預裝填」，在一段時間內獲得「火力壓制」：根據消耗「預裝填」的層數提高造成的傷害。
>
> 「火力壓制」持續期間無法獲得「預裝填」。

### 不可饒恕

被動

> 「裂傷創口」計數達到上限時立即移除「裂傷」並造成傷害

### 火獄製造

協戰

> [僅在作為協戰同伴登場時生效]
>
> 自身和火屬性隊友攻擊提高。

## 溯源

| 溯源 | 內容 |
| --- | --- |
| 溯源 1 | 進入戰鬥時，獲得6層「預裝填」。同時獲得昂揚提高35%，持續60秒。 |
| 溯源 2 | 「火藥酬賓」持續期間受到的傷害降低30%，攻擊速度提高的疊加間隔降低至0.06秒。 |
| 溯源 3 | 「致命綻放」等級+2，「戰術速射」等級+1。 |
| 溯源 4 | 對生命值百分比低於50%的目標，造成的傷害提高70%。 |
| 溯源 5 | 「火藥酬賓」等級+2，「戰術速射」等級+1。 |
| 溯源 6 | 「火藥酬賓」期間使用「漢塞爾與格雷特」觸發額外效果時為目標附加「裂傷」，持續8秒。 |
