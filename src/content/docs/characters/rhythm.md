---
title: "Rhythm"
description: "Rhythm is an Electro character using the Katana and Assault Rifle, added in version 1.0."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Rhythm is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2025-10-28"
aliases:
  - "黎瑟"
  - "リズム"
  - "리듬"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-ls.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![Rhythm](/art/characters/rhythm.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Electro |
| Weapon proficiency | Katana, Assault Rifle |
| Roles | DPS |
| Combat tags | Skill DMG Dealt |
| Faction | The Hyperborean Empire |
| Affiliation | The 6th Legion |
| Title | Beaconlight Seeker |
| Birthplace | The Hyperborean Empire |
| Birthday | August 19 |
| Voice actor (Chinese) | 橙璃 |
| Voice actor (Japanese) | 瀬戸麻沙美 |
| Voice actor (English) | Sophie Colquhoun |
| Voice actor (Korean) | 김예림 |
| Version added | 1.0 (2025-10-28) |
| How obtained | Free with “Secret Letter: Rhythm” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Rhythm: Profile](/profiles/rhythm/) |

## Expedition traits

| Ascension stage at unlock (0 = initial) | Trait | Trait level |
| --- | --- | --- |
| 0 | Adventurer | 1 |
| 2 | Impression: Morality | 1 |
| 4 | Rapt Attention | 1 |

## Skill upgrade materials

Each upgrade cost applies separately to **Volt Rush**, **Electro Vortex** and **Tactical Preservation**.

| Upgrade order | Materials per skill |
| --- | --- |
| 1 | Coin ×1120, Chain ×3, Vehicle Armour ×1 |
| 2 | Coin ×2080, Chain ×6, Vehicle Armour ×2 |
| 3 | Coin ×2560, Chain ×9, Vehicle Armour ×3, Luno Memento ×4 |
| 4 | Coin ×5840, Chain ×15, Vehicle Armour ×5, Luno Memento ×6 |
| 5 | Coin ×7200, Chain ×30, Vehicle Armour ×10, Luno Memento ×8 |
| 6 | Coin ×24000, Luno Memento ×10, Sacred Candle ×6, Ring of Justice Rekindled ×1 |
| 7 | Coin ×37600, Luno Memento ×10, Sacred Candle ×8, Ring of Justice Rekindled ×1 |
| 8 | Coin ×72000, Serum Syringe ×1, Ring of Justice Rekindled ×2, Twilight Tread ×1 |
| 9 | Coin ×136000, Serum Syringe ×2, Ring of Justice Rekindled ×2, Twilight Tread ×1 |
| Total per skill | Coin ×288400, Chain ×63, Vehicle Armour ×21, Luno Memento ×38, Sacred Candle ×14, Ring of Justice Rekindled ×6, Serum Syringe ×3, Twilight Tread ×2 |

## Skills

### Volt Rush

Damage skill

> Rhythm leaps forward, dealing Electro Damage to enemies along the path.
>
> When the [Electric Energy] point is no less than 30, consumes 30 points to increase the leap speed and [Volt Rush]'s damage, and grants an effect that increases the damage dealt by Rhythm.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 20 | Skill Efficiency |  |  |
| DMG |  | Skill Intensity | 33 | 1 |
| [Volt Rush] DMG Boost |  | Skill Intensity | 33 | 1 |
| DMG Boost Duration | 9s | Skill Duration |  |  |

### Electro Vortex

Buff skill

> Deals Electro Damage to enemies within range and enters [Electro Surge] state, during which it continuously consumes Sanity.
>
> [Electro Surge] state ends when Sanity drops to 0 or when the skill is used again.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 10 | Skill Efficiency |  |  |
| Sanity Cost per second | 20 | Skill Efficiency, Skill Duration |  |  |
| DMG |  | Skill Intensity | 90 |  |
| DMG Radius | 10m | Skill Range |  |  |
| [Electro Surge]Effect Radius | 50m |  |  |  |
| [Electro Surge]Targeted Damage |  | Skill Intensity | 33 | 1 |
| [Positive Charge] Effect Radius | 20m |  |  |  |
| [Electric Charge] DMG |  | Skill Intensity | 33 | 1 |
| [Electric Charge] Duration | 6s | Skill Duration | 33 | 1 |

**Electro Surge**

> Increases Movement Speed for self and allies. Every second, deals Electro Damage to 1 random enemy in range, alternating between [Positive Charge] and [Negative Charge]. Prioritises enemies with no [Electric Charge].

**Electric Charge**

> Target with [Positive Charge] selects 1 random target with [Negative Charge] within range every 3s, both being pulled towards the midpoint between their positions and taking Electro Damage. If no [Negative Charge] targets are around, selects 1 random target to take Electro Damage together.
>
> When a target with [Electric Charge] is inflicted with the same charge type again, the duration of the [Electric Charge] on them is refreshed, and they cannot be applied with the opposite [Electric Charge] type.

**Sub-skills** · Electro Surge

### Tactical Preservation

Passive

> When consuming Sanity, converts a percentage of consumed Sanity into [Electric Energy]. The upper limit of [Electric Energy] is equal to the max Sanity.

### Poweroff Anxiety

Passive

> When consuming [Electric Energy], converts 50% of the consumed [Electric Energy] into Sanity.

### Thundering Nightbreaker

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases ATK for self and Electro allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | [Electric Charge] deals AoE Damage within a 3-metre radius. |
| Intron 2 | When an enemy with [Electric Charge] is defeated, their [Electric Charge] is transferred to another random target within a 20-metre radius.<br>The transferred [Electric Charge] retains its remaining duration, allowing the effect to continue on the new target. |
| Intron 3 | [Volt Rush] Level +2, [Tactical Preservation] Level +1. |
| Intron 4 | At the start of battle, Rhythm gains [Electric Energy] equal to 50% of her Max Sanity. |
| Intron 5 | [Electro Vortex] Level +2, [Tactical Preservation] Level +1. |
| Intron 6 | The number of enemies [Electro Surge] deals damage to per second is increased to 2. |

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
