---
title: "妮弗爾夫人"
description: "妮弗爾夫人是光屬性角色，使用太刀、手槍，於 1.0 版推出。"
appliesTo: "《二重螺旋》1.8 版，國際服；名稱與遊戲文字取自提交 cf0dd61f26 的用戶端資料"
caveat: "妮弗爾夫人不是抽卡取得：經委託密函取得其密函即可免費獲得，也可在商店購買。"
lastVerified: 2026-12-10
effectiveDate: "2025-10-28"
aliases:
  - "Lady Nifle"
  - "妮弗尔夫人"
  - "ニフル夫人"
  - "나이플 부인"
art:
  - title: "官方網站（國際版）：角色"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "圖檔"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-nfefr.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)（英文）"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "用戶端資料：角色（char.data.ts），提交 cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "用戶端五種語言文字（translations.data.ts），提交 cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![妮弗爾夫人](/art/characters/lady-nifle.webp)

## 基本資料

| 項目 | 內容 |
| --- | --- |
| 屬性 | 光屬性 |
| 武器精通 | 太刀、手槍 |
| 定位 | 輸出 |
| 陣營 | 無陣營 |
| 稱號 | 霧海引渡人 |
| 出生地 | 艾利西安傳頌會 |
| 生日 | 2 月 29 日 |
| 中文配音 | 姜贺 |
| 日文配音 | 井上喜久子 |
| 英文配音 | Allegra Marland |
| 韓文配音 | 이달래 |
| 推出版本 | 1.0（2025-10-28） |
| 取得方式 | 以委託密函的「密函：妮弗爾夫人」免費獲得，或在商店購買 |
| 檔案與語音 | [妮弗爾夫人檔案](/zh-tw/profiles/lady-nifle/) |

## 技能

### 月獵

傷害技能

> 生成1枚[月獵]，並將技能替換為[日食]。
>
> [月獵]：生成後立即對範圍內的敵人造成暗屬性傷害，並附加移動速度降低效果。

### 霧海安魂

增益技能

> 進入[送葬]狀態，進入時，如果自身技能範圍大於100%，將技能範圍超過100%的部分按一定比例轉化為技能威力，並將技能範圍降低至100%，持續到[送葬]狀態結束。
>
> [送葬]狀態中，遠端武器的觸發概率提高，釋放[月獵]時不消耗神智、並將傷害目標拉向範圍中心，釋放[日食]時不消耗神智、傷害倍率增加。
>
> 持續一段時間或釋放6次[月獵]和[日食]後退出[送葬]狀態。

### 啼鳴交織

被動

> 基於遠端武器的觸發概率，[月獵]生成後，有概率在相同位置生成1枚[日食]，[日食]生成後，有概率在相同位置生成1枚[月獵]。通過此效果生成的[月獵]和[日食]不會受到[霧海安魂]的強化。

### 黃昏

被動

> [月獵]可以觸發暗屬性額外效果，[日食]可以觸發光屬性額外效果。

### 十日流金

協戰

> [僅在作為協戰同伴登場時生效]
>
> 自身和光屬性隊友攻擊提高。

## 溯源

| 溯源 | 內容 |
| --- | --- |
| 溯源 1 | 「啼鳴交織」效果概率增加15%，概率上限增加至65%。 |
| 溯源 2 | [月獵]造成傷害後，目標在3秒內受到[日食]的傷害提高75%；[日食]造成傷害後，目標在3秒內受到[月獵]的傷害提高75%。 |
| 溯源 3 | [月獵]等級+2，[啼鳴交織]等級+1。 |
| 溯源 4 | 自身受到的治療提高50%，神智回復量提高25%。 |
| 溯源 5 | 「霧海安魂」等級+2，「啼鳴交織」等級+1。 |
| 溯源 6 | 使用遠端武器造成傷害時，有25%概率在目標位置隨機生成1枚「月獵」或「日食」，效果每秒最多觸發1次。 |
