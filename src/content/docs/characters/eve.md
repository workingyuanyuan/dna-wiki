---
title: "Eve"
description: "Eve is a Hydro character using the Polearm and Dual Pistols, added in version 1.5."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Eve is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop. The version notice names the character \"Ada\" in quotes; the client names her Eve."
lastVerified: 2026-12-20
effectiveDate: "2026-07-28"
aliases:
  - "伊薇"
  - "イブ"
  - "이브"
  - "Ada"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-ada.webp
sources:
  - title: "Duet Night Abyss – July 28, 2026 [Paradise Prelude] Version Update Notes"
    url: https://store.steampowered.com/news/app/3950020/view/1839041357036785
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
  - title: "Client data, weapons (weapon.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/weapon.data.ts
---

![Eve](/art/characters/eve.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Hydro |
| Weapon proficiency | Polearm, Dual Pistols |
| Roles | DPS |
| Combat tags | Summon, Skill DMG Dealt |
| Faction | No Affiliation |
| Associated weapon | [The Best Day](/weapons/the-best-day/) |
| Title | The Lone Bunny of Paradise |
| Birthplace | The Hyperborean Empire |
| Birthday | September 6 |
| Voice actor (Chinese) | 张小豆 |
| Voice actor (Japanese) | 雨宮天 |
| Voice actor (English) | Rhiannon Moushall |
| Voice actor (Korean) | 김이안 |
| Version added | 1.5 (2026-07-28) |
| How obtained | Free with “Secret Letter: Eve” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Eve: Profile](/profiles/eve/) |

## Expedition traits

| Ascension stage at unlock (0 = initial) | Trait | Trait level |
| --- | --- | --- |
| 0 | Impression: Morality | 1 |
| 2 | Fortune Favour | 1 |
| 4 | Fortune Favour | 2 |

## Skill upgrade materials

Each upgrade cost applies separately to **Paradise Blueprint**, **Let the Celebration Begin!** and **Hello, World**.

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

### Paradise Blueprint

Summon

> Summons 1 [Summon: The Chariot].
>
> Hold to enter [White Bunnies' Paradise]. In this mode, highlighted objects in the environment can be copied, moved, and placed. Hold again to exit [White Bunnies' Paradise].

| Skill parameter | Values in data order | Affected by | Toughness Damage |
| --- | --- | --- | --- |
| Sanity Cost | 50 | Skill Efficiency |  |
| [Summon: The Chariot] Skill DMG |  | Skill Intensity | 5 |
| [Summon: The Chariot] Damage Radius | 3m | Skill Range |  |
| [Summon: The Chariot] Duration | 20s | Skill Duration |  |
| [Summon: The Emperor] Skill DMG |  | Skill Intensity | 15 |
| [Summon: The Emperor] Damage Radius | 3m | Skill Range |  |
| [Summon: The Emperor] Duration | 25s | Skill Duration |  |

**Summon: The Chariot**

> Inherits 100% of the summoner's stats. Every 3s, deals Hydro Damage to nearby enemies. Up to 8 can exist at once.
>
> When 4 [Summon: The Chariot] are present and [Summon: The Emperor] has not reached its limit, 4 of them are destroyed, triggering [White Bunnies' Sparkling Magic].

**White Bunnies' Sparkling Magic**

> When triggered by [Summon: The Chariot], summons 1 [Summon: The Emperor].
>
> When triggered by [Summon: The Emperor], summons 1 [Summon: Judgement].

**Summon: The Emperor**

> Inherits 100% of the summoner's stats. Every 3s, fires a water projectile at a random nearby enemy, dealing Hydro AoE DMG on hit. Up to 2 can exist at once.

**Sub-skills** · Summon: The Chariot, White Bunnies' Sparkling Magic

### Let the Celebration Begin!

Summon

> Commands [Summon: The World] to begin [White Bunnies' Celebration]. [White Bunnies' Celebration] continuously consumes Sanity while active, and ends when Sanity reaches 0 or when this skill is used again.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 20 | Skill Efficiency |  |  |
| Sanity Cost per second | 30 | Skill Efficiency, Skill Duration |  |  |
| [Summon: Judgement] Skill DMG |  | Skill Intensity | 120 | 50 |
| [White Bunnies' Celebration] Radius | 15m | Skill Range |  |  |

**White Bunnies' Celebration**

> Whenever the summoner or [Summon: The World] summons 1 [Summon: The Chariot], [Rally] triggers within [White Bunnies' Celebration]'s range.
>
> When 2 [Summon: The Emperor] are present and [Summon: Judgement] has not reached its limit, both [Summon: The Emperor] are destroyed, triggering [White Bunnies' Sparkling Magic] with [Summon: The World].

**Rally**

> Summons 1 [Summon: The Chariot] within [White Bunnies' Celebration]'s range. This effect cannot be triggered by summons created by [Rally].

**Summon: Judgement**

> Inherits 100% of the summoner's stats. Every 3s, casts [Parade], dealing Hydro Damage to enemies within [White Bunnies' Celebration]'s range.
>
> When [White Bunnies' Celebration] ends, [Summon: Judgement] breaks apart and reverts to [Summon: The World].

**Sub-skills** · White Bunnies' Celebration

### Hello, World

Passive

> Summons [Summon: The World] to fight for the rest of the battle.

**Summon: The World**

> Inherits 100% of the summoner's stats and uses the summoner's Ranged Weapon: Dual Pistols.
>
> When an ally summons a unit, [Summon: The World] has a chance to perform [Yesterday Once More]. This effect can trigger up to 4 times per second.

**Yesterday Once More**

> Summons 1 [Summon: The Chariot] and restores 50 Ammo to [Summon: The World]. This effect cannot be triggered by summons created by [Yesterday Once More], [Rally], or [White Bunnies' Sparkling Magic].

### Until Next Time~

Passive

> When this character or an ally summons a unit, there is a chance to restore Sanity based on Skill Efficiency.
>
> When [Summon: The Chariot] is destroyed, it deals 1 instance of Hydro AoE DMG to a random enemy within range.

| Skill parameter | Values in data order | Affected by | Toughness Damage |
| --- | --- | --- | --- |
| Natural Sanity Recovery Rate | 2 |  |  |
| DMG |  | Skill Intensity | 100 |
| DMG Radius | 3m | Skill Range |  |

### Seven-Day Spread

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases ATK for self and Hydro allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | When [Summon: Judgement] casts [Parade], there is a chance to create 1 [Summon: The Chariot]. Chance: Skill Efficiency × 60%. |
| Intron 2 | While [Summon: The Emperor] is active, it can consume 1 [Summon: The Chariot] to reset its duration. Water projectiles fired by [Summon: The Emperor] are affected by the summoner's Ranged Weapon Multishot. |
| Intron 3 | [Paradise Blueprint] Level +2, [Hello, World!] Level +1. |
| Intron 4 | When this character's summons have more than 100% ATK Speed, the excess is converted into Skill DMG Multiplier at a 100% ratio.<br>While [Summon: Judgment] is active, this character's summons gain 30% ATK Speed and 25 Auto-Pickup Range. |
| Intron 5 | [Let the Celebration Begin!] Level +2, [Hello, World!] Level +1. |
| Intron 6 | While [Summon: Judgement] is active, Eve and her summons gain +40% PEN stats.<br>When [Summon: The Chariot] is destroyed, [Summon: Judgement] has a 50% chance to immediately cast [Parade] once. This effect can trigger once every 2.5s. |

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
