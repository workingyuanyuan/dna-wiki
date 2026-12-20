---
title: "Psyche"
description: "Psyche is an Anemo character using the Polearm and Assault Rifle, added in version 1.0."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Psyche is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2025-10-28"
aliases:
  - "賽琪"
  - "赛琪"
  - "サイキ"
  - "프시케"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-sq.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
  - title: "Client data, weapons (weapon.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/weapon.data.ts
---

![Psyche](/art/characters/psyche.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Anemo |
| Weapon proficiency | Polearm, Assault Rifle |
| Roles | DPS |
| Combat tags | Consonance Weapon, Weapon DMG, Skill DMG Dealt |
| Faction | No Affiliation |
| Associated weapon | [Elpides Abound](/weapons/elpides-abound/) |
| Title | Chrysalis' Daydream |
| Birthplace | The Hyperborean Empire |
| Birthday | June 22 |
| Voice actor (Chinese) | 张琦 |
| Voice actor (Japanese) | 佐藤聡美 |
| Voice actor (English) | Eleanor Bennett |
| Voice actor (Korean) | 유영 |
| Version added | 1.0 (2025-10-28) |
| How obtained | Free with “Secret Letter: Psyche” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Psyche: Profile](/profiles/psyche/) |

## Expedition traits

| Ascension stage at unlock (0 = initial) | Trait | Trait level |
| --- | --- | --- |
| 0 | Impression: Empathy | 1 |
| 2 | Impression: Empathy | 2 |
| 4 | Gleaner | 1 |

## Consonance weapon

| Item | Value |
| --- | --- |
| Name | Icarus |
| Weapon type | Assault Rifle (Ranged Consonance Weapon) |
| Damage type | Spike |
| Weapon CRIT Chance | 33% |
| CRIT Damage | 200% |
| Weapon Trigger Probability | 20% |

## Skill upgrade materials

Each upgrade cost applies separately to **Chrysalis Dreamweave**, **Fluorescent Eclosion** and **Amberlight**.

| Upgrade order | Materials per skill |
| --- | --- |
| 1 | Coin ×1400, Vermilion Teardrop ×3, Snowswift Tail Feather ×1 |
| 2 | Coin ×2600, Vermilion Teardrop ×6, Snowswift Tail Feather ×2 |
| 3 | Coin ×3200, Vermilion Teardrop ×9, Snowswift Tail Feather ×3, Luno Memento ×4 |
| 4 | Coin ×7300, Vermilion Teardrop ×15, Snowswift Tail Feather ×5, Luno Memento ×6 |
| 5 | Coin ×9000, Vermilion Teardrop ×30, Snowswift Tail Feather ×10, Luno Memento ×8 |
| 6 | Coin ×30000, Luno Memento ×10, Sacred Candle ×6, Ring of Chronal Reversion ×1 |
| 7 | Coin ×47000, Luno Memento ×10, Sacred Candle ×8, Ring of Chronal Reversion ×1 |
| 8 | Coin ×90000, Serum Syringe ×1, Ring of Chronal Reversion ×2, Twilight Tread ×1 |
| 9 | Coin ×170000, Serum Syringe ×2, Ring of Chronal Reversion ×2, Twilight Tread ×1 |
| Total per skill | Coin ×360500, Vermilion Teardrop ×63, Snowswift Tail Feather ×21, Luno Memento ×38, Sacred Candle ×14, Ring of Chronal Reversion ×6, Serum Syringe ×3, Twilight Tread ×2 |

## Skills

### Chrysalis Dreamweave

Damage skill

> Creates 1 [Phantasm] and then flashes forward. This skill can be used at any time without interrupting Psyche's current action. In [Flamboyance] state, this skill is replaced with [Phototaxis].

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| [Chrysalis Dreamweave]Sanity Cost | 30 | Skill Efficiency |  |  |
| [Phantasm] DMG |  | Skill Intensity | 100 | 30 |
| [Phantasm] Effect Radius | 6m | Skill Range |  |  |
| [Phototaxis]Sanity Cost | 30 | Skill Efficiency |  |  |
| [Ethereal Powder] DMG |  | Skill Intensity | 15 | 7 |
| [Powder Stigma] DMG |  | Skill Intensity |  |  |
| [Powder Stigma] Duration | 10s | Skill Duration | 15 | 7 |

**Phantasm**

> Once created, the Phantasm continuously slows down nearby enemies. After 5 seconds, it deals Anemo Damage to nearby enemies and vanishes.
>
> When a new [Phantasm] is created, the existing [Phantasm] immediately deals Anemo Damage and vanishes.

**Phototaxis**

> Charges forward in the air and releases 16 [Ethereal Powders]. The [Ethereal Powders] automatically lock onto 1 enemy, dealing Anemo Damage and inflicting 1 stack of [Powder Stigma], up to 12 stacks.

**Powder Stigma**

> When a target afflicted with [Powder Stigma] takes Ranged Weapon DMG from [Psyche], 1 stack of [Powder Stigma] is consumed to deal Anemo Damage.

**Sub-skills** · Phantasm

### Fluorescent Eclosion

Buff skill

> Enters [Flamboyance] state and gains the ability to fly.
>
> When in [Flamboyance] state, Psyche can only use skills and shoot. [Flamboyance] state continuously consumes Sanity, and when Sanity drops to 0 or this skill is used again, [Flamboyance] state ends.
>
> When Psyche's HP percentage is above 15%, [Flamboyance] state consumes HP insteand of Sanity. The consumed HP will be converted into Ultra Shield at a certain percentage.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 10 | Skill Efficiency |  |  |
| Sanity Cost per second | 30 | Skill Efficiency, Skill Duration |  |  |
| Shooting DMG |  | Skill Intensity | 15 | 14 |
| Shooting DMG Radius | 3m | Skill Range |  |  |
| HP Loss per second | 5%Max HP |  |  |  |

### Amberlight

Passive

> When dealing CRIT damage, Psyche gains one of the following buffs at random: ATK Boost, Skill Intensity Boost, or Resolve Boost.
>
> Increases Psyche's damage for each buff she gains, up to 12 buffs.

| Skill parameter | Values in data order | Affected by |
| --- | --- | --- |
| Duration | 10s | Skill Duration |

### Ephemeral as Dew

Passive

> When using [Fluorescent Eclosion], if Psyche's HP percentage is no less than 75%, gains [Ephemeral as Dew].
>
> [Ephemeral as Dew]: When triggering the effect of Morale/Resolve, it regards Psyche's HP percentage as 1%. This effect can only be triggered once every 120s.

| Skill parameter | Values in data order | Affected by |
| --- | --- | --- |
| Duration | 30s | Skill Duration |

### Mirth Carries

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases ATK for self and Anemo allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | Using [Chrysalis Dreamweave] or [Phototaxis] restores 10% of Psyche's Max HP and increases Psyche's damage by 35% for 12s. |
| Intron 2 | While in [Flamboyance], fires 16 [Ethereal Powder] particles every 5s. When [Ethereal Powder] or [Powder Stigma] deals damage, there is a 35% chance to spawn a [Phantasm] at the target's location. |
| Intron 3 | [Chrysalis Dreamweave] Level +2; [Amberlight] Level +1. |
| Intron 4 | When in [Flamboyance] state, Psyche gains [Eclosion].<br>[Eclosion]: Grants immunity to Hitstun, decreases Damage Taken by 25%, and increases Auto Pick-up Range by 15. |
| Intron 5 | [Fluorescent Eclosion] Level +2; [Amberlight] Level +1. |
| Intron 6 | During [Flamboyance] state, increases Psyche's PEN stats by 50%. |

## Ascension

Ascension material sets 1 through 6 correspond to expedition trait stages 0 through 5, respectively.

| Set | Materials |
| --- | --- |
| 1 | Coin ×5200, Vermilion Teardrop ×10, Withered Bough ×5 |
| 2 | Coin ×10400, Snowswift Tail Feather ×5, Galeweaver ×7 |
| 3 | Coin ×16300, Snowswift Tail Feather ×10, Galeweaver ×15 |
| 4 | Coin ×34700, Snowswift Tail Feather ×20, Oceanifly ×6 |
| 5 | Coin ×81600, Snowswift Tail Feather ×40, Oceanifly ×12 |
| 6 | Coin ×243000, Snowswift Tail Feather ×80, Oceanifly ×25 |
| Total | Coin ×391200, Vermilion Teardrop ×10, Withered Bough ×5, Snowswift Tail Feather ×155, Galeweaver ×22, Oceanifly ×43 |
