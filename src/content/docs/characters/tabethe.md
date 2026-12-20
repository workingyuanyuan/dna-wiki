---
title: "Tabethe"
description: "Tabethe is a Hydro character using the Sword and Bow, added in version 1.0."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Tabethe is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2025-10-28"
aliases:
  - "塔比瑟"
  - "タビテ"
  - "타비사"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-tbs.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![Tabethe](/art/characters/tabethe.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Hydro |
| Weapon proficiency | Sword, Bow |
| Roles | Support |
| Combat tags | Summon, Crowd Control |
| Faction | Republic of Luca |
| Title | Aqueous Trickery |
| Birthplace | Republic of Luca |
| Birthday | December 10 |
| Voice actor (Chinese) | 虚元 |
| Voice actor (Japanese) | 新井里美 |
| Voice actor (English) | Harriet Carmichael |
| Voice actor (Korean) | 성예원 |
| Version added | 1.0 (2025-10-28) |
| How obtained | Free with “Secret Letter: Tabethe” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Tabethe: Profile](/profiles/tabethe/) |

## Expedition traits

| Ascension stage at unlock (0 = initial) | Trait | Trait level |
| --- | --- | --- |
| 0 | Piscator | 1 |
| 2 | Impression: Chaos | 1 |
| 4 | Astute Mind | 1 |

## Skill upgrade materials

Each upgrade cost applies separately to **Tabethe's Specialty!**, **Brawl For Justice!** and **Have Tricks, Will Travel!**.

| Upgrade order | Materials per skill |
| --- | --- |
| 1 | Coin ×1120, Stone Powder ×3, Insulation Coating ×1 |
| 2 | Coin ×2080, Stone Powder ×6, Insulation Coating ×2 |
| 3 | Coin ×2560, Stone Powder ×9, Insulation Coating ×3, Luno Memento ×4 |
| 4 | Coin ×5840, Stone Powder ×15, Insulation Coating ×5, Luno Memento ×6 |
| 5 | Coin ×7200, Stone Powder ×30, Insulation Coating ×10, Luno Memento ×8 |
| 6 | Coin ×24000, Luno Memento ×10, Filthoid Tentacle ×6, Ring of Escaped Entropy ×1 |
| 7 | Coin ×37600, Luno Memento ×10, Filthoid Tentacle ×8, Ring of Escaped Entropy ×1 |
| 8 | Coin ×72000, Filthoid Polymer ×1, Ring of Escaped Entropy ×2, Twilight Tread ×1 |
| 9 | Coin ×136000, Filthoid Polymer ×2, Ring of Escaped Entropy ×2, Twilight Tread ×1 |
| Total per skill | Coin ×288400, Stone Powder ×63, Insulation Coating ×21, Luno Memento ×38, Filthoid Tentacle ×14, Ring of Escaped Entropy ×6, Filthoid Polymer ×3, Twilight Tread ×2 |

## Skills

### Tabethe's Specialty!

Buff skill

> Commands all [Summon: Tentacles] to attack once, increasing their Damage Dealt. Also grants self and allies a boost to Skill DMG.

| Skill parameter | Values in data order | Affected by |
| --- | --- | --- |
| Sanity Cost | 30 | Skill Efficiency |
| Skill DMG Boost Duration | 8s | Skill Duration |

### Brawl For Justice!

Summon

> Summons 9 [Tentacles] around Tabethe.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 50 | Skill Efficiency |  |  |
| Summon DMG |  | Skill Intensity | 15 | 3 |
| Summon Duration | 12s | Skill Duration |  |  |

**Summon: Tentacles**

> Inherits 100% of Tabethe's stats, continuously dealing Hydro Damage to nearby enemies and capturing up to 2 enemies to immobilise them.

### Have Tricks, Will Travel!

Passive

> Dealing CRIT Damage using a ranged weapon has a chance to summon 1 [Tentacle] near the target, which can only be triggered once per second.
>
> A maximum of 18 [Tentacles] can exist at the same time.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Summon DMG |  | Skill Intensity | 15 | 3 |
| Summon Duration | 12s | Skill Duration |  |  |

### Tentacles Abound!

Passive

> When summoning [Tentacles], Tabethe gains 1 stack that increases her CRIT Chance, up to 10 stacks.

| Skill parameter | Values in data order | Affected by |
| --- | --- | --- |
| Duration | 12s | Skill Duration |

### Novelty

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases Skill DMG for the user and allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | Increases the number of [Tentacles] summoned through [Brawl For Justice!] to 12 and the maximum number of [Tentacles] that can exist at the same time to 24. |
| Intron 2 | When [Tentacle] deals damage, there is a 10% chance to reload 1 projectile for Tabethe. This effect can only be triggered once every second. |
| Intron 3 | [Tabethe's Specialty!] Level +2; [Have Tricks, Will Travel!] Level +1. |
| Intron 4 | For each [Tentacle] on the field, increases Tabethe's CRIT Chance by 2%. |
| Intron 5 | [Brawl For Justice!] Level +2; [Have Tricks, Will Travel!] Level +1. |
| Intron 6 | Enemies captured by [Tentacle] take Hydro Damage equivalent to 280% of [Tentacle]'s ATK once every 2s. |

## Ascension

Ascension material sets 1 through 6 correspond to expedition trait stages 0 through 5, respectively.

| Set | Materials |
| --- | --- |
| 1 | Coin ×4160, Stone Powder ×10, Azure Pearl ×5 |
| 2 | Coin ×8320, Insulation Coating ×5, Humectant ×7 |
| 3 | Coin ×13040, Insulation Coating ×10, Humectant ×15 |
| 4 | Coin ×27760, Insulation Coating ×20, Water Purifier ×6 |
| 5 | Coin ×65280, Insulation Coating ×40, Water Purifier ×12 |
| 6 | Coin ×194400, Insulation Coating ×80, Water Purifier ×25 |
| Total | Coin ×312960, Stone Powder ×10, Azure Pearl ×5, Insulation Coating ×155, Humectant ×22, Water Purifier ×43 |
