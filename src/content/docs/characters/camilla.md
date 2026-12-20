---
title: "Camilla"
description: "Camilla is a Pyro character using the Whipblade and Assault Rifle, added in version 1.3."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Camilla is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
aliases:
  - "卡蜜拉"
  - "卡米拉"
  - "カミラ"
  - "카밀라"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-kml.webp
sources:
  - title: "New Version [The Firmament Unbound] Now Available"
    url: https://store.steampowered.com/news/app/3950020/view/1828894815565955
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
  - title: "New Version [Silver Torrent, Rising Star] Now Available"
    url: https://store.steampowered.com/news/app/3950020/view/1833968530898688
  - title: "Client data, weapons (weapon.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/weapon.data.ts
---

![Camilla](/art/characters/camilla.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Pyro |
| Weapon proficiency | Whipblade, Assault Rifle |
| Roles | DPS, Support |
| Combat tags | Skill DMG Dealt |
| Faction | The Hyperborean Empire |
| Associated weapon | [Dregs of Glimmer](/weapons/dregs-of-glimmer/) |
| Title | Scarlet Nectar |
| Birthplace | The Hyperborean Empire |
| Birthday | November 21 |
| Voice actor (Chinese) | 苏染 |
| Voice actor (Japanese) | 沢城みゆき |
| Voice actor (English) | Violet Patton-Ryder |
| Voice actor (Korean) | 김예림 |
| Version added | 1.3, Part II |
| How obtained | Free with “Secret Letter: Camilla” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Camilla: Profile](/profiles/camilla/) |

## Expedition traits

| Ascension stage at unlock (0 = initial) | Trait | Trait level |
| --- | --- | --- |
| 0 | Impression: Benefit | 1 |
| 2 | Impression: Benefit | 2 |
| 5 | Astute Mind | 1 |

## Skill upgrade materials

Each upgrade cost applies separately to **Scarlet Banquet**, **Claret Waltz** and **Deadly Sip**.

| Upgrade order | Materials per skill |
| --- | --- |
| 1 | Coin ×1400, Damaged Sal Volatile ×3, Fuel Reagent ×1 |
| 2 | Coin ×2600, Damaged Sal Volatile ×6, Fuel Reagent ×2 |
| 3 | Coin ×3200, Damaged Sal Volatile ×9, Fuel Reagent ×3, Luno Memento ×4 |
| 4 | Coin ×7300, Damaged Sal Volatile ×15, Fuel Reagent ×5, Luno Memento ×6 |
| 5 | Coin ×9000, Damaged Sal Volatile ×30, Fuel Reagent ×10, Luno Memento ×8 |
| 6 | Coin ×30000, Luno Memento ×10, Sacred Candle ×6, Ring of Escaped Entropy ×1 |
| 7 | Coin ×47000, Luno Memento ×10, Sacred Candle ×8, Ring of Escaped Entropy ×1 |
| 8 | Coin ×90000, Serum Syringe ×1, Ring of Escaped Entropy ×2, Twilight Tread ×1 |
| 9 | Coin ×170000, Serum Syringe ×2, Ring of Escaped Entropy ×2, Twilight Tread ×1 |
| Total per skill | Coin ×360500, Damaged Sal Volatile ×63, Fuel Reagent ×21, Luno Memento ×38, Sacred Candle ×14, Ring of Escaped Entropy ×6, Serum Syringe ×3, Twilight Tread ×2 |

## Skills

### Scarlet Banquet

Damage skill

> Launches all [Sommelier's Blades], dealing Pyro DMG to nearby enemies and granting 1 stack of [Tipsy], lasting for the rest of the battle, up to 10 stacks. All [Tipsy] stacks are removed when [Scarlet Banquet] ends.
>
> During the skill animation, hold the Combat Skill or Melee Attack button to chain repeated casts.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| [Scarlet Banquet] Sanity Cost per Strike | 10 | Skill Efficiency |  |  |
| [Scarlet Banquet] DMG |  | Skill Intensity | 25 | 14 |
| [Scarlet Banquet] AoE | 3m | Skill Range |  |  |

**Tipsy**

> Increases Skill Speed and [Sommelier's Blades] Launch Speed. While [Tipsy] is active, the duration timer of [Sommelier's Blades] is paused, and Camilla gains immunity to Hitstun.

**Sub-skills** · Tipsy

### Claret Waltz

Buff skill

> Summons 8 [Sommelier's Blades] to orbit the user. A maximum of 8 [Sommelier's Blades] can exist at once.

| Skill parameter | Values in data order | Affected by | Toughness Damage |
| --- | --- | --- | --- |
| Sanity Cost | 100 | Skill Efficiency |  |
| [Sommelier's Blade] DMG |  | Skill Intensity | 1 |
| [Sommelier's Blade] Duration | 20s | Skill Duration |  |
| [Sommelier's Blade] Launch Speed | 20m/s |  |  |

**Sommelier's Blade**

> While orbiting the character, [Sommelier's Blades] deal damage to enemies in their path.
>
> When launched, they travel a set distance before returning, dealing damage to enemies both on the way out and on the way back.
>
> If struck by [Scarlet Banquet] while returning, they are launched again at a random nearby target.

### Deadly Sip

Passive

> DMG dealt by [Sommelier's Blades] inflicts 1 stack of [Crimson Wound] on the target, lasting for the rest of the battle, up to 40 stacks.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| [Crimson Wound] DMG | 24%×Ranged Weapon Multishot · 30%×Ranged Weapon Multishot · 36%×Ranged Weapon Multishot · 42%×Ranged Weapon Multishot · 48%×Ranged Weapon Multishot · 54%×Ranged Weapon Multishot · 60%×Ranged Weapon Multishot · 66%×Ranged Weapon Multishot · 72%×Ranged Weapon Multishot · 78%×Ranged Weapon Multishot · 84%×Ranged Weapon Multishot · 90%×Ranged Weapon Multishot · 96%×Ranged Weapon Multishot · 102%×Ranged Weapon Multishot · 108%×Ranged Weapon Multishot · 114%×Ranged Weapon Multishot · 120%×Ranged Weapon Multishot · 126%×Ranged Weapon Multishot · 132%×Ranged Weapon Multishot · 138%×Ranged Weapon Multishot · 144%×Ranged Weapon Multishot · 150%×Ranged Weapon Multishot · 156%×Ranged Weapon Multishot · 162%×Ranged Weapon Multishot · 168%×Ranged Weapon Multishot · 174%×Ranged Weapon Multishot · 180%×Ranged Weapon Multishot · 186%×Ranged Weapon Multishot · 192%×Ranged Weapon Multishot · 198%×Ranged Weapon Multishot | Skill Intensity | 25 | 1 |

**Crimson Wound**

> Dealing Pyro DMG (excluding DMG from [Sommelier's Blades] and [Crimson Wound]) to targets afflicted with [Crimson Wound] removes 1 stack of [Crimson Wound] and deals 1 additional instance of Pyro DMG from [Camilla]. No more than 20 stacks can be removed from the same target per second.

### Hangover

Passive

> Removing [Crimson Wound] stacks grants the character whose DMG triggered the removal 1 stack of [Revelry], lasting for the rest of the battle. At 20 stacks, all [Revelry] stacks are removed to restore Sanity.

| Skill parameter | Values in data order |
| --- | --- |
| Natural Sanity Recovery Rate | 5 |

### Rose-Tinted Dress

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases Morale for self and Pyro allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | DMG dealt by [Sommelier's Blades] has a 30% chance to inflict 1 additional stack of [Crimson Wound]. |
| Intron 2 | While orbited by [Sommelier's Blades], Damage Taken is reduced by 15% and Damage Dealt is increased by 55%. |
| Intron 3 | [Scarlet Banquet] Level +2. [Deadly Sip] Level +1. |
| Intron 4 | Damage from [Crimson Wound] +30%. [Sommelier's Blades] Launch Speed is increased to 25m/s. |
| Intron 5 | [Claret Waltz] Level +2. [Deadly Sip] Level +1. |
| Intron 6 | While orbited by [Sommelier's Blades], Camilla's PEN stats increases by 45%. When [Crimson Wound] is removed, 1 additional stack is removed, dealing 1 additional instance of damage. |
| Intron 7 | Damage dealt by [Sommelier's Blade] applies 3 additional stacks of [Crimson Wound]. Whenever stacks of [Crimson Wound] are removed, 6 additional stacks are removed and 6 additional instances of damage are dealt. Up to 150 stacks of [Crimson Wound] can now be removed from each target every 3s.<br>When [Revelry] is removed, allies recover 5 Sanity. For 10s, Pyro Damage dealt by all team members is increased by 35%, while their Skill Damage ignores 30% of the target's DEF. |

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
