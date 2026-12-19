---
title: "Berenica"
description: "Berenica is an Umbro character using the Sword and Dual Pistols, added in version 1.0."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Berenica is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2025-10-28"
aliases:
  - "貝蕾妮卡"
  - "贝蕾妮卡"
  - "ベレニカ"
  - "베레니카"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-blnk.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![Berenica](/art/characters/berenica.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Umbro |
| Weapon proficiency | Sword, Dual Pistols |
| Roles | DPS |
| Combat tags | Consonance Weapon, Weapon DMG |
| Faction | The Noctoyagers |
| Title | The Expectant Future |
| Birthplace | The Hyperborean Empire |
| Birthday | January 1 |
| Voice actor (Chinese) | 贺文潇 |
| Voice actor (Japanese) | 石川由依 |
| Voice actor (English) | Alexandra Guelff |
| Voice actor (Korean) | 김하영 |
| Version added | 1.0 (2025-10-28) |
| How obtained | Free with “Secret Letter: Berenica” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Berenica: Profile](/profiles/berenica/) |

## Skills

### Faintlight

Damage skill

> Charges forward, dealing Umbro AoE DMG 4 times along the path.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 20 | Skill Efficiency |  |  |
| DMG |  | Skill Intensity | 25 | 29 |
| DMG Radius | 3m | Skill Range |  |  |

### Netherflames

Buff skill

> Switches the melee weapon to [Ymir] and casts 1 Swordwave.
>
> When performing Normal Attack using [Ymir], unleashes Swordwaves in the attacking direction and constantly consumes Sanity, during which Benerica is immune to Hitstun when taking damage. Once Sanity drops to 0 or the skill is used again, [Ymir] is sheathed.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 10 | Skill Efficiency |  |  |
| Sanity Cost per second | 30 | Skill Efficiency, Skill Duration |  |  |
| 1-Hit DMG |  | Skill Intensity | 15 |  |
| 2-Hit DMG |  | Skill Intensity | 15 | 20 |
| 3-Hit DMG |  | Skill Intensity | 25 |  |
| 4-Hit DMG |  | Skill Intensity | 30 |  |
| 5-Hit DMG |  | Skill Intensity | 40 | 35 |
| Normal Hit DMG Radius | 3m | Skill Range |  |  |
| Charged Attack DMG |  |  | 73 |  |
| Sliding Attack DMG |  |  | 33 |  |
| 1-Hit Swordwave DMG |  | Skill Intensity | 15 | 27 |
| 2-Hit Swordwave DMG |  | Skill Intensity | 15 | 32 |
| 3-Hit Swordwave DMG |  | Skill Intensity | 15 | 37 |
| 4-Hit Swordwave DMG |  | Skill Intensity | 15 | 42 |
| 5-Hit Swordwave DMG |  | Skill Intensity | 15 | 47 |
| Skill DMG |  | Skill Intensity | 15 | 27 |
| Swordwave Width | 12m | Skill Range |  |  |

### Recuperation

Passive

> When dealing damage with [Faintlight] or Sword, there is a chance to restore Sanity for Berenica.

| Skill parameter | Values in data order |
| --- | --- |
| Natural Sanity Recovery Rate | 2 |

### Afterburn

Passive

> After using [Netherflames], the next use of [Faintlight] will not consume Sanity.

### Heart Devourer

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases ATK for self and Umbro allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | Upon using Helix Leap or [Faintlight], Berenica gains 1 stack that increases Skill Efficiency by 8% for 12s, up to 3 stacks. |
| Intron 2 | Increases damage dealt to targets with a HP percentage lower than Berenica by 30%. |
| Intron 3 | [Faintlight] Level +2; [Recuperation] Level +1. |
| Intron 4 | Increases Berenica's Attack by 20% per Combo Level. |
| Intron 5 | [Netherflames] Level +2; [Recuperation] Level +1. |
| Intron 6 | When in [Netherflames] state, each attack has a chance to unleash 1 additional Swordwave. The probability equals to 25% of [Ymir]'s Trigger Probability. |
| Intron 7 | When the fifth sword wave from [Ymir] deals damage, consume 3 stacks of [Umbro Disruption] on the target to deal an additional instance of 1500% Umbro Overflow Damage, treated as Consonance Weapon Damage. Consuming these stacks grants 1 stack of [Wildfire] for 10s, stacking up to 5 times. Gaining a stack refreshes the duration.<br>Each stack of [Wildfire] grants 10% PEN stats, 25% Skill Intensity, 15% Weapon ATK Speed, and 20% Weapon Trigger Probability. |

## Ascension

| Stage | Materials |
| --- | --- |
| 1 | Coin ×4160, Filthoid Clot ×10, Rust-Etched Dagger ×5 |
| 2 | Coin ×8320, Statue Debris ×5, Obsidian Key ×7 |
| 3 | Coin ×13040, Statue Debris ×10, Obsidian Key ×15 |
| 4 | Coin ×27760, Statue Debris ×20, Tome of the Noclunism Ritual ×6 |
| 5 | Coin ×65280, Statue Debris ×40, Tome of the Noclunism Ritual ×12 |
| 6 | Coin ×194400, Statue Debris ×80, Tome of the Noclunism Ritual ×25 |
| Total | Coin ×312960, Filthoid Clot ×10, Rust-Etched Dagger ×5, Statue Debris ×155, Obsidian Key ×22, Tome of the Noclunism Ritual ×43 |
