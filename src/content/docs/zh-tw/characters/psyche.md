---
title: "賽琪"
description: "賽琪是風屬性角色，使用長柄、突擊槍，於 1.0 版推出。"
appliesTo: "《二重螺旋》1.8 版，國際服；名稱與遊戲文字取自提交 cf0dd61f26 的用戶端資料"
caveat: "賽琪不是抽卡取得：經委託密函取得其密函即可免費獲得，也可在商店購買。"
lastVerified: 2026-12-10
effectiveDate: "2025-10-28"
aliases:
  - "Psyche"
  - "赛琪"
  - "サイキ"
  - "프시케"
art:
  - title: "官方網站（國際版）：角色"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "圖檔"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-sq.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)（英文）"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "用戶端資料：角色（char.data.ts），提交 cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "用戶端五種語言文字（translations.data.ts），提交 cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![賽琪](/art/characters/psyche.webp)

## 基本資料

| 項目 | 內容 |
| --- | --- |
| 屬性 | 風屬性 |
| 武器精通 | 長柄、突擊槍 |
| 定位 | 輸出 |
| 陣營 | 無陣營 |
| 稱號 | 繭的白晝夢 |
| 出生地 | 海伯利亞帝國 |
| 生日 | 6 月 22 日 |
| 中文配音 | 张琦 |
| 日文配音 | 佐藤聡美 |
| 英文配音 | Eleanor Bennett |
| 韓文配音 | 유영 |
| 推出版本 | 1.0（2025-10-28） |
| 取得方式 | 以委託密函的「密函：賽琪」免費獲得，或在商店購買 |
| 檔案與語音 | [賽琪檔案](/zh-tw/profiles/psyche/) |

## 技能

### 抽繭成夢

傷害技能

> 向前突進，並在原地生成1個「幻象」。此技能可在任意時機釋放，且不打斷當前動作。「破繭」狀態中，此技能被替換為「逐光」。

### 腐草為螢

增益技能

> 進入「破繭」狀態，獲得飛行能力。「破繭」狀態中只能使用技能和進行射擊。「破繭」狀態中持續消耗神智，神智下降為0或再次使用此技能時退出「破繭」狀態。
>
> 生命值百分比大於15%時，「破繭」狀態中每秒流失生命，而不消耗神智。流失的生命按一定比例轉化為超限護盾。

### 螢燭微光

被動

> 造成的傷害暴擊時，隨機獲得攻擊提高、技能威力提高、背水提高效果中1個。
>
> 基於自身的增益效果的數量，提高造成的傷害，最多計算12個增益效果。

### 譬如朝露

被動

> 釋放「腐草為螢」時，如果自身生命值百分比大於等於75%，獲得「譬如朝露」：計算昂揚和背水時，自身生命值百分比強制視為1%。該效果每120秒最多觸發1次。

### 歡宴風聞

協戰

> [僅在作為協戰同伴登場時生效]
>
> 自身和風屬性隊友攻擊提高。

## 溯源

| 溯源 | 內容 |
| --- | --- |
| 溯源 1 | 釋放「抽繭成夢」和「逐光」時，回復自身10%的最大生命，並獲得造成的傷害提高35%效果，持續12秒。 |
| 溯源 2 | [破繭]狀態中，每5秒發射16枚[浮光鱗粉]；[浮光鱗粉]和[鱗粉印記]造成傷害時，有35%概率在目標處生成1個[幻象]。 |
| 溯源 3 | 「抽繭成夢」等級+2，「螢燭微光」等級+1。 |
| 溯源 4 | 「破繭」狀態中自身獲得「羽化」：受到傷害時不會產生僵直，受到的傷害降低25%，拾取范圍增加15。 |
| 溯源 5 | 「腐草為螢」等級+2，「螢燭微光」等級+1。 |
| 溯源 6 | 「破繭」狀態中自身全屬性穿透提高50%。 |
