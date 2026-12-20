---
title: "Fushu"
description: "Fushu is a Hydro character using the Whipblade and Bow, added in version 1.1."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Fushu is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2025-12-23"
aliases:
  - "扶疏"
  - "フーシュ"
  - "부소"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-fs.webp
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

![Fushu](/art/characters/fushu.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Hydro |
| Weapon proficiency | Whipblade, Bow |
| Roles | Support, Healing |
| Combat tags | Natural Sanity Recovery Rate |
| Faction | Huaxu |
| Affiliation | Hall of Ephemerality |
| Associated weapon | [Halcyon Gracefall](/weapons/halcyon-gracefall/) |
| Title | Silhouette Beneath Apricots |
| Birthplace | Huaxu |
| Birthday | September 1 |
| Voice actor (Chinese) | 柳知萧 |
| Voice actor (Japanese) | 南條愛乃 |
| Voice actor (English) | Crystal Yu |
| Voice actor (Korean) | 이다은 |
| Version added | 1.1 (2025-12-23) |
| How obtained | Free with “Secret Letter: Fushu” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Fushu: Profile](/profiles/fushu/) |

## Expedition traits

| Ascension stage at unlock (0 = initial) | Trait | Trait level |
| --- | --- | --- |
| 0 | Impression: Morality | 1 |
| 2 | Keen Insight | 1 |
| 4 | Keen Insight | 2 |

## Skill upgrade materials

Each upgrade cost applies separately to **Subcelestial Solace**, **Holistic Harmony** and **Archaeus Revival**.

| Upgrade order | Materials per skill |
| --- | --- |
| 1 | Coin ×1400, Stone Powder ×3, Insulation Coating ×1 |
| 2 | Coin ×2600, Stone Powder ×6, Insulation Coating ×2 |
| 3 | Coin ×3200, Stone Powder ×9, Insulation Coating ×3, Luno Memento ×4 |
| 4 | Coin ×7300, Stone Powder ×15, Insulation Coating ×5, Luno Memento ×6 |
| 5 | Coin ×9000, Stone Powder ×30, Insulation Coating ×10, Luno Memento ×8 |
| 6 | Coin ×30000, Luno Memento ×10, Filthoid Tentacle ×6, Ring of Chronal Reversion ×1 |
| 7 | Coin ×47000, Luno Memento ×10, Filthoid Tentacle ×8, Ring of Chronal Reversion ×1 |
| 8 | Coin ×90000, Filthoid Polymer ×1, Ring of Chronal Reversion ×2, Twilight Tread ×1 |
| 9 | Coin ×170000, Filthoid Polymer ×2, Ring of Chronal Reversion ×2, Twilight Tread ×1 |
| Total per skill | Coin ×360500, Stone Powder ×63, Insulation Coating ×21, Luno Memento ×38, Filthoid Tentacle ×14, Ring of Chronal Reversion ×6, Filthoid Polymer ×3, Twilight Tread ×2 |

## Skills

### Subcelestial Solace

Summon

> Summons 1 [Yunchi]. A maximum of 2 [Yunchi] can exist at the same time.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 50 | Skill Efficiency |  |  |
| Summon DMG |  | Skill Intensity | 15 | 1 |
| Summon Effect Radius | 10m | Skill Range |  |  |
| Summon Duration | 10s | Skill Duration |  |  |
| Summon Healing | 0.6%ATK+5 · 0.7%ATK+5 · 0.8%ATK+5 · 0.9%ATK+5 · 1%ATK+5 · 1.1%ATK+5 · 1.2%ATK+5 · 1.3%ATK+5 · 1.4%ATK+5 · 1.5%ATK+5 · 1.6%ATK+5 · 1.7%ATK+5 · 1.8%ATK+5 · 1.9%ATK+5 · 2%ATK+5 · 2.1%ATK+5 · 2.2%ATK+5 · 2.3%ATK+5 · 2.4%ATK+5 · 2.5%ATK+5 · 2.6%ATK+5 · 2.7%ATK+5 · 2.8%ATK+5 · 2.9%ATK+5 · 3%ATK+5 · 3.1%ATK+5 · 3.2%ATK+5 · 3.3%ATK+5 · 3.4%ATK+5 · 3.5%ATK+5 | Skill Intensity |  |  |
| Natural Sanity Recovery Rate | 12 |  |  |  |

**Summon: Yunchi**

> Inherits 100% of Fushu's stats and deals Hydro Damage to the nearest 5 enemies once every second.
>
> [Yunchi] restores HP and Sanity for nearby teammates once every 3s.

**Sub-skills** · Summon: Yunchi

### Holistic Harmony

Buff skill

> Deals Hydro Damage to nearby enemies. Grants the user an Ultra Shield and an ATK Speed Increase. Nearby allies receive an Ultra Shield and [Nine-Needle Therapy].

| Skill parameter | Values in data order | Affected by | Toughness Damage |
| --- | --- | --- | --- |
| Sanity Cost | 75 | Skill Efficiency |  |
| [Holistic Harmony] DMG |  | Skill Intensity | 100 |
| [Holistic Harmony] DMG Radius | 6m | Skill Range |  |
| Ultra Shield | 2.7%ATK+80 · 3.3%ATK+80 · 3.9%ATK+80 · 4.5%ATK+80 · 5.1%ATK+80 · 5.7%ATK+80 · 6.3%ATK+80 · 6.9%ATK+80 · 7.5%ATK+80 · 8.1%ATK+80 · 8.7%ATK+80 · 9.3%ATK+80 · 9.9%ATK+80 · 10.5%ATK+80 · 11.1%ATK+80 · 11.7%ATK+80 · 12.3%ATK+80 · 12.9%ATK+80 · 13.5%ATK+80 · 14.1%ATK+80 · 14.7%ATK+80 · 15.3%ATK+80 · 15.9%ATK+80 · 16.5%ATK+80 · 17.1%ATK+80 · 17.7%ATK+80 · 18.3%ATK+80 · 18.9%ATK+80 · 19.5%ATK+80 · 20.1%ATK+80 | Skill Intensity |  |
| ATK SPD Boost Duration | 12s | Skill Duration |  |
| [Nine-Needle Therapy]Skill Intensity Increase | 12%Skill Intensity · 14%Skill Intensity · 16%Skill Intensity · 18%Skill Intensity · 20%Skill Intensity · 22%Skill Intensity · 24%Skill Intensity · 26%Skill Intensity · 28%Skill Intensity · 30%Skill Intensity · 32%Skill Intensity · 34%Skill Intensity · 36%Skill Intensity · 38%Skill Intensity · 40%Skill Intensity · 42%Skill Intensity · 44%Skill Intensity · 46%Skill Intensity · 48%Skill Intensity · 50%Skill Intensity · 52%Skill Intensity · 54%Skill Intensity · 56%Skill Intensity · 58%Skill Intensity · 60%Skill Intensity · 62%Skill Intensity · 64%Skill Intensity · 66%Skill Intensity · 68%Skill Intensity · 70%Skill Intensity |  |  |
| [Nine-Needle Therapy]Duration | 12s | Skill Duration |  |

**Nine-Needle Therapy**

> Increases Skill Intensity by a percentage of [Fushu]'s Skill Intensity.

### Archaeus Revival

Passive

> Using a Combat or Ultimate Skill (by the user or nearby allies) grants 1 stack of Skill Speed Increase, up to 2 stacks. Remaining Time refreshes each time a new stack is gained.

| Skill parameter | Values in data order | Affected by |
| --- | --- | --- |
| Skill SPD Boost Duration | 6 | Skill Duration |

### Brimful of Vitality

Passive

> Increases Skill Intensity based on the number of [Yunchi] on the field.

| Skill parameter | Values in data order |
| --- | --- |
| Skill Intensity Boost | 33%×the amount of [Yunchi] |

### Meridian Synergy

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases Skill DMG for self and allies if 2 or more characters on the team share the same element.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | When Fushu or her nearby teammates are applied with [Nine-Needle Therapy], they ignore the target's DEF by 30% when dealing Skill DMG. |
| Intron 2 | Increases the maximum number of [Yunchi] allowed on the field at the same time to 3. |
| Intron 3 | [Subcelestial Solace] Level +2; [Archaeus Revival] Level +1. |
| Intron 4 | Increase the stack cap of [Archaeus Revival] to 3, and grants 12% Morale Boost per stack. |
| Intron 5 | [Holistic Harmony] Level +2; [Archaeus Revival] Level +1. |
| Intron 6 | During the ATK Speed boost effect granted by [Holistic Harmony], Fushu's melee normal attack deals 220% additional Hydro Damage. |

## Ascension

Ascension material sets 1 through 6 correspond to expedition trait stages 0 through 5, respectively.

| Set | Materials |
| --- | --- |
| 1 | Coin ×5200, Stone Powder ×10, Azure Pearl ×5 |
| 2 | Coin ×10400, Insulation Coating ×5, Humectant ×7 |
| 3 | Coin ×16300, Insulation Coating ×10, Humectant ×15 |
| 4 | Coin ×34700, Insulation Coating ×20, Water Purifier ×6 |
| 5 | Coin ×81600, Insulation Coating ×40, Water Purifier ×12 |
| 6 | Coin ×243000, Insulation Coating ×80, Water Purifier ×25 |
| Total | Coin ×391200, Stone Powder ×10, Azure Pearl ×5, Insulation Coating ×155, Humectant ×22, Water Purifier ×43 |
