---
title: "Yuming"
description: "Yuming is an Electro character using the Polearm and Assault Rifle, added in version 1.2."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Yuming is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2026-03-10"
aliases:
  - "煜明"
  - "ユーミン"
  - "욱명"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-ym.webp
sources:
  - title: "The Wind Awakening, Part Ⅱ – Update Notes"
    url: https://store.steampowered.com/news/app/3950020/view/1823825466499058
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
  - title: "Client data, weapons (weapon.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/weapon.data.ts
---

![Yuming](/art/characters/yuming.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Electro |
| Weapon proficiency | Polearm, Assault Rifle |
| Roles | DPS |
| Combat tags | Skill DMG Dealt, Weapon DMG |
| Faction | Huaxu |
| Affiliation | Magistrates of Yingtian |
| Associated weapon | [Venial Sinscales](/weapons/venial-sinscales/) |
| Title | Sinless Cagedman |
| Birthplace | Huaxu |
| Birthday | November 11 |
| Voice actor (Chinese) | 卢力峰DK |
| Voice actor (Japanese) | 細谷佳正 |
| Voice actor (English) | Dominic Thorburn |
| Voice actor (Korean) | 김민주 |
| Version added | 1.2 (2026-03-10) |
| How obtained | Free with “Secret Letter: Yuming” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Yuming: Profile](/profiles/yuming/) |

## Expedition traits

| Ascension stage at unlock (0 = initial) | Trait | Trait level |
| --- | --- | --- |
| 0 | Impression: Morality | 1 |
| 2 | Rapt Attention | 1 |
| 4 | Gleaner | 1 |

## Skill upgrade materials

Each upgrade cost applies separately to **Precipitous Thunderfall**, **Grimscales** and **Soaring Sky-High**.

| Upgrade order | Materials per skill |
| --- | --- |
| 1 | Coin ×1400, Chain ×3, Vehicle Armour ×1 |
| 2 | Coin ×2600, Chain ×6, Vehicle Armour ×2 |
| 3 | Coin ×3200, Chain ×9, Vehicle Armour ×3, Luno Memento ×4 |
| 4 | Coin ×7300, Chain ×15, Vehicle Armour ×5, Luno Memento ×6 |
| 5 | Coin ×9000, Chain ×30, Vehicle Armour ×10, Luno Memento ×8 |
| 6 | Coin ×30000, Luno Memento ×10, Sacred Candle ×6, Ring of Justice Rekindled ×1 |
| 7 | Coin ×47000, Luno Memento ×10, Sacred Candle ×8, Ring of Justice Rekindled ×1 |
| 8 | Coin ×90000, Serum Syringe ×1, Ring of Justice Rekindled ×2, Twilight Tread ×1 |
| 9 | Coin ×170000, Serum Syringe ×2, Ring of Justice Rekindled ×2, Twilight Tread ×1 |
| Total per skill | Coin ×360500, Chain ×63, Vehicle Armour ×21, Luno Memento ×38, Sacred Candle ×14, Ring of Justice Rekindled ×6, Serum Syringe ×3, Twilight Tread ×2 |

## Skills

### Precipitous Thunderfall

Buff skill

> Yuming leaps into the air, and the next Plunging Attack is replaced with [Starlight Descent]. Using this skill in [Xuanjiao Manifest] state grants Yuming 1 [Reverse Scale].
>
> When the amount of [Reverse Scale] reaches its maxium, [Starlight Descent] is enhanced to [Starstorm Descent].

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 24 | Skill Efficiency |  |  |
| [Starlight Descent] DMG |  |  | 50 |  |
| [Starstorm Descent] DMG |  |  | 50 |  |
| [Starlight Descent] DMG Radius | 10m | Skill Range |  |  |
| [Raging Thunder] DMG |  | Skill Intensity | 33 | 30 |
| [Raging Thunder] DMG Radius | 3m | Skill Range |  |  |
| DMG Boost Duration | 8s | Skill Duration |  |  |

**Starlight Descent**

> Plunges at high speed, dealing AoE Electro Damage on impact. This attack is regarded as a melee weapon Plunging Attack. Using this skill in [Xuanjiao Manifest] state triggers [Wyrmcall Clouds].

**Wrathscale**

> Reverse Scale persists, with a maximum of 6 scales existing at the same time. The scales are removed when the [Xuanjiao Manifest] state ends.

**Wyrmcall Clouds**

> Spawns [Raging Thunders] at targets struck by [Starlight Descent] or [Starstorm Descent], dealing Electro AoE Damage. A maximum of 5 targets can be selected.

**Starstorm Descent**

> Consumes all [Reverse Scales] to grant a Damage Dealt Increase to self.
>
> Then plunges at high speed, dealing Electro AoE Damage on impact. Counts as a Plunging Attack from a melee weapon. While in [Xuanjiao Manifest], also triggers [Wyrmcall Clouds].

### Grimscales

Buff skill

> Deals Electro AoE Damage to enemies in front and enters the [Xuanjiao Manifest] state.
>
> While active, applies [Thunderous Onslaught] to nearby enemies.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 100 | Skill Efficiency |  |  |
| Skill DMG |  | Skill Intensity | 33 | 50 |
| Skill DMG Radius | 10m | Skill Range |  |  |
| [Xuanjiao] Max DMG Absorption | 37%Max HP · 44%Max HP · 51%Max HP · 58%Max HP · 65%Max HP · 72%Max HP · 79%Max HP · 86%Max HP · 93%Max HP · 100%Max HP · 107%Max HP · 114%Max HP · 121%Max HP · 128%Max HP · 135%Max HP · 142%Max HP · 149%Max HP · 156%Max HP · 163%Max HP · 170%Max HP · 177%Max HP · 184%Max HP · 191%Max HP · 198%Max HP · 205%Max HP · 212%Max HP · 219%Max HP · 226%Max HP · 233%Max HP · 240%Max HP |  |  |  |
| [Thunderous Onslaught] Effect Radius | 20m | Skill Range |  |  |
| [Thunderous Onslaught] DMG |  | Skill Intensity |  |  |

**Xuanjiao Manifest**

> Immune to Hitstun. Xuanjiao hovers around [Yuming].
>
> Xuanjiao absorbs HP damage inflicted on [Yuming]. When the absorbed amount reaches a set percentage of [Yuming]'s Max HP, [Xuanjiao Manifest] ends.

**Thunderous Onslaught**

> Targets with [Thunderous Onslaught] take additional Electro DMG from [Yuming] 1 time when damaged by [Yuming] or Electro allies. Can trigger on the same target once every 2s.

### Soaring Sky-High

Passive

> During [Xuanjiao Manifest], grants DMG Boost to self and Electro allies.

### Thunder Roars

Passive

> Yuming gains 6 [Reverse Scales] when using [Grimscales].

### Gallop Northwestward

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases Morale for self and Electro allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | While in [Xuanjiao Manifest], each [Precipitous Thunderfall] grants 1 extra [Reverse Scale]. Using [Starstorm Descent] also increases Weapon Attack Range by 0.6 and Skill Range by 30% for self and allies, lasting 8s. |
| Intron 2 | [Thunderous Onslaught] deals 160% of its base damage. |
| Intron 3 | [Precipitous Thunderfall] Level +2; [Soaring Sky-High] Level +1. |
| Intron 4 | Plunging Attack deals additional Electro damage equal to 12% of Yuming's Skill Intensity, with a maximum of 36%. |
| Intron 5 | [Grimscales] Level +2; [Soaring Sky-High] Level +1. |
| Intron 6 | During [Xuanjiao Manifest], increases PEN stats by 25%. After triggering [Thunderous Onslaught] 6 times, deals an additional instance of [Thunderous Onslaught] damage at 130% of its original multiplier to all targets affected. Can trigger once every 6s. |
| Intron 7 | Using [Starstorm Descent] grants Yuming and allies stacks of [Xuanjiao's Blessing] equal to the number of Electro characters in the team, lasting 10s, up to 3 stacks. Each application resets the stack count.<br>Each stack of [Xuanjiao's Blessing] grants +30% Morale and +12.5% Electro DMG Dealt.<br>At 2 or more stacks, grants +20% PEN stats.<br>At 3 stacks, Xuanjiao absorbs HP damage taken by allied characters other than [Yuming]. |

## Ascension

Ascension material sets 1 through 6 correspond to expedition trait stages 0 through 5, respectively.

| Set | Materials |
| --- | --- |
| 1 | Coin ×5200, Chain ×10, Lightning Rod ×5 |
| 2 | Coin ×10400, Vehicle Armour ×5, Stormfall Jade ×7 |
| 3 | Coin ×16300, Vehicle Armour ×10, Stormfall Jade ×15 |
| 4 | Coin ×34700, Vehicle Armour ×20, Golden Wool ×6 |
| 5 | Coin ×81600, Vehicle Armour ×40, Golden Wool ×12 |
| 6 | Coin ×243000, Vehicle Armour ×80, Golden Wool ×25 |
| Total | Coin ×391200, Chain ×10, Lightning Rod ×5, Vehicle Armour ×155, Stormfall Jade ×22, Golden Wool ×43 |
