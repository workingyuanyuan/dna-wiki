---
title: "Rebecca"
description: "Rebecca is a Hydro character using the Polearm and Grenade Launcher, added in version 1.0."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Rebecca is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2025-10-28"
aliases:
  - "麗蓓卡"
  - "丽蓓卡"
  - "レベッカ"
  - "레베카"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-lbk.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![Rebecca](/art/characters/rebecca.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Hydro |
| Weapon proficiency | Polearm, Grenade Launcher |
| Roles | DPS |
| Combat tags | Summon, Skill DMG Dealt |
| Faction | Republic of Luca |
| Title | Aurelia Affinity |
| Birthplace | Republic of Luca |
| Birthday | March 20 |
| Voice actor (Chinese) | 朔小兔 |
| Voice actor (Japanese) | 悠木碧 |
| Voice actor (English) | Montserrat Lombard |
| Voice actor (Korean) | 조경이 |
| Version added | 1.0 (2025-10-28) |
| How obtained | Free with “Secret Letter: Rebecca” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Rebecca: Profile](/profiles/rebecca/) |

## Expedition traits

| Ascension stage at unlock (0 = initial) | Trait | Trait level |
| --- | --- | --- |
| 0 | Piscator | 1 |
| 2 | Impression: Empathy | 1 |
| 4 | Impression: Empathy | 2 |

## Skill upgrade materials

Each upgrade cost applies separately to **Aurelian Caress**, **Lada Lovedew** and **Truelove Trial**.

| Upgrade order | Materials per skill |
| --- | --- |
| 1 | Coin ×1400, Stone Powder ×3, Insulation Coating ×1 |
| 2 | Coin ×2600, Stone Powder ×6, Insulation Coating ×2 |
| 3 | Coin ×3200, Stone Powder ×9, Insulation Coating ×3, Luno Memento ×4 |
| 4 | Coin ×7300, Stone Powder ×15, Insulation Coating ×5, Luno Memento ×6 |
| 5 | Coin ×9000, Stone Powder ×30, Insulation Coating ×10, Luno Memento ×8 |
| 6 | Coin ×30000, Luno Memento ×10, Filthoid Tentacle ×6, Ring of Escaped Entropy ×1 |
| 7 | Coin ×47000, Luno Memento ×10, Filthoid Tentacle ×8, Ring of Escaped Entropy ×1 |
| 8 | Coin ×90000, Filthoid Polymer ×1, Ring of Escaped Entropy ×2, Twilight Tread ×1 |
| 9 | Coin ×170000, Filthoid Polymer ×2, Ring of Escaped Entropy ×2, Twilight Tread ×1 |
| Total per skill | Coin ×360500, Stone Powder ×63, Insulation Coating ×21, Luno Memento ×38, Filthoid Tentacle ×14, Ring of Escaped Entropy ×6, Filthoid Polymer ×3, Twilight Tread ×2 |

## Skills

### Aurelian Caress

Summon

> Summons 1 [Aurelia Aurita]. A maximum of 3 can exist at the same time.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 35 | Skill Efficiency |  |  |
| Summon Duration | 14s | Skill Duration |  |  |
| Summon DMG |  | Skill Intensity | 15 | 18 |
| Summon DMG Radius | 10m | Skill Range |  |  |

**Summon: Aurelia Aurita**

> Inherits 100% of Rebecca's stats, continuously dealing Hydro Damage to nearby enemies.

**Sub-skills** · Summon: Aurelia Aurita

### Lada Lovedew

Damage skill

> Deals Hydro Damage to nearby enemies; the damage is increased based on the number of [Poison of Love] stacks inflicted on the enemies.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 75 | Skill Efficiency |  |  |
| DMG |  | Skill Intensity | 100 | 233 |
| DMG Boost<br>per stack of [Poison of Love] |  | Skill Intensity |  |  |
| DMG Radius | 20m | Skill Range |  |  |

### Truelove Trial

Passive

> When dealing damage with a melee weapon or [Aurelia Aurita]'s attack, inflicts 1 stack of [Poison of Love] on the target, up to 6 stacks.

| Skill parameter | Values in data order | Affected by |
| --- | --- | --- |
| [Poison of Love] Duration | 6s | Skill Duration |
| [Poison of Love] DMG |  | Skill Intensity |
| [Poison of Love] Transfer Radius | 10m | Skill Range |

**Poison of Love**

> Deals Hydro Damage once every 2s.
>
> When defeated, enemies inflicted with [Poison of Love] transfer their [Poison of Love] to nearby enemies based on the current stack count and remaining duration.

### Lovesick Synergy

Passive

> When dealing damage with a Normal Attack using a melee weapon, there's a chance to have [Poison of Love] inflicted on the target to deal additional damage once.
>
> Dealing damage with [Lada Lovedew] will always trigger this effect.

### Seven-Day Spread

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases ATK for self and Hydro allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | When triggering Bonus Effect, inflicts 1 additional stack of [Poison of Love] on the target. |
| Intron 2 | Increases the maximum number of [Aurelia Aurita] allowed on the field to 5 and the stack cap of [Poison of Love] to 8. |
| Intron 3 | [Aurelian Caress] Level +2; [Truelove Trial] Level +1. |
| Intron 4 | Takes 30% less damage from targets inflicted with [Poison of Love]. |
| Intron 5 | [Lada Lovedew] Level +2; [Truelove Trial] Level +1. |
| Intron 6 | When defeating a target inflicted with [Poison of Love], Rebecca gains 1 stack that increases Attack by 3% for 15s, up to 50 stacks. The remaining time of the effect is refreshed with each new stack gained. |
| Intron 7 | When [Summon: Aurelia Aurita] attacks, there is a chance to immediately apply 8 stacks of [Poison of Love]. This chance is equal to 100% of Rebecca's Melee Weapon CRIT Chance.<br>When [Summon: Aurelia Aurita] attacks, there is a 30% chance to trigger [Poison of Love] damage on the target an additional time.<br>For each [Summon: Aurelia Aurita] on the field, damage dealt by Rebecca and [Summon: Aurelia Aurita] is increased by 12%. |

## Ascension

Ascension material sets 1 through 6 correspond to expedition trait stages 0 through 5, respectively.

| Set | Materials |
| --- | --- |
| 1 | Coin ×5200, Stone Powder ×10, Azure Pearl ×5 |
| 2 | Coin ×10400, Insulation Coating ×5, Humectant ×7 |
| 3 | Coin ×16300, Insulation Coating ×10, Humectant ×15 |
| 4 | Coin ×34700, Insulation Coating ×20, Water Purifier ×6 |
| 5 | Coin ×81600, Insulation Coating ×40, Water Purifier ×12 |
| 6 | Coin ×243000, Insulation Coating ×80, Water Purifier ×25 |
| Total | Coin ×391200, Stone Powder ×10, Azure Pearl ×5, Insulation Coating ×155, Humectant ×22, Water Purifier ×43 |
