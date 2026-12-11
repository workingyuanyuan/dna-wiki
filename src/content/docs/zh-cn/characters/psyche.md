---
title: "赛琪"
description: "赛琪是风属性角色，使用长柄、突击枪，于 1.0 版推出。"
appliesTo: "《二重螺旋》1.8 版，国际服；名称与游戏文字取自提交 cf0dd61f26 的客户端数据"
caveat: "赛琪不是抽卡获得：经委托密函获得其密函即可免费获得，也可在商店购买。"
lastVerified: 2026-12-10
effectiveDate: "2025-10-28"
aliases:
  - "Psyche"
  - "賽琪"
  - "サイキ"
  - "프시케"
art:
  - title: "官方网站（国际版）：角色"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "图档"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-sq.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)（英文）"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "客户端数据：角色（char.data.ts），提交 cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "客户端五种语言文字（translations.data.ts），提交 cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![赛琪](/art/characters/psyche.webp)

## 基本资料

| 项目 | 内容 |
| --- | --- |
| 属性 | 风属性 |
| 武器精通 | 长柄、突击枪 |
| 定位 | 输出 |
| 阵营 | 无阵营 |
| 称号 | 茧的白昼梦 |
| 出生地 | 海伯利亚帝国 |
| 生日 | 6 月 22 日 |
| 中文配音 | 张琦 |
| 日文配音 | 佐藤聡美 |
| 英文配音 | Eleanor Bennett |
| 韩文配音 | 유영 |
| 推出版本 | 1.0（2025-10-28） |
| 获得方式 | 以委托密函的「密函：赛琪」免费获得，或在商店购买 |
| 档案与语音 | [赛琪档案](/zh-cn/profiles/psyche/) |

## 技能

### 抽茧成梦

伤害技能

> 向前突进，并在原地生成1个[幻象]。此技能可在任意时机释放，且不打断当前动作。[破茧]状态中，此技能被替换为[逐光]。

### 腐草为萤

增益技能

> 进入[破茧]状态，获得飞行能力。[破茧]状态中只能使用技能和进行射击。[破茧]状态中持续消耗神智，神智下降为0或再次使用此技能时退出[破茧]状态。
>
> 生命值百分比大于15%时，[破茧]状态中每秒流失生命，而不消耗神智。流失的生命按一定比例转化为超限护盾。

### 萤烛微光

被动

> 造成的伤害暴击时，随机获得攻击提高、技能威力提高、背水提高效果中1个。
>
> 基于自身的增益效果的数量，提高造成的伤害，最多计算12个增益效果。

### 譬如朝露

被动

> 释放[腐草为萤]时，如果自身生命值百分比大于等于75%，获得[譬如朝露]：计算昂扬和背水时，自身生命值百分比强制视为1%。该效果每120秒最多触发1次。

### 欢宴风闻

协战

> [仅在作为协战同伴登场时生效]
>
> 自身和风属性队友攻击提高。

## 溯源

| 溯源 | 内容 |
| --- | --- |
| 溯源 1 | 释放[抽茧成梦]和[逐光]时，回复自身10%的最大生命，并获得造成的伤害提高35%效果，持续12秒。 |
| 溯源 2 | [破茧]状态中，每5秒发射16枚[浮光鳞粉]；[浮光鳞粉]和[鳞粉印记]造成伤害时，有35%概率在目标处生成1个[幻象]。 |
| 溯源 3 | [抽茧成梦]等级+2，[萤烛微光]等级+1。 |
| 溯源 4 | [破茧]状态中自身获得[羽化]：受到伤害时不会产生僵直，受到的伤害降低25%，拾取范围增加15。 |
| 溯源 5 | [腐草为萤]等级+2，[萤烛微光]等级+1。 |
| 溯源 6 | [破茧]状态中自身全属性穿透提高50%。 |
