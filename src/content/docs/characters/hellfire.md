---
title: "Hellfire"
description: "Hellfire is a Pyro character using the Greatsword and Grenade Launcher, added in version 1.0."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Hellfire is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2025-10-28"
aliases:
  - "海爾法"
  - "海尔法"
  - "ヘルファイア"
  - "헬파이어"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-hef.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![Hellfire](/art/characters/hellfire.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Pyro |
| Weapon proficiency | Greatsword, Grenade Launcher |
| Roles | DPS |
| Combat tags | Max HP, Skill DMG Dealt |
| Faction | The Hyperborean Empire |
| Affiliation | Imperial Military Prison |
| Title | Inferno Penitentiary |
| Birthplace | The Hyperborean Empire |
| Birthday | August 18 |
| Voice actor (Chinese) | 云鹤追 |
| Voice actor (Japanese) | 小清水亜美 |
| Voice actor (English) | Gabrielle Nellis-Pain |
| Voice actor (Korean) | 김보나 |
| Version added | 1.0 (2025-10-28) |
| How obtained | Free with “Secret Letter: Hellfire” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Hellfire: Profile](/profiles/hellfire/) |

## Expedition traits

| Ascension stage at unlock (0 = initial) | Trait | Trait level |
| --- | --- | --- |
| 0 | Geologist | 1 |
| 2 | Impression: Morality | 1 |
| 4 | Rapt Attention | 1 |

## Skill upgrade materials

Each upgrade cost applies separately to **Raging Inferno**, **Cage of Despair** and **Retributive Resolve**.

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

### Raging Inferno

Buff skill

> Enters [Retribution] state.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 75 | Skill Efficiency |  |  |
| [Retribution]Duration | 15s | Skill Duration |  |  |
| [Retribution]Periodic Damage | 24%Max HP · 28%Max HP · 32%Max HP · 36%Max HP · 40%Max HP · 44%Max HP · 48%Max HP · 52%Max HP · 56%Max HP · 60%Max HP · 64%Max HP · 68%Max HP · 72%Max HP · 76%Max HP · 80%Max HP · 84%Max HP · 88%Max HP · 92%Max HP · 96%Max HP · 100%Max HP · 104%Max HP · 108%Max HP · 112%Max HP · 116%Max HP · 120%Max HP · 124%Max HP · 128%Max HP · 132%Max HP · 136%Max HP · 140%Max HP | Skill Intensity |  |  |
| [Retribution]Periodic Damage Radius | 10m | Skill Range |  |  |
| [Puncture Retribution]Damage | 36%Max HP+128 · 45%Max HP+155 · 54%Max HP+182 · 63%Max HP+209 · 72%Max HP+236 · 81%Max HP+263 · 90%Max HP+290 · 99%Max HP+317 · 108%Max HP+344 · 117%Max HP+371 · 126%Max HP+398 · 135%Max HP+425 · 144%Max HP+452 · 153%Max HP+479 · 162%Max HP+506 · 171%Max HP+533 · 180%Max HP+560 · 189%Max HP+587 · 198%Max HP+614 · 207%Max HP+641 · 216%Max HP+668 · 225%Max HP+695 · 234%Max HP+722 · 243%Max HP+749 · 252%Max HP+776 · 261%Max HP+803 · 270%Max HP+830 · 279%Max HP+857 · 288%Max HP+884 · 297%Max HP+911 | Skill Intensity | 10 | 23 |
| [Puncture Retribution]Damage Radius | 6m | Skill Range |  |  |
| [Retribution]Duration Extension | 1s | Skill Duration |  |  |

**Retribution**

> Deals Pyro Damage to nearby enemies once every 2s.
>
> If Hellfire takes damage during [Retribution], extends the state duration and deals [Puncture Retribution] Pyro Damage to nearby enemies once every 2s.

### Cage of Despair

Damage skill

> Deals Pyro Damage to surrounding enemies and taunts them.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 50 | Skill Efficiency |  |  |
| DMG | 67%Max HP+110 · 82%Max HP+133 · 97%Max HP+156 · 112%Max HP+179 · 127%Max HP+202 · 142%Max HP+225 · 157%Max HP+248 · 172%Max HP+271 · 187%Max HP+294 · 202%Max HP+317 · 217%Max HP+340 · 232%Max HP+363 · 247%Max HP+386 · 262%Max HP+409 · 277%Max HP+432 · 292%Max HP+455 · 307%Max HP+478 · 322%Max HP+501 · 337%Max HP+524 · 352%Max HP+547 · 367%Max HP+570 · 382%Max HP+593 · 397%Max HP+616 · 412%Max HP+639 · 427%Max HP+662 · 442%Max HP+685 · 457%Max HP+708 · 472%Max HP+731 · 487%Max HP+754 · 502%Max HP+777 | Skill Intensity | 100 | 160 |
| DMG Radius | 20m | Skill Range |  |  |
| Taunt Duration | 5s |  | 100 | 160 |

### Retributive Resolve

Passive

> Increases Max HP and continuously restores HP.

| Skill parameter | Values in data order |
| --- | --- |
| HP Recovery per second | 0.3%Max HP |

### Guilty Verdict

Passive

> Increases damage dealt to enemies taunted by Hellfire.

### Aetherflame

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases ATK for self and Pyro allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | Increases damage dealt to enemies within a 6-metre radius around Hellfire by 30%. |
| Intron 2 | Increases the HP recovery granted by [Retributive Resolve] to 0.4%. |
| Intron 3 | [Raging Inferno] Level +2; [Retributive Resolve] Level +1. |
| Intron 4 | Decreases the interval of dealing [Puncture Retribution] Pyro Damage to 1.4s. |
| Intron 5 | [Cage of Despair] Level +2; [Retributive Resolve] Level +1. |
| Intron 6 | For every 5 Sanity-consuming skill uses by nearby allies, Hellfire automatically unleashes [Cage of Despair]. Can trigger once every 5s. |
| Intron 7 | While [Retribution] is active, dealing Skill DMG or Melee Weapon DMG to an enemy has a 60% chance to trigger an additional [Puncture Retribution] centred on the target and grant 1 stack of [Reckoning], up to 150 stacks. If the user's HP is at 100%, it also deals damage equal to 0.1% of Max HP to self. This effect can trigger up to 8 times within 2s.<br>Each stack of [Reckoning] increases Morale by 1%. DMG dealt by [Cage of Despair] is multiplied by an additional 2% per stack. |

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
