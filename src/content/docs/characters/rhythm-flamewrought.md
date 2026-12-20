---
title: "Rhythm: Flamewrought"
description: "Rhythm: Flamewrought is an Electro character using the Sword and Grenade Launcher, added in version 1.7."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Rhythm: Flamewrought is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2026-10-20"
aliases:
  - "黎瑟·浴火"
  - "リズム・焔を纏う者"
  - "리듬·되살아난 불꽃"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-rhythm.webp
sources:
  - title: "Duet Night Abyss – October 20, 2026 [Towards the Dawn] Version Update Notes"
    url: https://store.steampowered.com/news/app/3950020/view/1846651706693387
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
  - title: "Client data, weapons (weapon.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/weapon.data.ts
---

![Rhythm: Flamewrought](/art/characters/rhythm-flamewrought.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Electro |
| Weapon proficiency | Sword, Grenade Launcher |
| Roles | DPS |
| Combat tags | Skill DMG Dealt |
| Faction | No Affiliation |
| Associated weapon | [Blessed Burden](/weapons/blessed-burden/) |
| Title | First-Light Farer |
| Birthplace | The Hyperborean Empire |
| Birthday | August 19 |
| Voice actor (Chinese) | 橙璃 |
| Voice actor (Japanese) | 瀬戸麻沙美 |
| Voice actor (English) | Sophie Colquhoun |
| Voice actor (Korean) | 김예림 |
| Version added | 1.7 (2026-10-20) |
| How obtained | Free with “Secret Letter: [Rhythm: Flamewrought]” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Rhythm: Flamewrought: Profile](/profiles/rhythm-flamewrought/) |

## Expedition traits

| Ascension stage at unlock (0 = initial) | Trait | Trait level |
| --- | --- | --- |
| 0 | Adventurer | 1 |
| 2 | Impression: Morality | 1 |
| 4 | Rapt Attention | 1 |

## Skill upgrade materials

Each upgrade cost applies separately to **Surge Strike**, **Vortex Shot** and **Electro Coordination**.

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

### Surge Strike

Damage skill

> Uses [Arcshot] to deal Electro Damage to enemies in front and gains [Tactical Reload].

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 30 | Skill Efficiency |  |  |
| DMG |  | Skill Intensity | 15 | 5 |
| Duration | 6s | Skill Duration |  |  |
| Max Firing Range | 50m |  |  |  |

**Tactical Reload**

> Immediately reloads [Arcshot] once. While [Arcshot] is held, it automatically reloads after each shot. Dealing Skill DMG is guaranteed to trigger an additional Electro Bonus Effect.

**Sub-skills** · Tactical Reload

### Vortex Shot

Buff skill

> Summons 2 [Volt Rifles], switches the Ranged Weapon to [Arcshot], and enters [Deadeye Domain], during which shooting consumes Sanity. [Deadeye Domain] ends when this skill is used again or a Ranged Attack is used.
>
> [Deadeye Domain] grants 1 stack of [Steady Aim] every 0.2s.

| Skill parameter | Values in data order | Affected by | Toughness Damage |
| --- | --- | --- | --- |
| Sanity Cost | 30 | Skill Efficiency |  |
| [Arcshot] Sanity Cost per Shot | 50 | Skill Efficiency |  |
| [Sniper Bullet] DMG |  | Skill Intensity | 10 |
| [Electrified Sniper Bullet] DMG |  | Skill Intensity | 15 |
| [Arcshot] Sanity Cost per Shot Reduced per [Steady Aim] Stack | 1 |  |  |
| [Arcshot] Accuracy Calibration Time | 3s | Skill SPD |  |

**Deadeye Domain**

> Continuously calibrates Accuracy. Shooting with [Arcshot] resets Accuracy and launches a [Sniper Bullet], dealing Electro DMG to all enemies in its path. At 100% Accuracy, shoots an [Electrified Sniper Bullet] instead and becomes immune to Hitstun when taking damage.

**Focus**

> Increases Skill Speed and reduces Sanity Cost when shooting with [Arcshot]. Lasts for the rest of the battle and stacks up to 30 times. Upon exiting [Deadeye Domain], removes 1 stack every 0.5s.

**Volt Rifle**

> Repeats [Arcshot] shot and [Surge Strike].

**Sub-skills** · Deadeye Domain, Focus

### Electro Coordination

Passive

> DMG dealt with [Electrified Sniper Bullet] consumes 1 stack of [Electro Disruption] and grants 1 stack of [Arc Mastery], up to 6 stacks.

| Skill parameter | Values in data order | Affected by |
| --- | --- | --- |
| Sanity Restored by [Arc Mastery] | 1 |  |
| [Arc Mastery] Duration | 10s | Skill Duration |

**Arc Mastery**

> Restores Sanity and increases Skill DMG. While this effect is active, [Arcshot] shots and [Surge Strike] have a chance to trigger 1 additional time. The chance is [Ranged Weapon Multishot × 30]%. The remaining time of the effect is refreshed with each new stack gained.

### Honed Technique

Passive

> DMG dealt by [Arcshot] and [Volt Rifle] increases by [Ranged Weapon CRIT Chance × (Ranged Weapon CRIT Damage - 100%)], with a minimum of 0.

### Divine Retribution

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases ATK for self and Electro allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | [Arcshot] shots have no recoil. Firing an [Electrified Sniper Bullet] with [Arcshot] additionally triggers [Surge Strike] once. This trigger consumes no Sanity and does not end [Deadeye Domain]. |
| Intron 2 | While in [Deadeye Domain], gain Invisibility if other allies are detectable by enemies. Hold the Combat Skill to automatically lock onto elite enemies. Hold the Combat Skill again or exit [Deadeye Domain] to cancel the lock.<br>While in [Deadeye Domain], when Skill Speed exceeds 2, Skill DMG dealt gains an independent damage multiplier equal to [Skill Speed × 15]%. |
| Intron 3 | [Surge Strike] Level +2; [Electro Coordination] Level +1. |
| Intron 4 | While in [Deadeye Domain], gain a additional stack of [Steady Aim] every 0.2s. Each stack of [Steady Aim] additionally grants +3% Morale. |
| Intron 5 | [Vortex Shot] Level +2; [Electro Coordination] Level +1. |
| Intron 6 | Enemies within a radius of 50m can be seen through terrain, and [Surge Strike] can deal damage through terrain. While in [Deadeye Domain], increase Rhythm's PEN stats by 60%. |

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
