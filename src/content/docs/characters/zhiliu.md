---
title: "Zhiliu"
description: "Zhiliu is an Electro character using the Greatsword and Dual Pistols, added in version 1.2."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Zhiliu is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2026-02-10"
aliases:
  - "止流"
  - "シリュウ"
  - "지류"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-zl.webp
sources:
  - title: "The Wind Awakening, Part Ⅱ – Update Notes"
    url: https://store.steampowered.com/news/app/3950020/view/1823825466499058
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
  - title: "Client data, weapons (weapon.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/weapon.data.ts
---

![Zhiliu](/art/characters/zhiliu.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Electro |
| Weapon proficiency | Greatsword, Dual Pistols |
| Roles | DPS |
| Combat tags | Skill DMG Dealt |
| Faction | Huaxu |
| Affiliation | EverSpring |
| Associated weapon | [Eternal Farewell](/weapons/eternal-farewell/) |
| Title | Confluence of Kairos |
| Birthplace | Huaxu |
| Birthday | December 19 |
| Voice actor (Chinese) | 钟可 |
| Voice actor (Japanese) | 沢城みゆき |
| Voice actor (English) | Quanna Luo Masterson |
| Voice actor (Korean) | 강시현 |
| Version added | 1.2 (2026-02-10) |
| How obtained | Free with “Secret Letter: Zhiliu” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Zhiliu: Profile](/profiles/zhiliu/) |

## Expedition traits

| Ascension stage at unlock (0 = initial) | Trait | Trait level |
| --- | --- | --- |
| 0 | Impression: Wisdom | 1 |
| 2 | Gleaner | 1 |
| 4 | Astute Mind | 1 |

## Skill upgrade materials

Each upgrade cost applies separately to **Celestial Revelation**, **Heaven-Earth Divination** and **Talismans Coalescence**.

| Upgrade order | Materials per skill |
| --- | --- |
| 1 | Coin ×1400, Chain ×3, Vehicle Armour ×1 |
| 2 | Coin ×2600, Chain ×6, Vehicle Armour ×2 |
| 3 | Coin ×3200, Chain ×9, Vehicle Armour ×3, Luno Memento ×4 |
| 4 | Coin ×7300, Chain ×15, Vehicle Armour ×5, Luno Memento ×6 |
| 5 | Coin ×9000, Chain ×30, Vehicle Armour ×10, Luno Memento ×8 |
| 6 | Coin ×30000, Luno Memento ×10, Sacred Candle ×6, Ring of Justice Rekindled ×1 |
| 7 | Coin ×47000, Luno Memento ×10, Sacred Candle ×8, Ring of Justice Rekindled ×1 |
| 8 | Coin ×90000, Serum Syringe ×1, Ring of Justice Rekindled ×2, Twilight Tread ×1 |
| 9 | Coin ×170000, Serum Syringe ×2, Ring of Justice Rekindled ×2, Twilight Tread ×1 |
| Total per skill | Coin ×360500, Chain ×63, Vehicle Armour ×21, Luno Memento ×38, Sacred Candle ×14, Ring of Justice Rekindled ×6, Serum Syringe ×3, Twilight Tread ×2 |

## Skills

### Celestial Revelation

Damage skill

> Press:
>
> Zhiliu uses [Celestial Revelation: Zhen], dealing Electro Damage to enemies within range, which grants Zhiliu 1 [Talisman: Zhen].
>
> Hold:
>
> Zhiliu uses [Celestial Revelation: Xun], dealing Electro Damage to enemies within range, which grants Zhiliu Ultra Shield and 1 [Talisman: Xun].

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 15 | Skill Efficiency |  |  |
| [Celestial Revelation: Zhen] DMG |  | Skill Intensity | 100 | 40 |
| [Celestial Revelation: Zhen] DMG Radius | 6m | Skill Range |  |  |
| [Celestial Revelation: Xun] DMG |  | Skill Intensity | 100 | 82 |
| [Celestial Revelation: Xun] DMG Radius | 6m | Skill Range |  |  |
| [Celestial Revelation: Xun] Ultra Shield | 4%Max Shield | Skill Intensity |  |  |

### Heaven-Earth Divination

Damage skill

> When the user holds fewer than 2 [Talismans], deals Electro Damage to enemies within range.
>
> When the user holds 2 [Talismans], this skill transforms based on the combination.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| [Heaven-Earth Divination] Sanity Cost | 20 | Skill Efficiency |  |  |
| [Thunder's Oracle Peal] Sanity Cost | 45 | Skill Efficiency |  |  |
| [Myriad Things Thrive] Sanity Cost | 60 | Skill Efficiency |  |  |
| [Fortune's Clarity] Sanity Cost | 30 | Skill Efficiency |  |  |
| [Heaven-Earth Divination] DMG |  | Skill Intensity | 100 | 89 |
| [Heaven-Earth Divination] DMG Radius | 10m | Skill Range |  |  |
| [Thunder's Oracle Peal] DMG |  | Skill Intensity | 100 | 90 |
| [Thunder's Oracle Peal] DMG Range | 12m×6m | Skill Range |  |  |
| [Myriad Things Thrive] DMG | 473%×3+1420% · 578%×3+1735% · 683%×3+2050% · 788%×3+2365% · 893%×3+2680% · 998%×3+2995% · 1103%×3+3310% · 1208%×3+3625% · 1313%×3+3940% · 1418%×3+4255% · 1523%×3+4570% · 1628%×3+4885% · 1733%×3+5200% · 1838%×3+5515% · 1943%×3+5830% · 2048%×3+6145% · 2153%×3+6460% · 2258%×3+6775% · 2363%×3+7090% · 2468%×3+7405% · 2573%×3+7720% · 2678%×3+8035% · 2783%×3+8350% · 2888%×3+8665% · 2993%×3+8980% · 3098%×3+9295% · 3203%×3+9610% · 3308%×3+9925% · 3413%×3+10240% · 3518%×3+10555% | Skill Intensity | 100 | 25 |
| [Myriad Things Thrive] DMG Radius | 10m | Skill Range |  |  |
| [Four Realms Align] Radius | 20m | Skill Range |  |  |
| [Four Realms Align] Duration | 24s | Skill Duration |  |  |
| [Zhen-Xun Convergence] DMG |  | Skill Intensity | 100 | 12 |
| [Zhen-Xun Convergence] DMG Radius | 6m | Skill Range |  |  |
| [Fortune's Clarity] DMG |  | Skill Intensity | 25 | 105 |
| [Fortune's Clarity] DMG Radius | 6m | Skill Range |  |  |
| [Fortune's Clarity] Duration | 24s | Skill Duration |  |  |

**Thunder's Oracle Peal**

> When Zhiliu has 2 [Talismans: Zhen], [Heaven-Earth Divination] is replaced with [Thunder's Oracle Peal].
>
> [Thunder's Oracle Peal]: Consumes all [Talismans], dealing Electro Damage to enemies in a straight line ahead.

**Myriad Things Thrive**

> When holding 1 [Talisman: Zhen] and 1 [Talisman: Xun], replaces [Heaven-Earth Divination] with this skill.
>
> Removes all [Talismans]. Deals DoT to enemies in a forward area, then creates a [Four Realms Align] field at their location. Every 3s, targets up to 5 enemies within the field to creates a [Zhen-Xun Convergence] at their location, dealing Electro AoE Damage.

**Fortune's Clarity**

> When Zhiliu has 2 [Talismans: Xun], [Heaven-Earth Divination] is replaced with [Fortune's Clarity].
>
> [Fortune's Clarity]: Consumes all [Talismans] to deal Electro Damage to enemies within range and increase Zhiliu's Skill DMG.

**Sub-skills** · Thunder's Oracle Peal, Myriad Things Thrive, Fortune's Clarity

### Talismans Coalescence

Passive

> Obtains [Talismans] through [Celestial Revelation], up to 2 [Talismans]. When the number of [Talismans] exceeds the limit, the earliest obtained [Talisman] will be removed.
>
> When consuming [Talisman] after using [Thunder's Oracle Peal], [Myriad Things Thrive], or [Fortune's Clarity], each [Talisman] has a chance to be retained based on Zhiliu's Melee Weapon Trigger Probability.

| Skill parameter | Values in data order |
| --- | --- |
| Effect Trigger Probability | 14%+50%×Melee Weapon Trigger Probability · 18%+50%×Melee Weapon Trigger Probability · 22%+50%×Melee Weapon Trigger Probability · 26%+50%×Melee Weapon Trigger Probability · 30%+50%×Melee Weapon Trigger Probability · 34%+50%×Melee Weapon Trigger Probability · 38%+50%×Melee Weapon Trigger Probability · 42%+50%×Melee Weapon Trigger Probability · 46%+50%×Melee Weapon Trigger Probability · 50%+50%×Melee Weapon Trigger Probability · 54%+50%×Melee Weapon Trigger Probability · 58%+50%×Melee Weapon Trigger Probability · 62%+50%×Melee Weapon Trigger Probability · 66%+50%×Melee Weapon Trigger Probability · 70%+50%×Melee Weapon Trigger Probability · 74%+50%×Melee Weapon Trigger Probability · 78%+50%×Melee Weapon Trigger Probability · 82%+50%×Melee Weapon Trigger Probability · 86%+50%×Melee Weapon Trigger Probability · 90%+50%×Melee Weapon Trigger Probability · 94%+50%×Melee Weapon Trigger Probability · 98%+50%×Melee Weapon Trigger Probability · 100%+50%×Melee Weapon Trigger Probability · 100%+50%×Melee Weapon Trigger Probability · 100%+50%×Melee Weapon Trigger Probability · 100%+50%×Melee Weapon Trigger Probability · 100%+50%×Melee Weapon Trigger Probability · 100%+50%×Melee Weapon Trigger Probability · 100%+50%×Melee Weapon Trigger Probability · 100%+50%×Melee Weapon Trigger Probability |

### Xiangshen

Passive

> Grants 1 stack of Morale when the user or any ally deals Electro Skill DMG (up to 20 stacks).

| Skill parameter | Values in data order | Affected by |
| --- | --- | --- |
| Duration | 10s | Skill Duration |

### Divine Retribution

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases ATK for self and Electro allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | Casting [Thunder's Oracle Peal] causes [Four Realms Align] to trigger [Zhen-Xun Convergence] one additional time, each [Zhen-Xun Convergence] bolt dealing 60% of the base damage. |
| Intron 2 | Empowers [Myriad Things Thrive] with alternate trigger effects. Tap: [Zhen-Xun Convergence] targets up to 8 enemies. Hold: [Four Realms Align] persists for the rest of the battle, consuming 6 Sanity per second; ends when Sanity reaches 0 or upon casting a skill or using a weapon. |
| Intron 3 | [Celestial Revelation] Level +2, [Talismans Coalescence] Level +1. |
| Intron 4 | When excess Sanity Recovery overflows, grants 1 stack of +16% ATK Boost for 16s for self and allies, stacking up to 5 times. |
| Intron 5 | [Heaven-Earth Divination] Level +2, [Talismans Coalescence] Level +1. |
| Intron 6 | When within [Four Realms Align]'s range, increases Zhiliu's PEN stats by 40%, and gains Skill DMG Boost from [Fortune's Clarity]. |
| Intron 7 | Consecutively using the same Combat Skill or Ultimate Skill grants 1 stack of [Hexagram]. Each stack grants +6% Skill Speed and causes Skill DMG to ignore 6% of the target's DEF for 10s, stacking up to 5 times.<br>At max [Hexagram] stacks, the duration of [Four Realms Align] is paused. [Zhen-Xun Convergence] consumes 1 stacks of [Electro Disruption] from the target when dealing damage to increase its DMG multiplier by [600% × Overflow Intensity]. |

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
