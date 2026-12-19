---
title: "Margie"
description: "Margie is a Pyro character using the Polearm and Shotgun, added in version 1.0."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Margie is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2025-10-28"
aliases:
  - "瑪爾潔"
  - "玛尔洁"
  - "マギー"
  - "마르제"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-mej.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![Margie](/art/characters/margie.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Pyro |
| Weapon proficiency | Polearm, Shotgun |
| Roles | DPS |
| Combat tags | Crowd Control, Skill DMG Dealt |
| Faction | No Affiliation |
| Title | Cityscape Roamer |
| Birthplace | The Hyperborean Empire |
| Birthday | September 20 |
| Voice actor (Chinese) | 黑特 |
| Voice actor (Japanese) | 黒沢ともよ |
| Voice actor (English) | Carina Reeves |
| Voice actor (Korean) | 박이서 |
| Version added | 1.0 (2025-10-28) |
| How obtained | Free with “Secret Letter: Margie” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Margie: Profile](/profiles/margie/) |

## Skills

### Margie's Treasure Shovel

Damage skill

> Attack enemies within range, dealing Pyro Damage and stunning them. When using this skill by holding, Margie makes a continuous attack.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 10 | Skill Efficiency |  |  |
| Effect Radius | 6m | Skill Range |  |  |
| DMG |  | Skill Intensity | 5 | 23 |
| Stun Duration | 2s |  | 5 | 23 |
| Max Targets | 6 |  |  |  |

### Margie's Combustible Bin

Damage skill

> Casts 3 [Margie's Combustible Bins] forward. They immediately explode upon hitting any target or obstacle, dealing AoE Pyro Damage and consuming a certain stacks of [Jackpot!] for enhancement:
>
> When consuming 3 stacks of [Jackpot!]: Increases the explosion range and damage.
>
> When consuming 6 stacks of [Jackpot!]: Creates a Zealous Zone after the explosion, dealing Pyro Damage once every 2s to enemies within the zone.
>
> When consuming 9 stacks of [Jackpot!]: Deals additional AoE Pyro Damage 2 times after the explosion.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 50 | Skill Efficiency |  |  |
| Explosion DMG |  | Skill Intensity | 30 | 60 |
| Explosion Range | 6m | Skill Range |  |  |
| Enhanced Explosion DMG |  | Skill Intensity | 30 | 93 |
| Enhanced Explosion Range | 10m | Skill Range |  |  |
| Zealous Zone DMG |  | Skill Intensity |  |  |
| Zealous Zone Range | 10m | Skill Range |  |  |
| Zealous Zone Duration | 10s |  |  |  |
| Additional DMG |  | Skill Intensity | 30 | 93 |
| Additional DMG Range | 6m | Skill Range |  |  |

### Margie's Recycling Sack

Passive

> When the user or allies pick up loot, the user gains 1 stack of [Jackpot!], lasting for the rest of the battle. Each stack increases Skill Intensity, up to 20 stacks.

### Margie's Pep Song

Passive

> Grants ATK Increase to other allies.

### Strike

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases ATK for self and allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | When [Margie's Combustible Bin] consumes [Jackpot!] stacks, there's a 30% chance to regain the consumed stacks. |
| Intron 2 | When using [Margie's Treasure Shovel], there's a 12% chance to deal additional damage to 1 random enemy within range once. |
| Intron 3 | [Margie's Treasure Shovel] Level +2; [Margie's Recycling Sack] Level +1. |
| Intron 4 | Extends the duration of the Zealous Zone created by [Margie's Combustible Bin] to 20s. |
| Intron 5 | [Margie's Combustible Bin] Level +2; [Margie's Recycling Sack] Level +1. |
| Intron 6 | When [Margie's Combustible Bin] deals damage, damage dealt to the target from Margie is increased by 60% for 5s. |

## Ascension

| Stage | Materials |
| --- | --- |
| 1 | Coin ×4160, Damaged Sal Volatile ×10, Flame Lizard Scale ×5 |
| 2 | Coin ×8320, Fuel Reagent ×5, Everbright Flame ×7 |
| 3 | Coin ×13040, Fuel Reagent ×10, Everbright Flame ×15 |
| 4 | Coin ×27760, Fuel Reagent ×20, Fire-Tempered Shackles ×6 |
| 5 | Coin ×65280, Fuel Reagent ×40, Fire-Tempered Shackles ×12 |
| 6 | Coin ×194400, Fuel Reagent ×80, Fire-Tempered Shackles ×25 |
| Total | Coin ×312960, Damaged Sal Volatile ×10, Flame Lizard Scale ×5, Fuel Reagent ×155, Everbright Flame ×22, Fire-Tempered Shackles ×43 |
