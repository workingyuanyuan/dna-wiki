---
title: "Kezhou"
description: "Kezhou is a Lumino character using all weapon types, added in version 1.1."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Kezhou is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2026-01-20"
aliases:
  - "刻舟"
  - "カシュウ"
  - "각주"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-kz.webp
sources:
  - title: "The Wind Awakening, Part Ⅰ – Update Notes"
    url: https://store.steampowered.com/news/app/3950020/view/1819386365097269
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
  - title: "Client data, weapons (weapon.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/weapon.data.ts
---

![Kezhou](/art/characters/kezhou.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Lumino |
| Weapon proficiency | All Types |
| Roles | DPS |
| Combat tags | Weapon DMG |
| Faction | Huaxu |
| Affiliation | Outer Peaks – Drifter |
| Associated weapon | [Ephemeral Lumina](/weapons/ephemeral-lumina/) |
| Title | Drift of the Sword |
| Birthplace | Huaxu |
| Birthday | November 1 |
| Voice actor (Chinese) | 李嘉祥 |
| Voice actor (Japanese) | 高橋広樹 |
| Voice actor (English) | Robin Liew Harper |
| Voice actor (Korean) | 박요한 |
| Version added | 1.1 (2026-01-20) |
| How obtained | Free with “Secret Letter: Kezhou” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Kezhou: Profile](/profiles/kezhou/) |

## Expedition traits

| Ascension stage at unlock (0 = initial) | Trait | Trait level |
| --- | --- | --- |
| 0 | Adventurer | 1 |
| 2 | Impression: Chaos | 1 |
| 4 | Rapt Attention | 1 |

## Skill upgrade materials

Each upgrade cost applies separately to **Drift of Youth**, **Lightswords Slice Starry Streams** and **Life's A Fleeting, Shifting Tide**.

| Upgrade order | Materials per skill |
| --- | --- |
| 1 | Coin ×1400, Filthoid Clot ×3, Statue Debris ×1 |
| 2 | Coin ×2600, Filthoid Clot ×6, Statue Debris ×2 |
| 3 | Coin ×3200, Filthoid Clot ×9, Statue Debris ×3, Luno Memento ×4 |
| 4 | Coin ×7300, Filthoid Clot ×15, Statue Debris ×5, Luno Memento ×6 |
| 5 | Coin ×9000, Filthoid Clot ×30, Statue Debris ×10, Luno Memento ×8 |
| 6 | Coin ×30000, Luno Memento ×10, Filthoid Tentacle ×6, Ring of Chronal Reversion ×1 |
| 7 | Coin ×47000, Luno Memento ×10, Filthoid Tentacle ×8, Ring of Chronal Reversion ×1 |
| 8 | Coin ×90000, Filthoid Polymer ×1, Ring of Chronal Reversion ×2, Twilight Tread ×1 |
| 9 | Coin ×170000, Filthoid Polymer ×2, Ring of Chronal Reversion ×2, Twilight Tread ×1 |
| Total per skill | Coin ×360500, Filthoid Clot ×63, Statue Debris ×21, Luno Memento ×38, Filthoid Tentacle ×14, Ring of Chronal Reversion ×6, Filthoid Polymer ×3, Twilight Tread ×2 |

## Skills

### Drift of Youth

Damage skill

> Deals Lumino Damage to enemies within range 3 times and increases Kezhou's Ranged Weapon Attack Speed.
>
> While in [Aspect Manifestation] state, increases Kezhou's Melee Weapon Attack Speed, during which Kezhou is immune to Hitstun when taking damage.

| Skill parameter | Values in data order | Affected by |
| --- | --- | --- |
| Sanity Cost | 20 | Skill Efficiency |
| DMG |  | Skill Intensity |
| DMG Radius | 10m | Skill Range |
| Duration | 12s | Skill Duration |

### Lightswords Slice Starry Streams

Buff skill

> Enters [Aspect Manifestation] state and summons [Edges of All Times] to rain from the sky, dealing Lumino Damage to enemies within range.
>
> While in [Aspect Manifestation] state, Kezhou's Melee Weapon becomes [Phanosword]. When triggering Bonus Effect using [Phanosword], generates 1 [Phanoplume].
>
> While in [Aspect Manifestation] state, this skill is replaced with [Feathers Chase Dust In Dreams].

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| [Lightswords Slice Starry Streams]Sanity Cost | 100 | Skill Efficiency |  |  |
| [Feathers Chase Dust In Dreams]Sanity Cost | 100 | Skill Efficiency |  |  |
| [Edges of All Times] DMG |  | Skill Intensity | 30 | 100 |
| [Phanosword] ATK Range Boost | 1m |  |  |  |
| [Edges of All Times] DMG Radius | 6m | Skill Range |  |  |
| [Phanoplume] Path DMG |  | Skill Intensity | 10 | 3 |
| [Phanoplume] Effect Percentage | 3.7%Melee Weapon Trigger Probability · 4.4%Melee Weapon Trigger Probability · 5.1%Melee Weapon Trigger Probability · 5.8%Melee Weapon Trigger Probability · 6.5%Melee Weapon Trigger Probability · 7.2%Melee Weapon Trigger Probability · 7.9%Melee Weapon Trigger Probability · 8.6%Melee Weapon Trigger Probability · 9.3%Melee Weapon Trigger Probability · 10%Melee Weapon Trigger Probability · 10.7%Melee Weapon Trigger Probability · 11.4%Melee Weapon Trigger Probability · 12.1%Melee Weapon Trigger Probability · 12.8%Melee Weapon Trigger Probability · 13.5%Melee Weapon Trigger Probability · 14.2%Melee Weapon Trigger Probability · 14.9%Melee Weapon Trigger Probability · 15.6%Melee Weapon Trigger Probability · 16.3%Melee Weapon Trigger Probability · 17%Melee Weapon Trigger Probability · 17.7%Melee Weapon Trigger Probability · 18.4%Melee Weapon Trigger Probability · 19.1%Melee Weapon Trigger Probability · 19.8%Melee Weapon Trigger Probability · 20.5%Melee Weapon Trigger Probability · 21.2%Melee Weapon Trigger Probability · 21.9%Melee Weapon Trigger Probability · 22.6%Melee Weapon Trigger Probability · 23.3%Melee Weapon Trigger Probability · 24%Melee Weapon Trigger Probability |  |  |  |
| [Feathers Chase Dust In Dreams]Damage |  | Skill Intensity | 100 |  |
| [Feathers Chase Dust In Dreams]Damage Radius | 10m | Skill Range |  |  |
| [Lightswords Slice Starry Streams]Damage from Swords' Normal Attacks |  |  | 15 |  |
| [Lightswords Slice Starry Streams]Damage from Polearms' Normal Attacks |  |  | 20 |  |
| [Lightswords Slice Starry Streams]Damage from Greatswords' Normal Attacks |  |  | 30 |  |
| [Lightswords Slice Starry Streams]Damage from Dual Blades' Normal Attacks |  |  | 20 |  |
| [Lightswords Slice Starry Streams]Plunging/Sliding/Charged Attack DMG |  |  | 80 |  |
| [Lightswords Slice Starry Streams]DMG When Switching Attack Mode |  |  | 60 |  |

**Phanosword**

> Inherits all stats from Kezhou's melee weapon and gains increased Attack Range.
>
> [Phanosword] has Normal Attack modes for Sword, Greatsword, Polearm, and Dual Blades. After executing the final hit of [Phanosword], it switches to a random attack mode and launches all [Phanoplumes].

**Phanoplume**

> Kezhou can have a maximum of 7 [Phanoplumes] at the same time. When launched, each [Phanoplume] selects a random enemy to orbit and homes towards them to attack, dealing Lumino Damage to enemies along the path. After attacking the enemy 3 times, the [Phanoplume] dissipates.
>
> Targets hit by [Phanoplume] take additional damage, which is equivalent to a certain percentage of the DoT of Bonus Effect: Lumino multiplied by Kezhou's Melee Weapon Trigger Probability.

**Feathers Chase Dust In Dreams**

> Ends [Aspect Manifestation] state and deals Lumino Damage to enemies in front.

**Sub-skills** · Phanosword

### Life's A Fleeting, Shifting Tide

Passive

> Begins with 50 points each of [Sword Intent] and [String Intent] (maximum 100).
>
> [Sword Intent] increases Melee Weapon Damage Dealt and Melee Weapon Trigger Probability, and reduces the Sanity Cost of [Lightswords Slice Starry Streams]. At maximum [Sword Intent], Sanity Cost is further reduced by 30.
>
> [String Intent] increases Ranged Weapon Damage Dealt and Ranged Weapon Trigger Probability, and reduces the Sanity Cost of [Feathers Chase Dust In Dreams]. At maximum [String Intent], Sanity Cost is further reduced by 30.
>
> While in [Aspect Manifestation] state, each time damage is dealt with a melee weapon, 1 point of [Sword Intent] converts into [String Intent]. While out of [Aspect Manifestation] state, each time damage is dealt with a ranged weapon, 1 point of [String Intent] converts into [Sword Intent].

| Skill parameter | Values in data order |
| --- | --- |
| [Lightswords Slice Starry Streams] Sanity Cost Reduced | 0.3×[Sword Intent] |
| [Feathers Chase Dust In Dreams] — Sanity Cost Reduction | 0.3×[String Intent] |

### Yet the Drifter Marks the Change

Passive

> Upon entering [Aspect Manifestation] state, records the current [Sword Intent] points. For a period of time, if the [Sword Intent] point drops below this value, the [Sword Intent] effect applied to [Life's A Fleeting, Shifting Tide] will adopt the recorded value instead. This effect is invalid after exiting [Aspect Manifestation] state.
>
> Upon ending [Aspect Manifestation] state, records the current [String Intent] points. For a period of time, if the [String Intent] point drops below this value, the [String Intent] effect applied to [Life's A Fleeting, Shifting Tide] will adopt the recorded value instead. This effect is invalid while in [Aspect Manifestation] state.

| Skill parameter | Values in data order | Affected by |
| --- | --- | --- |
| [Yet the Drifter Marks the Change] Duration | 12s | Skill Duration |

### When the Sky Ran Gold

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases ATK for self and Lumino allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | Increases the effect percentage of [Sword Intent]/[String Intent] applied to [Life's A Fleeting, Shifting Tide] by 0.7%.<br>When there is/are 1/2 enemy/enemies within 20 metres, the mutual conversion point between [Sword Intent] and [String Intent] is increased to 3/2 points when Kezhou deals weapon damage. |
| Intron 2 | When damage triggers a bonus effect, gains +90% Damage Dealt for 5s and restores 2 Sanity. Sanity restoration can occur once every 1s. |
| Intron 3 | [Drift of Youth] Level +2; [Life's A Fleeting, Shifting Tide] Level +1. |
| Intron 4 | When using [Lightswords Slice Starry Streams], Kezhou gains [Blessed by Wind and Moon]: Grants immunity to Hitstun and reduces Damage Taken by 25% for 25s. |
| Intron 5 | [Lightswords Slice Starry Streams] Level +2;<br>[Life's A Fleeting, Shifting Tide] Level +1. |
| Intron 6 | When triggering Bonus Effect, Kezhou gains 1 stack that increases his PEN stats by 3% for 12s, up to 18 stacks. |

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
