---
title: "妮弗尔夫人"
description: "妮弗尔夫人是光属性角色，使用太刀、手枪，于 1.0 版推出。"
appliesTo: "《二重螺旋》1.8 版，国际服；名称与游戏文字取自提交 cf0dd61f26 的客户端数据"
caveat: "妮弗尔夫人不是抽卡获得：经委托密函获得其密函即可免费获得，也可在商店购买。"
lastVerified: 2026-12-10
effectiveDate: "2025-10-28"
aliases:
  - "Lady Nifle"
  - "妮弗爾夫人"
  - "ニフル夫人"
  - "나이플 부인"
art:
  - title: "官方网站（国际版）：角色"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "图档"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-nfefr.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)（英文）"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "客户端数据：角色（char.data.ts），提交 cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "客户端五种语言文字（translations.data.ts），提交 cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![妮弗尔夫人](/art/characters/lady-nifle.webp)

## 基本资料

| 项目 | 内容 |
| --- | --- |
| 属性 | 光属性 |
| 武器精通 | 太刀、手枪 |
| 定位 | 输出 |
| 阵营 | 无阵营 |
| 称号 | 雾海引渡人 |
| 出生地 | 艾利西安传颂会 |
| 生日 | 2 月 29 日 |
| 中文配音 | 姜贺 |
| 日文配音 | 井上喜久子 |
| 英文配音 | Allegra Marland |
| 韩文配音 | 이달래 |
| 推出版本 | 1.0（2025-10-28） |
| 获得方式 | 以委托密函的「密函：妮弗尔夫人」免费获得，或在商店购买 |
| 档案与语音 | [妮弗尔夫人档案](/zh-cn/profiles/lady-nifle/) |

## 技能

### 月猎

伤害技能

> 生成1枚[月猎]，并将技能替换为[日食]。
>
> [月猎]：生成后立即对范围内的敌人造成暗属性伤害，并附加移动速度降低效果。

### 雾海安魂

增益技能

> 进入[送葬]状态，进入时，如果自身技能范围大于100%，将技能范围超过100%的部分按一定比例转化为技能威力，并将技能范围降低至100%，持续到[送葬]状态结束。
>
> [送葬]状态中，远程武器的触发概率提高，释放[月猎]时不消耗神智、并将伤害目标拉向范围中心，释放[日食]时不消耗神智、伤害倍率增加。
>
> 持续一段时间或释放6次[月猎]和[日食]后退出[送葬]状态。

### 啼鸣交织

被动

> 基于远程武器的触发概率，[月猎]生成后，有概率在相同位置生成1枚[日食]，[日食]生成后，有概率在相同位置生成1枚[月猎]。通过此效果生成的[月猎]和[日食]不会受到[雾海安魂]的强化。

### 黄昏

被动

> [月猎]可以触发暗属性额外效果，[日食]可以触发光属性额外效果。

### 十日流金

协战

> [仅在作为协战同伴登场时生效]
>
> 自身和光属性队友攻击提高。

## 溯源

| 溯源 | 内容 |
| --- | --- |
| 溯源 1 | [啼鸣交织]效果概率增加15%，概率上限增加至65%。 |
| 溯源 2 | [月猎]造成伤害后，目标在3秒内受到[日食]的伤害提高75%；[日食]造成伤害后，目标在3秒内受到[月猎]的伤害提高75%。 |
| 溯源 3 | [月猎]等级+2，[啼鸣交织]等级+1。 |
| 溯源 4 | 自身受到的治疗提高50%，神智回复量提高25%。 |
| 溯源 5 | [雾海安魂]等级+2，[啼鸣交织]等级+1。 |
| 溯源 6 | 使用远程武器造成伤害时，有25%概率在目标位置随机生成1枚[月猎]或[日食]，效果每秒最多触发1次。 |
