---
title: "Yale and Oliver"
description: "Yale and Oliver is a Pyro character using the Sword and Shotgun, added in version 1.0."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Yale and Oliver is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2025-10-28"
aliases:
  - "耶爾與奧利弗"
  - "耶尔与奥利弗"
  - "イェールとオリバー"
  - "예일과 올리버"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-yeyalf.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![Yale and Oliver](/art/characters/yale-and-oliver.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Pyro |
| Weapon proficiency | Sword, Shotgun |
| Roles | DPS |
| Combat tags | Skill DMG Dealt |
| Faction | No Affiliation |
| Title | Krackle × Kaboom |
| Birthplace | The Hyperborean Empire |
| Birthday | December 21 |
| Voice actor (Chinese) | 弭洋 |
| Voice actor (Japanese) | 田村睦心 |
| Voice actor (English) | Claire Morgan |
| Voice actor (Korean) | 이은조 |
| Version added | 1.0 (2025-10-28) |
| How obtained | Free with “Secret Letter: Yale” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Yale and Oliver: Profile](/profiles/yale-and-oliver/) |

## Expedition traits

| Ascension stage at unlock (0 = initial) | Trait | Trait level |
| --- | --- | --- |
| 0 | Tamer | 1 |
| 2 | Impression: Wisdom | 1 |
| 4 | Astute Mind | 1 |

## Skill upgrade materials

Each upgrade cost applies separately to **Tot Popper**, **Nightmare's Grasp** and **The Rules of Bomb**.

| Upgrade order | Materials per skill |
| --- | --- |
| 1 | Coin ×1120, Damaged Sal Volatile ×3, Fuel Reagent ×1 |
| 2 | Coin ×2080, Damaged Sal Volatile ×6, Fuel Reagent ×2 |
| 3 | Coin ×2560, Damaged Sal Volatile ×9, Fuel Reagent ×3, Luno Memento ×4 |
| 4 | Coin ×5840, Damaged Sal Volatile ×15, Fuel Reagent ×5, Luno Memento ×6 |
| 5 | Coin ×7200, Damaged Sal Volatile ×30, Fuel Reagent ×10, Luno Memento ×8 |
| 6 | Coin ×24000, Luno Memento ×10, Sacred Candle ×6, Ring of Chronal Reversion ×1 |
| 7 | Coin ×37600, Luno Memento ×10, Sacred Candle ×8, Ring of Chronal Reversion ×1 |
| 8 | Coin ×72000, Serum Syringe ×1, Ring of Chronal Reversion ×2, Twilight Tread ×1 |
| 9 | Coin ×136000, Serum Syringe ×2, Ring of Chronal Reversion ×2, Twilight Tread ×1 |
| Total per skill | Coin ×288400, Damaged Sal Volatile ×63, Fuel Reagent ×21, Luno Memento ×38, Sacred Candle ×14, Ring of Chronal Reversion ×6, Serum Syringe ×3, Twilight Tread ×2 |

## Skills

### Tot Popper

Damage skill

> Drops a bomb named [Tot Popper], assuming the form of either [Tot Popper: Yale's Make] or [Tot Popper: Oliver's Make]. Upon landing, the bomb explodes after 2s, dealing Pyro Damage to enemies within a cross-shaped area and detonating any other [Tot Poppers] within range. A maximum of 10 [Tot Poppers] can exist at the same time.

| Skill parameter | Values in data order | Affected by | Toughness Damage |
| --- | --- | --- | --- |
| Sanity Cost | 15 | Skill Efficiency |  |
| [Tot Popper: Yale's Make] DMG |  | Skill Intensity | 120 |
| [Tot Popper: Oliver's Make] DMG |  | Skill Intensity | 20 |
| Cross-Shaped Area Length | 15m | Skill Range |  |
| Cross-Shaped Area Width | 4m | Skill Range |  |

**Tot Popper: Yale's Make**

> When dealing damage, causes greater Stance reduction to the target(s). The greater the difference between Yale and Oliver's Skill Range and the Skill Intensity, the higher the chance of deploying [Tot Popper: Yale's Make]. If the difference is no less than 50%, it's guaranteed to be a [Tot Popper: Yale's Make].

**Tot Popper: Oliver's Make**

> Deals higher damage. The greater the difference between Yale and Oliver's Skill Intensity and the Skill Range provided by equipped Demon Wedges, the higher the chance of deploying [Tot Popper: Oliver's Make]. If the difference is no less than 50%, it's guaranteed to be a [Tot Popper: Oliver's Make].

**Sub-skills** · Tot Popper: Yale's Make

### Nightmare's Grasp

Damage skill

> Generates [Nightmare Lab] around Yale and Oliver. Using the skill again can close [Nightmare Lab] in advance.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 30 | Skill Efficiency |  |  |
| [Nightmare Lab]Duration | 15s | Skill Duration |  |  |
| [Nightmare Lab]Radius | 20m |  |  |  |
| [Nightmare Lab]Explosion DMG |  | Skill Intensity | 25 | 70 |
| [Nightmare Lab]Bonus Damage Multiplier per [Tot Popper] Detonated |  | Skill Intensity |  |  |
| [Nightmare Lab]Sanity Recovery per [Tot Popper] Detonated | 2 |  |  |  |

**Nightmare Lab**

> When in the area of [Nightmare Lab]:
>
> The Movement Speed of enemies within range is decreased.
>
> The detonation timers of [Tot Poppers] on the ground are paused, and they won't be detonated by other [Tot Poppers].
>
> When [Nightmare Lab] closes:
>
> Detonates all [Tot Poppers] within range and the lab explodes to deal Pyro Damage to the enemies within range. For each [Tot Popper] detonated, increases the explosion damage of [Nightmare Lab] and restores Sanity for Yale and Oliver.

**Sub-skills** · Nightmare Lab

### The Rules of Bomb

Passive

> When a [Tot Popper] is deployed, if it's no less than 2 metres above the ground, it deals Pyro Damage to nearby enemies upon landing.

| Skill parameter | Values in data order | Affected by |
| --- | --- | --- |
| [Tot Popper] Landing DMG |  | Skill Intensity |
| [Tot Popper] Landing Radius | 6m | Skill Range |

### Bombing Memories

Passive

> Each time a [Tot Popper] is deployed, Yale and Oliver gains 1 stack of [Bombing Frenzy], up to 3 stacks.
>
> [Bombing Frenzy]: Increases Skill Efficiency.

| Skill parameter | Values in data order | Affected by |
| --- | --- | --- |
| [Bombing Frenzy] Duration | 5s | Skill Duration |

### Aetherflame

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases ATK for self and Pyro allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | If a [Tot Popper] is detonated by a different type of [Tot Popper], restores 1 point of Sanity for Yale and Oliver; if detonated by the same type, restores 2. |
| Intron 2 | The Movement Speed decrease effect inflicted on enemies in [Nightmare Lab] is increased to 60%. |
| Intron 3 | [Tot Popper] Level +2; [The Rules of Bomb] Level +1. |
| Intron 4 | When deploying a [Tot Popper] in [Nightmare Lab], there's a 45% chance to deploy 1 additional [Tot Popper]. |
| Intron 5 | [Nightmare's Grasp] Level +2; [The Rules of Bomb] Level +1. |
| Intron 6 | When Yale and Oliver is applied with [Bombing Frenzy], each deployed [Tot Popper] combines the features of both types, dealing higher damage and posing greater Stance reduction. |

## Ascension

Ascension material sets 1 through 6 correspond to expedition trait stages 0 through 5, respectively.

| Set | Materials |
| --- | --- |
| 1 | Coin ×4160, Damaged Sal Volatile ×10, Flame Lizard Scale ×5 |
| 2 | Coin ×8320, Fuel Reagent ×5, Everbright Flame ×7 |
| 3 | Coin ×13040, Fuel Reagent ×10, Everbright Flame ×15 |
| 4 | Coin ×27760, Fuel Reagent ×20, Fire-Tempered Shackles ×6 |
| 5 | Coin ×65280, Fuel Reagent ×40, Fire-Tempered Shackles ×12 |
| 6 | Coin ×194400, Fuel Reagent ×80, Fire-Tempered Shackles ×25 |
| Total | Coin ×312960, Damaged Sal Volatile ×10, Flame Lizard Scale ×5, Fuel Reagent ×155, Everbright Flame ×22, Fire-Tempered Shackles ×43 |
