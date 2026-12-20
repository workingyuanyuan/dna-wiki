---
title: "Sibylle"
description: "Sibylle is an Electro character using the Whipblade and Pistol, added in version 1.0."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Sibylle is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2025-10-28"
aliases:
  - "西比爾"
  - "西比尔"
  - "シビル"
  - "시빌라"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-xbe.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![Sibylle](/art/characters/sibylle.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Electro |
| Weapon proficiency | Whipblade, Pistol |
| Roles | DPS |
| Combat tags | Max HP, Skill DMG Dealt |
| Faction | The Hyperborean Empire |
| Affiliation | The 13th Legion |
| Title | The Jackdaw |
| Birthplace | The Hyperborean Empire |
| Birthday | September 5 |
| Voice actor (Chinese) | 叶知秋 |
| Voice actor (Japanese) | 田中理恵 |
| Voice actor (English) | Devora Wilde |
| Voice actor (Korean) | 이새아 |
| Version added | 1.0 (2025-10-28) |
| How obtained | Free with “Secret Letter: Sibylle” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Sibylle: Profile](/profiles/sibylle/) |

## Expedition traits

| Ascension stage at unlock (0 = initial) | Trait | Trait level |
| --- | --- | --- |
| 0 | Piscator | 1 |
| 2 | Impression: Benefit | 1 |
| 4 | Rapt Attention | 1 |

## Skill upgrade materials

Each upgrade cost applies separately to **Divine Conqueror**, **Stormcaller** and **Might of Thunder**.

| Upgrade order | Materials per skill |
| --- | --- |
| 1 | Coin ×1400, Chain ×3, Vehicle Armour ×1 |
| 2 | Coin ×2600, Chain ×6, Vehicle Armour ×2 |
| 3 | Coin ×3200, Chain ×9, Vehicle Armour ×3, Luno Memento ×4 |
| 4 | Coin ×7300, Chain ×15, Vehicle Armour ×5, Luno Memento ×6 |
| 5 | Coin ×9000, Chain ×30, Vehicle Armour ×10, Luno Memento ×8 |
| 6 | Coin ×30000, Luno Memento ×10, Sacred Candle ×6, Ring of Severed Fear ×1 |
| 7 | Coin ×47000, Luno Memento ×10, Sacred Candle ×8, Ring of Severed Fear ×1 |
| 8 | Coin ×90000, Serum Syringe ×1, Ring of Severed Fear ×2, Twilight Tread ×1 |
| 9 | Coin ×170000, Serum Syringe ×2, Ring of Severed Fear ×2, Twilight Tread ×1 |
| Total per skill | Coin ×360500, Chain ×63, Vehicle Armour ×21, Luno Memento ×38, Sacred Candle ×14, Ring of Severed Fear ×6, Serum Syringe ×3, Twilight Tread ×2 |

## Skills

### Divine Conqueror

Damage skill

> Deals Electro Damage to enemies within range in front and creates a field of [Legion's Punishment] at the locations.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 30 | Skill Efficiency |  |  |
| [Divine Conqueror] DMG | 29%Max HP+33 · 36%Max HP+41 · 43%Max HP+49 · 50%Max HP+57 · 57%Max HP+65 · 64%Max HP+73 · 71%Max HP+81 · 78%Max HP+89 · 85%Max HP+97 · 92%Max HP+105 · 99%Max HP+113 · 106%Max HP+121 · 113%Max HP+129 · 120%Max HP+137 · 127%Max HP+145 · 134%Max HP+153 · 141%Max HP+161 · 148%Max HP+169 · 155%Max HP+177 · 162%Max HP+185 · 169%Max HP+193 · 176%Max HP+201 · 183%Max HP+209 · 190%Max HP+217 · 197%Max HP+225 · 204%Max HP+233 · 211%Max HP+241 · 218%Max HP+249 · 225%Max HP+257 · 232%Max HP+265 | Skill Intensity | 100 |  |
| [Divine Conqueror] DMG Radius | 6m | Skill Range |  |  |
| [Legion's Punishment] DMG | 26%Max HP+26 · 31%Max HP+32 · 36%Max HP+38 · 41%Max HP+44 · 46%Max HP+50 · 51%Max HP+56 · 56%Max HP+62 · 61%Max HP+68 · 66%Max HP+74 · 71%Max HP+80 · 76%Max HP+86 · 81%Max HP+92 · 86%Max HP+98 · 91%Max HP+104 · 96%Max HP+110 · 101%Max HP+116 · 106%Max HP+122 · 111%Max HP+128 · 116%Max HP+134 · 121%Max HP+140 · 126%Max HP+146 · 131%Max HP+152 · 136%Max HP+158 · 141%Max HP+164 · 146%Max HP+170 · 151%Max HP+176 · 156%Max HP+182 · 161%Max HP+188 · 166%Max HP+194 · 171%Max HP+200 | Skill Intensity | 15 | 35 |
| [Legion's Punishment] Radius | 6m |  |  |  |
| [Might of Thunder] Cost | 20 |  |  |  |

**Legion's Punishment**

> After a 1.5-second delay, consumes [Might of Thunder] every 0.4s to strike a random enemy within range, dealing Electro Damage. Lasts up to 10s. When [Might of Thunder] is depleted, the [Legion's Punishment] field dissipates. A maximum of 3 fields can exist at once.

### Stormcaller

Summon

> Summons [Chaotic Thunderorb]. A maximum of 1 can exist at the same time.
>
> Consumes [Might of Thunder] to summon an enhanced [Chaotic Thunderorb]. The interval for the enhanced [Chaotic Thunderorb] to trigger [Devastating Storm] is reduced to 2s, and its Link Damage is increased.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 50 | Skill Efficiency |  |  |
| [Summon: Chaotic Thunderorb]Duration | 30s |  |  |  |
| [Summon: Chaotic Thunderorb]Effect Radius | 10m | Skill Range |  |  |
| [Summon: Chaotic Thunderorb]Link DMG | 2.5%Max HP+6 · 3%Max HP+7 · 3.5%Max HP+8 · 4%Max HP+9 · 4.5%Max HP+10 · 5%Max HP+11 · 5.5%Max HP+12 · 6%Max HP+13 · 6.5%Max HP+14 · 7%Max HP+15 · 7.5%Max HP+16 · 8%Max HP+17 · 8.5%Max HP+18 · 9%Max HP+19 · 9.5%Max HP+20 · 10%Max HP+21 · 10.5%Max HP+22 · 11%Max HP+23 · 11.5%Max HP+24 · 12%Max HP+25 · 12.5%Max HP+26 · 13%Max HP+27 · 13.5%Max HP+28 · 14%Max HP+29 · 14.5%Max HP+30 · 15%Max HP+31 · 15.5%Max HP+32 · 16%Max HP+33 · 16.5%Max HP+34 · 17%Max HP+35 | Skill Intensity |  |  |
| [Summon: Chaotic Thunderorb]Enhanced Link DMG | 5.1%Max HP+8 · 6.2%Max HP+11 · 7.3%Max HP+14 · 8.4%Max HP+17 · 9.5%Max HP+20 · 10.6%Max HP+23 · 11.7%Max HP+26 · 12.8%Max HP+29 · 13.9%Max HP+32 · 15%Max HP+35 · 16.1%Max HP+38 · 17.2%Max HP+41 · 18.3%Max HP+44 · 19.4%Max HP+47 · 20.5%Max HP+50 · 21.6%Max HP+53 · 22.7%Max HP+56 · 23.8%Max HP+59 · 24.9%Max HP+62 · 26%Max HP+65 · 27.1%Max HP+68 · 28.2%Max HP+71 · 29.3%Max HP+74 · 30.4%Max HP+77 · 31.5%Max HP+80 · 32.6%Max HP+83 · 33.7%Max HP+86 · 34.8%Max HP+89 · 35.9%Max HP+92 · 37%Max HP+95 | Skill Intensity |  |  |
| [Devastating Storm]Damage | 26%Max HP+59 · 32%Max HP+73 · 38%Max HP+87 · 44%Max HP+101 · 50%Max HP+115 · 56%Max HP+129 · 62%Max HP+143 · 68%Max HP+157 · 74%Max HP+171 · 80%Max HP+185 · 86%Max HP+199 · 92%Max HP+213 · 98%Max HP+227 · 104%Max HP+241 · 110%Max HP+255 · 116%Max HP+269 · 122%Max HP+283 · 128%Max HP+297 · 134%Max HP+311 · 140%Max HP+325 · 146%Max HP+339 · 152%Max HP+353 · 158%Max HP+367 · 164%Max HP+381 · 170%Max HP+395 · 176%Max HP+409 · 182%Max HP+423 · 188%Max HP+437 · 194%Max HP+451 · 200%Max HP+465 | Skill Intensity | 33 | 46 |
| [Devastating Storm]Damage Radius | 10m | Skill Range |  |  |
| [Might of Thunder] Cost | 100 |  |  |  |

**Summon: Chaotic Thunderorb**

> Inherits a percentage of Sibylle's Max HP, has 0 DEF, and is treated as an enemy unit.
>
> [Summon: Chaotic Thunderorb] calls forth a [Devastating Storm] once every 3s.
>
> Upon summoning, [Summon: Chaotic Thunderorb] links to the 5 furthest enemies in range, linking 1 additional enemy per second, up to 10 in total. [Summon: Chaotic Thunderorb] deals Electro Damage to all linked targets once per second.
>
> When [Summon: Chaotic Thunderorb] takes damage, a percentage is transferred to the linked enemies.

**Devastating Storm**

> Deals Electro Damage to nearby enemies.

### Might of Thunder

Passive

> When the damage dealt triggers Bonus Effect, Sibylle gains certain points of [Might of Thunder], up to 300 points.
>
> [Divine Conqueror] and [Stormcaller] can be empowered by consuming [Might of Thunder] points.

| Skill parameter | Values in data order |
| --- | --- |
| [Might of Thunder] Point Gained | 6 · 7 · 8 · 9 · 10 · 11 · 12 · 13 · 14 · 15 · 16 · 17 · 18 · 19 · 20 · 21 · 22 · 23 · 24 · 25 · 26 · 27 · 28 · 29 · 30 · 31 · 32 · 33 · 34 · 35 |

### Master of Stormclouds

Passive

> Damage dealt by [Divine Conqueror] and [Legion's Punishment] has a chance to trigger Bonus Effect based on Sibylle's Melee Weapon Trigger Probability.

| Skill parameter | Values in data order |
| --- | --- |
| Effect Probability | 100%Melee Weapon Trigger Probability |

### Divine Retribution

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases ATK for self and Electro allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | When taking damage from [Divine Conqueror] and [Legion's Punishment], [Chaotic Thunderorb]'s damage taken transfer ratio is increased by 2%. |
| Intron 2 | Increases [Might of Thunder] point cap to 600.<br>Each point of [Might of Thunder] increases [Legion's Punishment] damage by 0.1%.<br>Each point of [Might of Thunder] increases the damage taken transfer ratio of [Chaotic Thunderorb] by 0.01%. |
| Intron 3 | [Divine Conqueror] Level +2; [Might of Thunder] Level +1. |
| Intron 4 | When [Legion's Punishment] deals damage, there is a 20% chance to trigger its effect once. |
| Intron 5 | [Stormcaller] Level +2; [Might of Thunder] Level +1. |
| Intron 6 | When an enemy is linked to the [Summon: Chaotic Thunderorb] for the first time, [Sibylle] deals an additional instance of [Legion's Punishment] damage to that target at 500% of the base multiplier, guaranteed to trigger the Electro bonus effect. |

## Ascension

Ascension material sets 1 through 6 correspond to expedition trait stages 0 through 5, respectively.

| Set | Materials |
| --- | --- |
| 1 | Coin ×5200, Chain ×10, Lightning Rod ×5 |
| 2 | Coin ×10400, Vehicle Armour ×5, Stormfall Jade ×7 |
| 3 | Coin ×16300, Vehicle Armour ×10, Stormfall Jade ×15 |
| 4 | Coin ×34700, Vehicle Armour ×20, Golden Wool ×6 |
| 5 | Coin ×81600, Vehicle Armour ×40, Golden Wool ×12 |
| 6 | Coin ×243000, Vehicle Armour ×80, Golden Wool ×25 |
| Total | Coin ×391200, Chain ×10, Lightning Rod ×5, Vehicle Armour ×155, Stormfall Jade ×22, Golden Wool ×43 |
