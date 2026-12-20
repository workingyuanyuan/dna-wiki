---
title: "Daphne"
description: "Daphne is an Anemo character using the Whipblade and Assault Rifle, added in version 1.0."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Daphne is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2025-10-28"
aliases:
  - "達芙涅"
  - "达芙涅"
  - "ダフネ"
  - "다프네"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-dfn.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![Daphne](/art/characters/daphne.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Anemo |
| Weapon proficiency | Whipblade, Assault Rifle |
| Roles | Support, Healing |
| Combat tags | Crowd Control |
| Faction | The Hyperborean Empire |
| Affiliation | The 13th Legion |
| Title | Grace in Pluvia |
| Birthplace | The Hyperborean Empire |
| Birthday | May 8 |
| Voice actor (Chinese) | 龟娘 |
| Voice actor (Japanese) | 石見舞菜香 |
| Voice actor (English) | Fern Deacon |
| Voice actor (Korean) | 이현진 |
| Version added | 1.0 (2025-10-28) |
| How obtained | Free with “Secret Letter: Daphne” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Daphne: Profile](/profiles/daphne/) |

## Expedition traits

| Ascension stage at unlock (0 = initial) | Trait | Trait level |
| --- | --- | --- |
| 0 | Geologist | 1 |
| 2 | Impression: Wisdom | 1 |
| 4 | Fortune Favour | 1 |

## Skill upgrade materials

Each upgrade cost applies separately to **Emerald Effusion**, **Repulsion Synthesis** and **Azoth Projectile**.

| Upgrade order | Materials per skill |
| --- | --- |
| 1 | Coin ×1120, Vermilion Teardrop ×3, Snowswift Tail Feather ×1 |
| 2 | Coin ×2080, Vermilion Teardrop ×6, Snowswift Tail Feather ×2 |
| 3 | Coin ×2560, Vermilion Teardrop ×9, Snowswift Tail Feather ×3, Luno Memento ×4 |
| 4 | Coin ×5840, Vermilion Teardrop ×15, Snowswift Tail Feather ×5, Luno Memento ×6 |
| 5 | Coin ×7200, Vermilion Teardrop ×30, Snowswift Tail Feather ×10, Luno Memento ×8 |
| 6 | Coin ×24000, Luno Memento ×10, Sacred Candle ×6, Ring of Justice Rekindled ×1 |
| 7 | Coin ×37600, Luno Memento ×10, Sacred Candle ×8, Ring of Justice Rekindled ×1 |
| 8 | Coin ×72000, Serum Syringe ×1, Ring of Justice Rekindled ×2, Twilight Tread ×1 |
| 9 | Coin ×136000, Serum Syringe ×2, Ring of Justice Rekindled ×2, Twilight Tread ×1 |
| Total per skill | Coin ×288400, Vermilion Teardrop ×63, Snowswift Tail Feather ×21, Luno Memento ×38, Sacred Candle ×14, Ring of Justice Rekindled ×6, Serum Syringe ×3, Twilight Tread ×2 |

## Skills

### Emerald Effusion

Healing

> Grants [Emerald Effusion]. While active, alchemical smoke fills the area around the user, continuously healing self and allies while slowing enemies in the area.
>
> While [Emerald Effusion] is active, generates 2 [Azoth Projectiles] per second.

| Skill parameter | Values in data order | Affected by |
| --- | --- | --- |
| Sanity Cost | 50 | Skill Efficiency |
| HP Recovery per second | 0.24%ATK+3 · 0.28%ATK+3 · 0.32%ATK+3 · 0.36%ATK+3 · 0.4%ATK+3 · 0.44%ATK+3 · 0.48%ATK+3 · 0.52%ATK+3 · 0.56%ATK+3 · 0.6%ATK+3 · 0.64%ATK+3 · 0.68%ATK+3 · 0.72%ATK+3 · 0.76%ATK+3 · 0.8%ATK+3 · 0.84%ATK+3 · 0.88%ATK+3 · 0.92%ATK+3 · 0.96%ATK+3 · 1%ATK+3 · 1.04%ATK+3 · 1.08%ATK+3 · 1.12%ATK+3 · 1.16%ATK+3 · 1.2%ATK+3 · 1.24%ATK+3 · 1.28%ATK+3 · 1.32%ATK+3 · 1.36%ATK+3 · 1.4%ATK+3 | Skill Intensity |
| Duration | 15s | Skill Duration |
| Effect Radius | 6m | Skill Range |

### Repulsion Synthesis

Buff skill

> Heals self and allies, applying [Purification Formula]. Briefly restrains nearby enemies and inflicts [Decay Formula] on them.
>
> Generates 1 [Azoth Projectile] per affected target (ally or enemy), up to a maximum of 12.

| Skill parameter | Values in data order | Affected by |
| --- | --- | --- |
| Sanity Cost | 60 | Skill Efficiency |
| Healing | 2.5%ATK+35 · 3%ATK+35 · 3.5%ATK+35 · 4%ATK+35 · 4.5%ATK+35 · 5%ATK+35 · 5.5%ATK+35 · 6%ATK+35 · 6.5%ATK+35 · 7%ATK+35 · 7.5%ATK+35 · 8%ATK+35 · 8.5%ATK+35 · 9%ATK+35 · 9.5%ATK+35 · 10%ATK+35 · 10.5%ATK+35 · 11%ATK+35 · 11.5%ATK+35 · 12%ATK+35 · 12.5%ATK+35 · 13%ATK+35 · 13.5%ATK+35 · 14%ATK+35 · 14.5%ATK+35 · 15%ATK+35 · 15.5%ATK+35 · 16%ATK+35 · 16.5%ATK+35 · 17%ATK+35 | Skill Intensity |
| [Purification Formula] Duration | 12s | Skill Duration |
| Effect Radius for Opponents | 10m | Skill Range |
| [Decay Formula] Duration | 12s | Skill Duration |
| DoT |  | Skill Intensity |
| ATK Reduce | 15% |  |
| Immobilization Duration | 3s | Skill Duration |

**Purification Formula**

> Gains additional Anemo Damage.

**Decay Formula**

> Decreases Attack and deals periodic Anemo Damage to affected targets once every 2s.

### Azoth Projectile

Passive

> Increases Daphne's Ranged Weapon Trigger Probability when she possesses [Azoth Projectile].
>
> Daphne can hold up to 30 [Azoth Projectiles], and each ranged weapon attack consumes 1 [Azoth Projectile].

### Argent Lacrima

Passive

> When Daphne possesses [Azoth Projectile] and her ranged weapon attack deals damage, target hit by the ranged weapon attack incurs the DoT of [Decay Formula] 1 time. The damage is based on a certain percentage of Daphne's Ranged Weapon Trigger Probability.

| Skill parameter | Values in data order |
| --- | --- |
| Effect Percentage | 10%Ranged Weapon Trigger Probability |

### Ardent Impulse

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases CRIT Chance for self and allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | While [Emerald Effusion] is active, self and allies gain +10% Damage Dealt. |
| Intron 2 | During [Emerald Effusion] state, the [Azoth Projectile] Daphne gains per second increases to 3. |
| Intron 3 | [Emerald Effusion] Level +2; [Azoth Projectile] Level +1. |
| Intron 4 | Restores 1 points of Sanity for each [Azoth Projectile] consumed. |
| Intron 5 | [Repulsion Synthesis] Level +2; [Azoth Projectile] Level +1. |
| Intron 6 | When a teammate applied with [Purification Formula] deals damage to an enemy inflicted with [Decay Formula], Daphne gains 1 stack that increases Damage Dealt by 7% for 12s, up to 3 stacks. This effect can only be triggered once per second. |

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
