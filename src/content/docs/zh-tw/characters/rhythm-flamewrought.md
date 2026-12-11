---
title: "黎瑟·浴火"
description: "黎瑟·浴火是雷屬性角色，使用單手劍、榴炮，於 1.7 版推出。"
appliesTo: "《二重螺旋》1.8 版，國際服；名稱與遊戲文字取自提交 cf0dd61f26 的用戶端資料"
caveat: "黎瑟·浴火不是抽卡取得：經委託密函取得其密函即可免費獲得，也可在商店購買。"
lastVerified: 2026-12-10
effectiveDate: "2026-10-20"
aliases:
  - "Rhythm: Flamewrought"
  - "リズム・焔を纏う者"
  - "리듬·되살아난 불꽃"
art:
  - title: "官方網站（國際版）：角色"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "圖檔"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-rhythm.webp
sources:
  - title: "Duet Night Abyss – October 20, 2026 [Towards the Dawn] Version Update Notes（英文）"
    url: https://store.steampowered.com/news/app/3950020/view/1846651706693387
  - title: "用戶端資料：角色（char.data.ts），提交 cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "用戶端五種語言文字（translations.data.ts），提交 cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![黎瑟·浴火](/art/characters/rhythm-flamewrought.webp)

## 基本資料

| 項目 | 內容 |
| --- | --- |
| 屬性 | 雷屬性 |
| 武器精通 | 單手劍、榴炮 |
| 定位 | 輸出 |
| 陣營 | 無陣營 |
| 稱號 | 向晨光跋涉 |
| 出生地 | 海伯利亞帝國 |
| 生日 | 8 月 19 日 |
| 中文配音 | 橙璃 |
| 日文配音 | 瀬戸麻沙美 |
| 英文配音 | Sophie Colquhoun |
| 韓文配音 | 김예림 |
| 推出版本 | 1.7（2026-10-20） |
| 取得方式 | 以委託密函的「密函：黎瑟·浴火」免費獲得，或在商店購買 |
| 檔案與語音 | [黎瑟·浴火檔案](/zh-tw/profiles/rhythm-flamewrought/) |

## 技能

### 迸發射擊

傷害技能

> 使用[狙擊槍]對面前範圍內的敵人造成雷屬性傷害，並獲得[戰術裝填]。

### 渦流狙擊

增益技能

> 召喚2把[電流步槍]，將遠端武器切換為[狙擊槍]並進入[狙擊模式]，可消耗神智進行射擊，再次使用此技能、使用遠程攻擊時退出[狙擊模式]。
>
> [狙擊模式]期間每0.2秒獲得1層[專注]。

### 電能協同

被動

> 使用[強化狙擊子彈]造成傷害時，消耗1層[雷屬性紊亂]並獲得1層[電流掌握]，最多疊加6層。

### 技術磨鍊

被動

> [狙擊槍]和[電流步槍]造成的傷害提高，提高倍率為[遠端武器暴擊率×（遠端武器暴擊傷害-100%）]，最低為0。

### 神罰降下

協戰

> [僅在作為協戰同伴登場時生效]
>
> 自身和雷屬性隊友攻擊提高。

## 溯源

| 溯源 | 內容 |
| --- | --- |
| 溯源 1 | [狙擊槍]射擊時不再有後坐力，[狙擊槍]射出[強化狙擊子彈]時，額外釋放1次[迸發射擊]，此次釋放不消耗神智且不會退出[狙擊模式]。 |
| 溯源 2 | [狙擊模式]期間，若有其他可被敵人發現的隊友，自身無法被敵人發現。長按戰技可自動鎖定強敵，再次使用長按或退出[狙擊模式]取消鎖定。<br>[狙擊模式]期間，若自身技能速度高於2，造成的技能傷害提高(獨立)，提高倍率為[技能速度屬性值×15]%。 |
| 溯源 3 | [迸發射擊]等級+2，[電能協同]等級+1。 |
| 溯源 4 | [狙擊模式]期間，每0.2秒額外獲得1層[專注]，每層[專注]額外提供昂揚提高3%。 |
| 溯源 5 | [渦流狙擊]等級+2，[電能協同]等級+1。 |
| 溯源 6 | 半徑50米以內的敵人可被穿過場景透視，且[迸發射擊]可以穿過場景造成傷害；[狙擊模式]期間，自身獲得全屬性穿透提高60%。 |
