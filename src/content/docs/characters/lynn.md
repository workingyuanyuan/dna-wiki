---
title: "Lynn"
description: "Lynn is a Pyro character using the Greatsword and Dual Pistols, added in version 1.0."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Lynn is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2025-10-28"
aliases:
  - "琳恩"
  - "リーン"
  - "린"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-le.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![Lynn](/art/characters/lynn.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Pyro |
| Weapon proficiency | Greatsword, Dual Pistols |
| Roles | DPS |
| Combat tags | Consonance Weapon, Weapon DMG |
| Faction | The Hyperborean Empire |
| Affiliation | The 13th Legion |
| Title | Restless Siege |
| Birthplace | The Hyperborean Empire |
| Birthday | April 17 |
| Voice actor (Chinese) | 常蓉珊 |
| Voice actor (Japanese) | 佐藤利奈 |
| Voice actor (English) | Jess Nesling |
| Voice actor (Korean) | 소연 |
| Version added | 1.0 (2025-10-28) |
| How obtained | Free with “Secret Letter: Lynn” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Lynn: Profile](/profiles/lynn/) |

## Expedition traits

| Ascension stage at unlock (0 = initial) | Trait | Trait level |
| --- | --- | --- |
| 0 | Impression: Chaos | 1 |
| 2 | Rapt Attention | 1 |
| 4 | Adventurer | 1 |

## Consonance weapon

| Item | Value |
| --- | --- |
| Name | Hansel and Gretel |
| Weapon type | Dual Pistols (Ranged Consonance Weapon) |
| Damage type | Spike |
| Weapon CRIT Chance | 12% |
| CRIT Damage | 150% |
| Weapon Trigger Probability | 50% |

## Skill upgrade materials

Each upgrade cost applies separately to **Deadly Blossom**, **Gunpowder Revelry** and **Tactical Rapid Fire**.

| Upgrade order | Materials per skill |
| --- | --- |
| 1 | Coin ×1400, Damaged Sal Volatile ×3, Fuel Reagent ×1 |
| 2 | Coin ×2600, Damaged Sal Volatile ×6, Fuel Reagent ×2 |
| 3 | Coin ×3200, Damaged Sal Volatile ×9, Fuel Reagent ×3, Luno Memento ×4 |
| 4 | Coin ×7300, Damaged Sal Volatile ×15, Fuel Reagent ×5, Luno Memento ×6 |
| 5 | Coin ×9000, Damaged Sal Volatile ×30, Fuel Reagent ×10, Luno Memento ×8 |
| 6 | Coin ×30000, Luno Memento ×10, Sacred Candle ×6, Ring of Severed Fear ×1 |
| 7 | Coin ×47000, Luno Memento ×10, Sacred Candle ×8, Ring of Severed Fear ×1 |
| 8 | Coin ×90000, Serum Syringe ×1, Ring of Severed Fear ×2, Twilight Tread ×1 |
| 9 | Coin ×170000, Serum Syringe ×2, Ring of Severed Fear ×2, Twilight Tread ×1 |
| Total per skill | Coin ×360500, Damaged Sal Volatile ×63, Fuel Reagent ×21, Luno Memento ×38, Sacred Candle ×14, Ring of Severed Fear ×6, Serum Syringe ×3, Twilight Tread ×2 |

## Skills

### Deadly Blossom

Damage skill

> Deals Pyro Damage to enemies in front and inflicts [Laceration].

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 12 | Skill Efficiency |  |  |
| DMG |  | Skill Intensity | 15 | 95 |
| DMG Radius | 20m | Skill Range |  |  |
| [Laceration] DMG | 8s |  | 15 | 95 |
| [Laceration] DMG |  | Skill Intensity |  |  |
| [Lacerated Wound] Count Cap | 10 |  |  |  |

**Laceration**

> When under the influence of [Laceration], every time the enemy takes ranged weapon damage from [Lynn], the [Lacerated Wound] count is increased by 1.
>
> When the [Laceration] duration ends, deals Pyro Damage equivalent to [Lacerated Wound] count × [Laceration] DMG to the enemy once.

**Sub-skills** · Laceration

### Gunpowder Revelry

Buff skill

> Switches the ranged weapon to [Hansel and Gretel]. In this state, Lynn can shoot and use skills, but can only move using [Deadly Blossom].
>
> Shooting deals damage to all enemies in front, during which Lynn gains 1 stack that increases Lynn's ATK Speed every 0.2s, up to 35 stacks.
>
> Using [Hansel and Gretel] continuously consumes Sanity, during which Lynn is immune to Hitstun when taking damage. When Sanity drops to 0 or the skill is used again, sheathes [Hansel and Gretel].

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 10 | Skill Efficiency |  |  |
| Sanity Cost per second | 20 | Skill Efficiency, Skill Duration |  |  |
| Shooting DMG |  | Skill Intensity | 1 | 17 |
| Max Firing Range | 50m | Skill Range |  |  |

### Tactical Rapid Fire

Passive

> When not shooting, Lynn gains 1 stack of [Preload] per second, up to 6 stacks.
>
> When shooting, consumes all stacks of [Preload] to gain [Suppressing Fire] for a period of time.
>
> [Suppressing Fire]: Increases the damage based on the number of the consumed [Preload] stacks.
>
> Cannot gain [Preload] stack during [Suppressing Fire].

| Skill parameter | Values in data order | Affected by |
| --- | --- | --- |
| [Suppressing Fire] Duration | 6s | Skill Duration |

### The Unforgivable

Passive

> Immediately removes [Laceration] and deals damage once the [Lacerated Wound] count reaches its maximum.

### Hellforge

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases ATK for self and Pyro allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | Grants 6 stacks of [Preload] when battle starts, and increases Morale by 35% for 60s. |
| Intron 2 | During [Gunpowder Revelry], reduces Damage Taken by 30%, and decreases the interval of gaining the ATK Speed boost to 0.06s. |
| Intron 3 | [Deadly Blossom] Level +2; [Tactical Rapid Fire] Level +1. |
| Intron 4 | Increases damage dealt to targets with a HP percentage lower than 50% by 70%. |
| Intron 5 | [Gunpowder Revelry] Level +2; [Tactical Rapid Fire] Level +1. |
| Intron 6 | During [Gunpowder Revelry], when triggering Bonus Effect using [Hansel and Gretel], inflicts [Laceration] on the target(s) for 8s. |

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
