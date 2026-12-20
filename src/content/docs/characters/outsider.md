---
title: "Outsider"
description: "Outsider is an Anemo character using the Dual Blades and Dual Pistols, added in version 1.0."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Outsider is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2025-10-28"
aliases:
  - "奧特賽德"
  - "奥特赛德"
  - "アウトサイダー"
  - "아웃사이더"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-atsd.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![Outsider](/art/characters/outsider.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Anemo |
| Weapon proficiency | Dual Blades, Dual Pistols |
| Roles | DPS |
| Combat tags | Weapon DMG |
| Faction | The Noctoyagers |
| Title | Outlander |
| Birthplace | The Hyperborean Empire |
| Birthday | April 1 |
| Voice actor (Chinese) | 李春胤 |
| Voice actor (Japanese) | 古川慎 |
| Voice actor (English) | Jamie Hoskin |
| Voice actor (Korean) | 표영재 |
| Version added | 1.0 (2025-10-28) |
| How obtained | Free with “Secret Letter: Outsider” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Outsider: Profile](/profiles/outsider/) |

## Expedition traits

| Ascension stage at unlock (0 = initial) | Trait | Trait level |
| --- | --- | --- |
| 0 | Piscator | 1 |
| 2 | Impression: Empathy | 1 |
| 4 | Rapt Attention | 1 |

## Skill upgrade materials

Each upgrade cost applies separately to **Stealthy Prowl**, **Predator's Pounce** and **Fang for Fang**.

| Upgrade order | Materials per skill |
| --- | --- |
| 1 | Coin ×1120, Vermilion Teardrop ×3, Snowswift Tail Feather ×1 |
| 2 | Coin ×2080, Vermilion Teardrop ×6, Snowswift Tail Feather ×2 |
| 3 | Coin ×2560, Vermilion Teardrop ×9, Snowswift Tail Feather ×3, Luno Memento ×4 |
| 4 | Coin ×5840, Vermilion Teardrop ×15, Snowswift Tail Feather ×5, Luno Memento ×6 |
| 5 | Coin ×7200, Vermilion Teardrop ×30, Snowswift Tail Feather ×10, Luno Memento ×8 |
| 6 | Coin ×24000, Luno Memento ×10, Sacred Candle ×6, Ring of Escaped Entropy ×1 |
| 7 | Coin ×37600, Luno Memento ×10, Sacred Candle ×8, Ring of Escaped Entropy ×1 |
| 8 | Coin ×72000, Serum Syringe ×1, Ring of Escaped Entropy ×2, Twilight Tread ×1 |
| 9 | Coin ×136000, Serum Syringe ×2, Ring of Escaped Entropy ×2, Twilight Tread ×1 |
| Total per skill | Coin ×288400, Vermilion Teardrop ×63, Snowswift Tail Feather ×21, Luno Memento ×38, Sacred Candle ×14, Ring of Escaped Entropy ×6, Serum Syringe ×3, Twilight Tread ×2 |

## Skills

### Stealthy Prowl

Buff skill

> Enters [Stealth] state and exits [Relentless Hunt] state.
>
> Generates 2 [Fang Spikes] to attack nearby enemies when exiting [Stealth] state or using [Stealthy Prowl] again in [Stealth] state.

| Skill parameter | Values in data order | Affected by |
| --- | --- | --- |
| Sanity Cost | 10 | Skill Efficiency |
| [Stealth] Duration | 7s · 8s · 9s · 10s · 11s · 12s · 13s · 14s · 15s · 16s · 17s · 18s · 19s · 20s · 21s · 22s · 23s · 24s · 25s · 26s · 27s · 28s · 29s · 30s · 31s · 32s · 33s · 34s · 35s · 36s | Skill Duration |

**Stealth**

> When in [Stealth] state, Outsider cannot be detected by enemies, and taking damage will not exit [Stealth].
>
> Launching attack or using [Predator's Pounce] will exit [Stealth] state.

### Predator's Pounce

Buff skill

> Retracts all [Fang Spikes] and enters [Relentless Hunt] state.
>
> For each [Fang Spike] retracted, Outsider loses certain HP, which is converted into an equivalent amount of Ultra Shield, and it additionally extends the duration of [Relentless Hunt] state.
>
> When losing HP due to this effect, the minimum HP will not drop below 1.

| Skill parameter | Values in data order | Affected by |
| --- | --- | --- |
| Sanity Cost | 60 | Skill Efficiency |
| [Relentless Hunt] Duration | 5s | Skill Duration |
| Each [Fang Spike] Extends [Relentless Hunt] Duration by | 2s | Skill Duration |
| [Relentless Hunt] Max Extended Duration | 50s |  |
| HP Lost for Each [Fang Spike] Retracted | 10%Max HP |  |

**Hunt**

> When in [Relentless Hunt] state, Outsider is immune to Hitstun and gains weapon Attack Speed boost and Resolve boost.
>
> Outsider cannot receive Healing in this state, and any Healing received is converted into an equivalent amount of Ultra Shield.

### Fang for Fang

Passive

> When taking damage, Outsider generates 1 [Fang Spike] to attack the damage dealer. This effect can only be triggered once per second.

| Skill parameter | Values in data order | Affected by | Toughness Damage |
| --- | --- | --- | --- |
| [Throatcutter] Duration | 15s | Skill Duration | 20 |
| [Fang Spike] DMG |  | Skill Intensity | 20 |

**Fang Spike**

> When generated, [Fang Spike] flies toward its target, dealing Anemo Damage to enemies along the path and infilcting [Throatcutter] on them.
>
> After flying for a period of time, [Fang Spike] falls and remains on the ground. A maximum of 10 [Fang Spikes] can exist at the same time.
>
> [Throatcutter]: increases damage taken from Outsider.

### Ravenous Gnaw

Passive

> When not in [Relentless Hunt] state, there is a chance to generate 1 [Fang Spike] to attack the target while dealing damage with a melee weapon. This effect can only be triggered once per second.

### Air Dominance

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases ATK for self and Anemo allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | Exiting [Stealth] state increases the weapon CRIT Chance by 60% for 24s. |
| Intron 2 | When [Fang for Fang] or [Ravenous Gnaw] generates [Fang Spike], there is a 50% chance to generate 1 additional [Fang Spike]. |
| Intron 3 | [Stealthy Prowl] Level +2, [Fang Spike] Level +1. |
| Intron 4 | When in [Stealth] state, increases Movement Speed by 35%. |
| Intron 5 | [Predator's Pounce] Level +2, [Fang Spike] Level +1. |
| Intron 6 | When in [Relentless Hunt] state, Outsider deals additional Anemo Damage by 20%. |

## Ascension

Ascension material sets 1 through 6 correspond to expedition trait stages 0 through 5, respectively.

| Set | Materials |
| --- | --- |
| 1 | Coin ×4160, Vermilion Teardrop ×10, Withered Bough ×5 |
| 2 | Coin ×8320, Snowswift Tail Feather ×5, Galeweaver ×7 |
| 3 | Coin ×13040, Snowswift Tail Feather ×10, Galeweaver ×15 |
| 4 | Coin ×27760, Snowswift Tail Feather ×20, Oceanifly ×6 |
| 5 | Coin ×65280, Snowswift Tail Feather ×40, Oceanifly ×12 |
| 6 | Coin ×194400, Snowswift Tail Feather ×80, Oceanifly ×25 |
| Total | Coin ×312960, Vermilion Teardrop ×10, Withered Bough ×5, Snowswift Tail Feather ×155, Galeweaver ×22, Oceanifly ×43 |
