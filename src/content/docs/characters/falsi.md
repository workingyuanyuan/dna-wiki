---
title: "Falsi"
description: "Falsi is a Pyro character using the Dual Blades and Dual Pistols, added in version 1.6."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Falsi is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2026-09-08"
aliases:
  - "法露茜"
  - "フォルス"
  - "펄시"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-falsi.webp
sources:
  - title: "[Paradise's 22nd White Bunny] Version Update Notes"
    url: https://store.steampowered.com/news/app/3950020/view/1842846814454653
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
  - title: "Client data, weapons (weapon.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/weapon.data.ts
---

![Falsi](/art/characters/falsi.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Pyro |
| Weapon proficiency | Dual Blades, Dual Pistols |
| Roles | DPS |
| Combat tags | Skill DMG Dealt |
| Faction | The Hyperborean Empire |
| Affiliation | The 13th Legion |
| Associated weapon | [Stifled Howl](/weapons/stifled-howl/) |
| Title | A Heart Tempered into a Blade |
| Birthplace | The Hyperborean Empire |
| Birthday | December 2 |
| Voice actor (Chinese) | 施燕燕 |
| Voice actor (Japanese) | 今井麻美 |
| Voice actor (English) | Rae Lim |
| Voice actor (Korean) | 민아 |
| Version added | 1.6 (2026-09-08) |
| How obtained | Free with “Secret Letter: Falsi” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Falsi: Profile](/profiles/falsi/) |

## Expedition traits

| Ascension stage at unlock (0 = initial) | Trait | Trait level |
| --- | --- | --- |
| 0 | Gleaner | 1 |
| 2 | Impression: Empathy | 1 |
| 4 | Fortune Favour | 1 |

## Skill upgrade materials

Each upgrade cost applies separately to **Nightmeld**, **Abyss Descent** and **Awakening**.

| Upgrade order | Materials per skill |
| --- | --- |
| 1 | Coin ×1120, Damaged Sal Volatile ×3, Fuel Reagent ×1 |
| 2 | Coin ×2080, Damaged Sal Volatile ×6, Fuel Reagent ×2 |
| 3 | Coin ×2560, Damaged Sal Volatile ×9, Fuel Reagent ×3, Luno Memento ×4 |
| 4 | Coin ×5840, Damaged Sal Volatile ×15, Fuel Reagent ×5, Luno Memento ×6 |
| 5 | Coin ×7200, Damaged Sal Volatile ×30, Fuel Reagent ×10, Luno Memento ×8 |
| 6 | Coin ×24000, Luno Memento ×10, Sacred Candle ×6, Ring of Escaped Entropy ×1 |
| 7 | Coin ×37600, Luno Memento ×10, Sacred Candle ×8, Ring of Escaped Entropy ×1 |
| 8 | Coin ×72000, Serum Syringe ×1, Ring of Escaped Entropy ×2, Twilight Tread ×1 |
| 9 | Coin ×136000, Serum Syringe ×2, Ring of Escaped Entropy ×2, Twilight Tread ×1 |
| Total per skill | Coin ×288400, Damaged Sal Volatile ×63, Fuel Reagent ×21, Luno Memento ×38, Sacred Candle ×14, Ring of Escaped Entropy ×6, Serum Syringe ×3, Twilight Tread ×2 |

## Skills

### Nightmeld

Buff skill

> Falsi enters [Ambush]. Sanity is continuously consumed while the state is active, and [Ambush] ends when Sanity reaches 0.
>
> While [Ambush] is active, this skill is replaced by [Shadowpierce], which deals 1 instance of Pyro Damage to enemies ahead.

| Skill parameter | Values in data order | Affected by | Toughness Damage |
| --- | --- | --- | --- |
| Sanity Cost | 10 | Skill Efficiency |  |
| Sanity Cost per second | 10 | Skill Efficiency, Skill Duration |  |
| [Shadowpierce] Damage | 55%Max HP · 67%Max HP · 79%Max HP · 91%Max HP · 103%Max HP · 115%Max HP · 127%Max HP · 139%Max HP · 151%Max HP · 163%Max HP · 175%Max HP · 187%Max HP · 199%Max HP · 211%Max HP · 223%Max HP · 235%Max HP · 247%Max HP · 259%Max HP · 271%Max HP · 283%Max HP · 295%Max HP · 307%Max HP · 319%Max HP · 331%Max HP · 343%Max HP · 355%Max HP · 367%Max HP · 379%Max HP · 391%Max HP · 403%Max HP | Skill Intensity | 35 |
| [Shadowstrike] Damage | 212%Max HP · 260%Max HP · 308%Max HP · 356%Max HP · 404%Max HP · 452%Max HP · 500%Max HP · 548%Max HP · 596%Max HP · 644%Max HP · 692%Max HP · 740%Max HP · 788%Max HP · 836%Max HP · 884%Max HP · 932%Max HP · 980%Max HP · 1028%Max HP · 1076%Max HP · 1124%Max HP · 1172%Max HP · 1220%Max HP · 1268%Max HP · 1316%Max HP · 1364%Max HP · 1412%Max HP · 1460%Max HP · 1508%Max HP · 1556%Max HP · 1604%Max HP | Skill Intensity | 35 |

**Ambush**

> While [Ambush] is active, Falsi cannot be detected by enemies, gains increased Movement Speed, and does not exit [Ambush] upon taking damage.

**Sub-skills** · Ambush

### Abyss Descent

Damage skill

> Falsi marks up to 5 enemies as [Execution Targets] and enters [Executioner]. Extreme-threat enemies are prioritised.

| Skill parameter | Values in data order | Affected by | Toughness Damage |
| --- | --- | --- | --- |
| Sanity Cost | 50 | Skill Efficiency |  |
| [Shadowstrike] Sanity Cost | 20 | Skill Efficiency |  |
| [Executioner] Duration | 20s | Skill Duration |  |
| ATK Cost per conversion reduced | 100 |  |  |
| Max HP Gain per conversion increased | 1000 |  |  |
| DMG | 109%Max HP · 133%Max HP · 157%Max HP · 181%Max HP · 205%Max HP · 229%Max HP · 253%Max HP · 277%Max HP · 301%Max HP · 325%Max HP · 349%Max HP · 373%Max HP · 397%Max HP · 421%Max HP · 445%Max HP · 469%Max HP · 493%Max HP · 517%Max HP · 541%Max HP · 565%Max HP · 589%Max HP · 613%Max HP · 637%Max HP · 661%Max HP · 685%Max HP · 709%Max HP · 733%Max HP · 757%Max HP · 781%Max HP · 805%Max HP | Skill Intensity | 30 |
| Overflow Damage | 16%Max HP · 19%Max HP · 22%Max HP · 25%Max HP · 28%Max HP · 31%Max HP · 34%Max HP · 37%Max HP · 40%Max HP · 43%Max HP · 46%Max HP · 49%Max HP · 52%Max HP · 55%Max HP · 58%Max HP · 61%Max HP · 64%Max HP · 67%Max HP · 70%Max HP · 73%Max HP · 76%Max HP · 79%Max HP · 82%Max HP · 85%Max HP · 88%Max HP · 91%Max HP · 94%Max HP · 97%Max HP · 100%Max HP · 103%Max HP | Skill Intensity, Overflow Intensity |  |
| Bonus Damage | 4%Max HP · 5%Max HP · 6%Max HP · 7%Max HP · 8%Max HP · 9%Max HP · 10%Max HP · 11%Max HP · 12%Max HP · 13%Max HP · 14%Max HP · 15%Max HP · 16%Max HP · 17%Max HP · 18%Max HP · 19%Max HP · 20%Max HP · 21%Max HP · 22%Max HP · 23%Max HP · 24%Max HP · 25%Max HP · 26%Max HP · 27%Max HP · 28%Max HP · 29%Max HP · 30%Max HP · 31%Max HP · 32%Max HP · 33%Max HP | Skill Intensity, Overflow Intensity |  |

**Executioner**

> While in [Executioner], increases [Resolve], and [Nightmeld] is replaced by [Shadowstrike]. Every 3s, converts a portion of ATK into Max HP.
>
> While in [Executioner], when dealing DMG with Dual Blades, if it is not Additional DMG, consumes 5% Max HP to deal additional DMG based on Max HP. This DMG is guaranteed to trigger its Bonus Effect.
>
> The HP cost is deducted over 5s, down to a minimum of 30% Max HP.

**Shadowstrike**

> Falsi dashes through enemies ahead, dealing Pyro Damage.

**Execution Target**

> When marked, the target takes 1 instance of Overflow Damage from Falsi and gains 1 stack of [Pyro Disruption].
>
> Falsi deals increased damage to [Execution Targets]. If an [Execution Target] dies while Falsi is in [Executioner], a new one is selected.

### Awakening

Passive

> When Falsi loses HP, she gains the same amount of [Conviction], up to 100,000.
>
> [Shadowstrike] consumes [Conviction] to increase its damage multiplier.

| Skill parameter | Values in data order |
| --- | --- |
| Minimum [Conviction] Required | 15000 |
| [Shadowstrike] Damage Multiplier increased | 646%Max HP · 789%Max HP · 932%Max HP · 1075%Max HP · 1218%Max HP · 1361%Max HP · 1504%Max HP · 1647%Max HP · 1790%Max HP · 1933%Max HP · 2076%Max HP · 2219%Max HP · 2362%Max HP · 2505%Max HP · 2648%Max HP · 2791%Max HP · 2934%Max HP · 3077%Max HP · 3220%Max HP · 3363%Max HP · 3506%Max HP · 3649%Max HP · 3792%Max HP · 3935%Max HP · 4078%Max HP · 4221%Max HP · 4364%Max HP · 4507%Max HP · 4650%Max HP · 4793%Max HP |

### Bloodbath

Passive

> When an [Execution Target] is hit by [Shadowstrike], Falsi consumes 3 stacks of [Pyro Disruption] to trigger an instance of Pyro AoE DMG and restore HP.

| Skill parameter | Values in data order | Affected by | Toughness Damage |
| --- | --- | --- | --- |
| DMG | 660%Max HP | Skill Intensity | 20 |
| Healing | 50%Max HP |  |  |

### Novelty

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases Skill DMG for the user and allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | While [Executioner] is active, the interval between ATK-to-Max-HP conversions is reduced by 50%. |
| Intron 2 | When [Shadowstrike] is cast while only 1 [Execution Target] is present, damage dealt to that target increases by 100%. |
| Intron 3 | [Nightmeld] Lv. +2; [Awakening] Lv. +1. |
| Intron 4 | Consuming 3 stacks of [Pyro Disruption] with [Shadowstrike] extends [Executioner]'s duration by 5s and grants 15% [Resolve] for 5s. |
| Intron 5 | [Abyss Descent] Lv. +2; [Awakening] Lv. +1. |
| Intron 6 | [Executioner] grants 50% PEN Stats while active. |

## Ascension

Ascension material sets 1 through 6 correspond to expedition trait stages 0 through 5, respectively.

| Set | Materials |
| --- | --- |
| 1 | Coin ×4160, Damaged Sal Volatile ×10, Flame Lizard Scale ×5 |
| 2 | Coin ×8320, Fuel Reagent ×5, Everbright Flame ×7 |
| 3 | Coin ×13040, Fuel Reagent ×10, Everbright Flame ×15 |
| 4 | Coin ×27760, Fuel Reagent ×20, Fire-Tempered Shackles ×6 |
| 5 | Coin ×65280, Fuel Reagent ×40, Fire-Tempered Shackles ×12 |
| 6 | Coin ×194400, Fuel Reagent ×80, Fire-Tempered Shackles ×25 |
| Total | Coin ×312960, Damaged Sal Volatile ×10, Flame Lizard Scale ×5, Fuel Reagent ×155, Everbright Flame ×22, Fire-Tempered Shackles ×43 |
