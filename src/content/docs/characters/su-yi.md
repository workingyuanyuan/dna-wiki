---
title: "Su Yi"
description: "Su Yi is a Lumino character using the Polearm and Shotgun, added in version 1.3."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Su Yi is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2026-04-07"
aliases:
  - "蘇乙"
  - "苏乙"
  - "スーイー"
  - "소을"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-sy.webp
sources:
  - title: "New Version [The Firmament Unbound] Now Available"
    url: https://store.steampowered.com/news/app/3950020/view/1828894815565955
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
  - title: "Client data, weapons (weapon.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/weapon.data.ts
---

![Su Yi](/art/characters/su-yi.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Lumino |
| Weapon proficiency | Polearm, Shotgun |
| Roles | DPS |
| Combat tags | Skill DMG Dealt |
| Faction | Huaxu |
| Affiliation | Outer Peaks – Drifter |
| Associated weapon | [Fledgling's Gleam](/weapons/fledglings-gleam/) |
| Title | Plumes of Gilded Dawn |
| Birthplace | Huaxu |
| Birthday | September 9 |
| Voice actor (Chinese) | 江月 |
| Voice actor (Japanese) | 竹達 彩奈 |
| Voice actor (English) | Elizabeth Chu |
| Voice actor (Korean) | 정유정 |
| Version added | 1.3, Part I (2026-04-07) |
| How obtained | Free with “Secret Letter: Su Yi” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Su Yi: Profile](/profiles/su-yi/) |

## Expedition traits

| Ascension stage at unlock (0 = initial) | Trait | Trait level |
| --- | --- | --- |
| 0 | Impression: Wisdom | 1 |
| 2 | Adventurer | 1 |
| 4 | Rapt Attention | 1 |

## Skill upgrade materials

Each upgrade cost applies separately to **Sunward**, **Starfall Mode** and **Poised to Strike**.

| Upgrade order | Materials per skill |
| --- | --- |
| 1 | Coin ×1400, Filthoid Clot ×3, Statue Debris ×1 |
| 2 | Coin ×2600, Filthoid Clot ×6, Statue Debris ×2 |
| 3 | Coin ×3200, Filthoid Clot ×9, Statue Debris ×3, Luno Memento ×4 |
| 4 | Coin ×7300, Filthoid Clot ×15, Statue Debris ×5, Luno Memento ×6 |
| 5 | Coin ×9000, Filthoid Clot ×30, Statue Debris ×10, Luno Memento ×8 |
| 6 | Coin ×30000, Luno Memento ×10, Filthoid Tentacle ×6, Ring of Severed Fear ×1 |
| 7 | Coin ×47000, Luno Memento ×10, Filthoid Tentacle ×8, Ring of Severed Fear ×1 |
| 8 | Coin ×90000, Filthoid Polymer ×1, Ring of Severed Fear ×2, Twilight Tread ×1 |
| 9 | Coin ×170000, Filthoid Polymer ×2, Ring of Severed Fear ×2, Twilight Tread ×1 |
| Total per skill | Coin ×360500, Filthoid Clot ×63, Statue Debris ×21, Luno Memento ×38, Filthoid Tentacle ×14, Ring of Severed Fear ×6, Filthoid Polymer ×3, Twilight Tread ×2 |

## Skills

### Sunward

Buff skill

> Enters [Sunward], gaining high-speed flight and dealing Lumino DMG to enemies along the path. This state continuously drains [Artificer Energy] and ends when [Artificer Energy] reaches 0 or when the skill is recast.
>
> Hold the jump button to enter [Heavenbound], enabling vertical flight. This state continuously drains [Artificer Energy] and ends when [Artificer Energy] reaches 0 or when the jump button is released.
>
> [Artificer Energy] regenerates continuously while neither [Sunward] nor [Heavenbound] is active.

| Skill parameter | Values in data order | Affected by | Toughness Damage |
| --- | --- | --- | --- |
| [Artificer Energy] consumed during [Sunward] | 1/0.2s |  |  |
| [Artificer Energy] consumed during [Heavenbound] | 1/0.2s |  |  |
| [Artificer Energy] Recovery | 2/0.2s |  |  |
| DMG |  | Skill Intensity | 50 |

### Starfall Mode

Buff skill

> Activates [Starfall Mode] by consuming all Sanity with Fengshi Type Ⅲ. Gain 1 stack of [Soar] for every 30 Sanity consumed, up to 10 stacks. Gain [Artificer Powder] based on the maximum ammo capacity of the equipped ranged weapon, up to 300 rounds.
>
> While in [Starfall Mode], weapons become unavailable, and Su Yi becomes immune to Hitstun. Recasting the skill deactivates [Starfall Mode].
>
> While in this mode, melee attacks are replaced with [Sword Aflash], and ranged attacks are replaced with [Stars Ashower].

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| [Artificer Powder] Amount | Ranged Weapon Max Ammo×50% |  |  |  |
| [Sword Aflash] DMG |  | Skill Intensity | 100 |  |
| [Sword Aflash] Length | 25m | Skill Range |  |  |
| [Stars Ashower] DMG |  | Skill Intensity | 20 | 100 |
| [Stars Ashower] AoE | 3m | Skill Range |  |  |
| [Stars Ashower] Homing Projectile DMG |  | Skill Intensity | 20 | 100 |
| [Stars Ashower] Homing Projectile AoE | 3m | Skill Range |  |  |
| [Soar] Duration | 24 | Skill Duration |  |  |
| Minimum Sanity Cost | 30 | Skill Efficiency |  |  |

**Soar**

> Gains Morale Boost.

**Sword Aflash**

> Each attack consumes 10 [Artificer Powder] to unleash a massive blade of light, dealing Lumino DMG to enemies in its path.

**Stars Ashower**

> Each attack consumes [Artificer Powder] ×1 to fire a projectile that deals AoE Lumino DMG on hit.
>
> When equipped with Demon Wedge [Fengshi Type Ⅲ: Tracking Mode], this attack instead fires homing projectiles that seek out random enemies, dealing AoE Lumino DMG every 0.1s along their path.

**Sub-skills** · Soar

### Poised to Strike

Passive

> Each [Artificer Powder] consumed grants 1 stack of [Momentum], lasting for the rest of the battle, up to 100 stacks.
>
> All [Momentum] stacks are removed when [Starfall Mode] ends. If 50 or more stacks are removed, a [Fengshi Model] is launched forward, dealing AoE Lumino DMG on hit.

| Skill parameter | Values in data order | Affected by | Toughness Damage |
| --- | --- | --- | --- |
| Sanity Restored per stack of [Momentum] | 1 |  |  |
| DMG |  | Skill Intensity | 50 |
| DMG Radius | 20m | Skill Range |  |

**Momentum**

> Each stack removed restores Sanity and increases [Fengshi Model]'s DMG Boost.

**Sub-skills** · Momentum

### Guarded Assault

Passive

> Upon entering [Starfall Mode], gains an Ultra Shield based on the amount of Sanity consumed.

### When the Sky Ran Gold

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases ATK for self and Lumino allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | The maximum number of [Momentum] stacks is increased to 200. Each [Artificer Powder] consumed grants 2 stacks of [Momentum]. |
| Intron 2 | While [Starfall Mode] is active, [Stars Ashower] automatically triggers 4 ranged attacks every 5s and grants 8 stacks of [Momentum]. These attacks do not consume [Artificer Powder]. |
| Intron 3 | [Sunward] Level +2, [Poised to Strike] Level +1. |
| Intron 4 | When dealing Skill DMG, there is a chance to trigger Bonus Effect: Lumino based on the Trigger Probability of the equipped ranged weapon.<br>When triggered, this effect pulls targets within a radius of 10m towards the centre of the affected area. This effect can trigger at most once per second. |
| Intron 5 | [Starfall Mode] Level +2, [Poised to Strike] Level +1. |
| Intron 6 | Each stack of [Soar] additionally increases Su Yi's PEN stats by 4.5%. When a [Fengshi Model] is launched, 2 additional [Fengshi Models] are also launched, each dealing 20% of the original damage. |

## Ascension

Ascension material sets 1 through 6 correspond to expedition trait stages 0 through 5, respectively.

| Set | Materials |
| --- | --- |
| 1 | Coin ×5200, Filthoid Clot ×10, Lense of Enlightenment ×5 |
| 2 | Coin ×10400, Statue Debris ×5, Golden Floriated Diadem ×7 |
| 3 | Coin ×16300, Statue Debris ×10, Golden Floriated Diadem ×15 |
| 4 | Coin ×34700, Statue Debris ×20, Copy of Elysian Hymnal ×6 |
| 5 | Coin ×81600, Statue Debris ×40, Copy of Elysian Hymnal ×12 |
| 6 | Coin ×243000, Statue Debris ×80, Copy of Elysian Hymnal ×25 |
| Total | Coin ×391200, Filthoid Clot ×10, Lense of Enlightenment ×5, Statue Debris ×155, Golden Floriated Diadem ×22, Copy of Elysian Hymnal ×43 |
