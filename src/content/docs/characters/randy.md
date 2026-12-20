---
title: "Randy"
description: "Randy is an Electro character using the Sword and Pistol, added in version 1.0."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Randy is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2025-10-28"
aliases:
  - "蘭迪"
  - "兰迪"
  - "ランディー"
  - "랜디"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-ld.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![Randy](/art/characters/randy.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Electro |
| Weapon proficiency | Sword, Pistol |
| Roles | Support |
| Combat tags | DEF, Shield |
| Faction | The Hyperborean Empire |
| Affiliation | The 13th Legion |
| Title | Savvy Slacker |
| Birthplace | The Hyperborean Empire |
| Birthday | March 14 |
| Voice actor (Chinese) | 杨昕燃 |
| Voice actor (Japanese) | 小野賢章 |
| Voice actor (English) | James Macnaughton |
| Voice actor (Korean) | 남도형 |
| Version added | 1.0 (2025-10-28) |
| How obtained | Free with “Secret Letter: Randy” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Randy: Profile](/profiles/randy/) |

## Expedition traits

| Ascension stage at unlock (0 = initial) | Trait | Trait level |
| --- | --- | --- |
| 0 | Adventurer | 1 |
| 2 | Impression: Wisdom | 1 |
| 4 | Keen Insight | 1 |

## Skill upgrade materials

Each upgrade cost applies separately to **Legitimate Slackness**, **Special Gift** and **Shared Shield**.

| Upgrade order | Materials per skill |
| --- | --- |
| 1 | Coin ×1120, Chain ×3, Vehicle Armour ×1 |
| 2 | Coin ×2080, Chain ×6, Vehicle Armour ×2 |
| 3 | Coin ×2560, Chain ×9, Vehicle Armour ×3, Luno Memento ×4 |
| 4 | Coin ×5840, Chain ×15, Vehicle Armour ×5, Luno Memento ×6 |
| 5 | Coin ×7200, Chain ×30, Vehicle Armour ×10, Luno Memento ×8 |
| 6 | Coin ×24000, Luno Memento ×10, Sacred Candle ×6, Ring of Severed Fear ×1 |
| 7 | Coin ×37600, Luno Memento ×10, Sacred Candle ×8, Ring of Severed Fear ×1 |
| 8 | Coin ×72000, Serum Syringe ×1, Ring of Severed Fear ×2, Twilight Tread ×1 |
| 9 | Coin ×136000, Serum Syringe ×2, Ring of Severed Fear ×2, Twilight Tread ×1 |
| Total per skill | Coin ×288400, Chain ×63, Vehicle Armour ×21, Luno Memento ×38, Sacred Candle ×14, Ring of Severed Fear ×6, Serum Syringe ×3, Twilight Tread ×2 |

## Skills

### Legitimate Slackness

DEF

> Deploys a [Barrier] in front of Randy and deals Electro Damage to nearby enemies.
>
> [Barrier] consumes Sanity over time, during which Randy cannot move or use any weapon and is immune to Hitstun when taking damage. [Barrier] inflicts [Overwork Grudge] on nearby enemies.
>
> When this skill is used again, the [Barrier] is retracted.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 30 | Skill Efficiency |  |  |
| Sanity Cost per second | 5 | Skill Efficiency, Skill Duration |  |  |
| DMG | 42%DEF+17 · 50%DEF+22 · 58%DEF+27 · 66%DEF+32 · 74%DEF+37 · 82%DEF+42 · 90%DEF+47 · 98%DEF+52 · 106%DEF+57 · 114%DEF+62 · 122%DEF+67 · 130%DEF+72 · 138%DEF+77 · 146%DEF+82 · 154%DEF+87 · 162%DEF+92 · 170%DEF+97 · 178%DEF+102 · 186%DEF+107 · 194%DEF+112 · 202%DEF+117 · 210%DEF+122 · 218%DEF+127 · 226%DEF+132 · 234%DEF+137 · 242%DEF+142 · 250%DEF+147 · 258%DEF+152 · 266%DEF+157 · 274%DEF+162 | Skill Intensity | 100 | 46 |
| Effect Radius | 10m | Skill Range |  |  |
| [Overwork Grudge]ATK Reduced | 15% |  |  |  |
| [Overwork Grudge]Periodic Damage | 23%DEF · 29%DEF · 35%DEF · 41%DEF · 47%DEF · 53%DEF · 59%DEF · 65%DEF · 71%DEF · 77%DEF · 83%DEF · 89%DEF · 95%DEF · 101%DEF · 107%DEF · 113%DEF · 119%DEF · 125%DEF · 131%DEF · 137%DEF · 143%DEF · 149%DEF · 155%DEF · 161%DEF · 167%DEF · 173%DEF · 179%DEF · 185%DEF · 191%DEF · 197%DEF | Skill Intensity |  |  |

**Barrier**

> [Barrier] blocks frontal projectiles and absorbs their damage, and expires once it has absorbed damage equivalent to 100% of Randy's Max HP.

**Overwork Grudge**

> Decreases ATK, and deals Electro Damage once every 2s.

**Sub-skills** · Barrier

### Special Gift

Damage skill

> Throws 1 [Bespoke Shield] forward, triggering [Impact] once when it halts. While active on the battlefield, [Bespoke Shield] triggers [Impact] every 3s.
>
> [Impact] deals damage only to Shields, based on Randy's DEF, and grants an Ultra Shield based on Randy's DEF to Randy and allies. For targets with 0 Shield, [Impact] paralyses them.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 30 | Skill Efficiency |  |  |
| [Impact]Damage | 119%DEF+30 · 144%DEF+37 · 169%DEF+44 · 194%DEF+51 · 219%DEF+58 · 244%DEF+65 · 269%DEF+72 · 294%DEF+79 · 319%DEF+86 · 344%DEF+93 · 369%DEF+100 · 394%DEF+107 · 419%DEF+114 · 444%DEF+121 · 469%DEF+128 · 494%DEF+135 · 519%DEF+142 · 544%DEF+149 · 569%DEF+156 · 594%DEF+163 · 619%DEF+170 · 644%DEF+177 · 669%DEF+184 · 694%DEF+191 · 719%DEF+198 · 744%DEF+205 · 769%DEF+212 · 794%DEF+219 · 819%DEF+226 · 844%DEF+233 | Skill Intensity | 100 | 16 |
| [Impact]Grants Ultra Shield | 0.37%DEF+10 · 0.44%DEF+10 · 0.51%DEF+10 · 0.58%DEF+10 · 0.65%DEF+10 · 0.72%DEF+10 · 0.79%DEF+10 · 0.86%DEF+10 · 0.93%DEF+10 · 1%DEF+10 · 1.07%DEF+10 · 1.14%DEF+10 · 1.21%DEF+10 · 1.28%DEF+10 · 1.35%DEF+10 · 1.42%DEF+10 · 1.49%DEF+10 · 1.56%DEF+10 · 1.63%DEF+10 · 1.7%DEF+10 · 1.77%DEF+10 · 1.84%DEF+10 · 1.91%DEF+10 · 1.98%DEF+10 · 2.05%DEF+10 · 2.12%DEF+10 · 2.19%DEF+10 · 2.26%DEF+10 · 2.33%DEF+10 · 2.4%DEF+10 | Skill Intensity |  |  |
| [Bespoke Shield] Duration | 12 | Skill Duration |  |  |
| Paralysis Duration | 2 |  |  |  |
| Effect Radius | 6m | Skill Range |  |  |

### Shared Shield

Passive

> When Randy successfully grants an Ultra Shield to a teammate, applies 1 stack that increases their DEF based on Randy's DEF to them, up to 10 stacks.

| Skill parameter | Values in data order | Affected by |
| --- | --- | --- |
| DEF Boost per stack | 0.37%DEF · 0.44%DEF · 0.51%DEF · 0.58%DEF · 0.65%DEF · 0.72%DEF · 0.79%DEF · 0.86%DEF · 0.93%DEF · 1%DEF · 1.07%DEF · 1.14%DEF · 1.21%DEF · 1.28%DEF · 1.35%DEF · 1.42%DEF · 1.49%DEF · 1.56%DEF · 1.63%DEF · 1.7%DEF · 1.77%DEF · 1.84%DEF · 1.91%DEF · 1.98%DEF · 2.05%DEF · 2.12%DEF · 2.19%DEF · 2.26%DEF · 2.33%DEF · 2.4%DEF |  |
| DEF Boost Cap per stack | 20 |  |
| Duration | 10 | Skill Duration |

### Well-Deserved Break

Passive

> Once [Barrier] has absorbed damage equivalent to 70% of Randy's Max HP, consumes Sanity to reset the [Barrier] and deals the same barrier deployment damage of [Legitimate Slackness] 1 time.

| Skill parameter | Values in data order | Affected by |
| --- | --- | --- |
| Sanity Cost | 20 | Skill Efficiency |

### Holdfast

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases DEF for self and allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | When [Barrier] absorbs damage from projectiles, inflicts 1 stack of [Overwork Grudge] on the attacker for 3s, up to 2 stacks. [Overwork Grudge] is only stackable in this way. |
| Intron 2 | Each Randy's level increases his Ultra Shield cap by 50 points. |
| Intron 3 | [Legitimate Slackness] Level +2; [Shared Shield] Level +1. |
| Intron 4 | Target hit by [Impact] immediately takes the damage of [Overwork Grudge] inflicted on the target 1 time. |
| Intron 5 | [Special Gift] Level +2; [Shared Shield] Level +1. |
| Intron 6 | When [Impact] hits a target, it also deals additional Electro DMG equal to 1200% of Randy's [Shield points + Ultra Shield points]. |

## Ascension

Ascension material sets 1 through 6 correspond to expedition trait stages 0 through 5, respectively.

| Set | Materials |
| --- | --- |
| 1 | Coin ×4160, Chain ×10, Lightning Rod ×5 |
| 2 | Coin ×8320, Vehicle Armour ×5, Stormfall Jade ×7 |
| 3 | Coin ×13040, Vehicle Armour ×10, Stormfall Jade ×15 |
| 4 | Coin ×27760, Vehicle Armour ×20, Golden Wool ×6 |
| 5 | Coin ×65280, Vehicle Armour ×40, Golden Wool ×12 |
| 6 | Coin ×194400, Vehicle Armour ×80, Golden Wool ×25 |
| Total | Coin ×312960, Chain ×10, Lightning Rod ×5, Vehicle Armour ×155, Stormfall Jade ×22, Golden Wool ×43 |
