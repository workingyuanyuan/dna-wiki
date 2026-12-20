---
title: "Hilda"
description: "Hilda is a Pyro character using the Dual Blades and Grenade Launcher, added in version 1.4."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Hilda is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
aliases:
  - "希爾妲"
  - "希尔妲"
  - "ヒルダ"
  - "힐다"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-hilda.webp
sources:
  - title: "New Version [Silver Torrent, Rising Star] Now Available"
    url: https://store.steampowered.com/news/app/3950020/view/1833968530898688
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
  - title: "Duet Night Abyss – July 28, 2026 [Paradise Prelude] Version Update Notes"
    url: https://store.steampowered.com/news/app/3950020/view/1839041357036785
  - title: "Client data, weapons (weapon.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/weapon.data.ts
---

![Hilda](/art/characters/hilda.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Pyro |
| Weapon proficiency | Dual Blades, Grenade Launcher |
| Roles | DPS |
| Combat tags | Skill DMG Dealt, Weapon DMG |
| Faction | The Hyperborean Empire |
| Associated weapon | [Firearm Feast](/weapons/firearm-feast/) |
| Title | Protective Elegance |
| Birthplace | The Hyperborean Empire |
| Birthday | July 20 |
| Voice actor (Chinese) | 蔡娜 |
| Voice actor (Japanese) | 戸松遥 |
| Voice actor (English) | Anna Burnett |
| Voice actor (Korean) | 성예원 |
| Version added | 1.4, Part II |
| How obtained | Free with “Secret Letter: Hilda” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Hilda: Profile](/profiles/hilda/) |

## Expedition traits

| Ascension stage at unlock (0 = initial) | Trait | Trait level |
| --- | --- | --- |
| 0 | Tamer | 1 |
| 2 | Impression: Wisdom | 1 |
| 4 | Fortune Favour | 1 |

## Skill upgrade materials

Each upgrade cost applies separately to **Pyrolytic Cleaning**, **Wholehearted Service** and **Automatic Sanitizing**.

| Upgrade order | Materials per skill |
| --- | --- |
| 1 | Coin ×1400, Damaged Sal Volatile ×3, Fuel Reagent ×1 |
| 2 | Coin ×2600, Damaged Sal Volatile ×6, Fuel Reagent ×2 |
| 3 | Coin ×3200, Damaged Sal Volatile ×9, Fuel Reagent ×3, Luno Memento ×4 |
| 4 | Coin ×7300, Damaged Sal Volatile ×15, Fuel Reagent ×5, Luno Memento ×6 |
| 5 | Coin ×9000, Damaged Sal Volatile ×30, Fuel Reagent ×10, Luno Memento ×8 |
| 6 | Coin ×30000, Luno Memento ×10, Sacred Candle ×6, Ring of Justice Rekindled ×1 |
| 7 | Coin ×47000, Luno Memento ×10, Sacred Candle ×8, Ring of Justice Rekindled ×1 |
| 8 | Coin ×90000, Serum Syringe ×1, Ring of Justice Rekindled ×2, Twilight Tread ×1 |
| 9 | Coin ×170000, Serum Syringe ×2, Ring of Justice Rekindled ×2, Twilight Tread ×1 |
| Total per skill | Coin ×360500, Damaged Sal Volatile ×63, Fuel Reagent ×21, Luno Memento ×38, Sacred Candle ×14, Ring of Justice Rekindled ×6, Serum Syringe ×3, Twilight Tread ×2 |

## Skills

### Pyrolytic Cleaning

Damage skill

> Commands all [Dirtexpellers] to continuously revolve around Hilda and fire [Hyperthermal Purgejets]. [Hyperthermal Purgejets] deal Pyro Damage to enemies.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 5 | Skill Efficiency |  |  |
| Sanity Cost per second | 24 | Skill Efficiency, Skill Duration |  |  |
| DMG |  | Skill Intensity | 33 | 5 |
| [Hyperthermal Purgejet] Length | 15m |  |  |  |

### Wholehearted Service

Summon

> Deals Pyro Damage to surrounding enemies and inflicts [Disarm] on them. For each target hit, summons 1 [Light Dirtexpeller] around Hilda and resets the duration timer for all [Light Dirtexpellers].
>
> Carries 2 [Heavy Dirtexpellers] around. [Heavy Dirtexpellers] and [Light Dirtexpellers] automatically target and shoot nearby enemies once every 3s, dealing Pyro Damage.
>
> A maximum of 6 [Light Dirtexpellers] can exist at the same time.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 50 | Skill Efficiency |  |  |
| DMG |  | Skill Intensity | 33 | 47 |
| DMG Radius | 20m | Skill Range |  |  |
| [Light Dirtexpeller] DMG |  | Skill Intensity | 33 | 8 |
| [Heavy Dirtexpeller] DMG |  | Skill Intensity | 33 | 8 |
| [Dirtexpeller] Targeting Radius | 15m |  |  |  |
| [Light Dirtexpeller] Duration | 12s | Skill Duration |  |  |

**Disarm**

> Permanently disables ranged weapons.

### Automatic Sanitizing

Passive

> When dodging, Hilda reloads her ranged weapon Magazine to maximum and gains [Elegant Anger].

| Skill parameter | Values in data order | Affected by |
| --- | --- | --- |
| [Elegant Anger] Duration | 6s | Skill Duration |

**Elegant Anger**

> Increases the ATK Speed of [Dirtexpeller], the Rotation Speed of [Pyrolytic Cleaning] and the ATK Speed of ranged weapons.

### Multitasking

Passive

> [Dirtexpeller] has a chance to fire 1 additional projectile. Chance: 20% + 15% × Hilda's Ranged Weapon Multishot.
>
> [Hyperthermal Purgejet] DMG increases by 20% + 15% × Hilda's Ranged Weapon Multishot, up to 100%.

### Hellforge

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases ATK for self and Pyro allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | Increases Hilda's Dodge Attempts by 4 and the effect [Elegant Anger] grants by 30%. |
| Intron 2 | Increases the length of [Hyperthermal Purgejet] by 50%.<br>When defeating an enemy, Hilda gains 18% DMG Boost for 15s, up to 5 stacks. |
| Intron 3 | [Pyrolytic Cleaning] Level +2; [Automatic Sanitizing] Level +1. |
| Intron 4 | When using [Wholehearted Service], summons 2 additional [Light Dirtexpellers], and the duration of [Light Dirtexpellers] becomes unlimited. |
| Intron 5 | [Wholehearted Service] Level +2; [Automatic Sanitizing] Level +1. |
| Intron 6 | Increases Hilda's PEN stats by 60% during [Pyrolytic Cleaning]. |

## Ascension

Ascension material sets 1 through 6 correspond to expedition trait stages 0 through 5, respectively.

| Set | Materials |
| --- | --- |
| 1 | Coin ×5200, Damaged Sal Volatile ×10, Flame Lizard Scale ×5 |
| 2 | Coin ×10400, Fuel Reagent ×5, Everbright Flame ×7 |
| 3 | Coin ×16300, Fuel Reagent ×10, Everbright Flame ×15 |
| 4 | Coin ×34700, Fuel Reagent ×20, Fire-Tempered Shackles ×6 |
| 5 | Coin ×81600, Fuel Reagent ×40, Fire-Tempered Shackles ×12 |
| 6 | Coin ×243000, Fuel Reagent ×80, Fire-Tempered Shackles ×25 |
| Total | Coin ×391200, Damaged Sal Volatile ×10, Flame Lizard Scale ×5, Fuel Reagent ×155, Everbright Flame ×22, Fire-Tempered Shackles ×43 |
