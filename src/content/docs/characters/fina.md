---
title: "Fina"
description: "Fina is a Lumino character using the Sword and Assault Rifle, added in version 1.0."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Fina is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2025-10-28"
aliases:
  - "菲娜"
  - "フィーナ"
  - "피나"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-fn.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
  - title: "Client data, weapons (weapon.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/weapon.data.ts
---

![Fina](/art/characters/fina.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Lumino |
| Weapon proficiency | Sword, Assault Rifle |
| Roles | Support |
| Faction | No Affiliation |
| Associated weapon | [Dreamweaver's Feather](/weapons/dreamweavers-feather/) |
| Title | Millitale of Nightingale |
| Birthplace | The Hyperborean Empire |
| Birthday | April 2 |
| Voice actor (Chinese) | 赵爽 |
| Voice actor (Japanese) | 長縄まりあ |
| Voice actor (English) | Shannon Tarbet |
| Voice actor (Korean) | 강은애 |
| Version added | 1.0 (2025-10-28) |
| How obtained | Free with “Secret Letter: Fina” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Fina: Profile](/profiles/fina/) |

## Expedition traits

| Ascension stage at unlock (0 = initial) | Trait | Trait level |
| --- | --- | --- |
| 0 | Impression: Empathy | 1 |
| 2 | Fortune Favour | 1 |
| 4 | Tamer | 1 |

## Skill upgrade materials

Each upgrade cost applies separately to **"On a Warm Afternoon"**, **"Let the Tea Party Begin!"** and **"Bad Sorcerers Hate Sunlight!"**.

| Upgrade order | Materials per skill |
| --- | --- |
| 1 | Coin ×1400, Filthoid Clot ×3, Statue Debris ×1 |
| 2 | Coin ×2600, Filthoid Clot ×6, Statue Debris ×2 |
| 3 | Coin ×3200, Filthoid Clot ×9, Statue Debris ×3, Luno Memento ×4 |
| 4 | Coin ×7300, Filthoid Clot ×15, Statue Debris ×5, Luno Memento ×6 |
| 5 | Coin ×9000, Filthoid Clot ×30, Statue Debris ×10, Luno Memento ×8 |
| 6 | Coin ×30000, Luno Memento ×10, Filthoid Tentacle ×6, Ring of Escaped Entropy ×1 |
| 7 | Coin ×47000, Luno Memento ×10, Filthoid Tentacle ×8, Ring of Escaped Entropy ×1 |
| 8 | Coin ×90000, Filthoid Polymer ×1, Ring of Escaped Entropy ×2, Twilight Tread ×1 |
| 9 | Coin ×170000, Filthoid Polymer ×2, Ring of Escaped Entropy ×2, Twilight Tread ×1 |
| Total per skill | Coin ×360500, Filthoid Clot ×63, Statue Debris ×21, Luno Memento ×38, Filthoid Tentacle ×14, Ring of Escaped Entropy ×6, Filthoid Polymer ×3, Twilight Tread ×2 |

## Skills

### "On a Warm Afternoon"

Damage skill

> Deals Lumino Damage to enemies in front and reduces their Movement Speed.
>
> While [Boisterous Tea Party] is active, using this skill relocates the field to the user's position, expands its range to match [Boisterous Tea Party], and increases its damage.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 15 | Skill Efficiency |  |  |
| DMG |  | Skill Intensity | 40 | 56 |
| DMG Radius | 6m | Skill Range |  |  |
| DMG Dealt in [Boisterous Tea Party] |  | Skill Intensity | 65 | 56 |
| Movement SPD Decrease Duration | 12s | Skill Duration | 40 | 56 |

### "Let the Tea Party Begin!"

Buff skill

> Creates a [Boisterous Tea Party] field in front of Fina. [Boisterous Tea Party] continuously consumes Sanity and ends when Sanity drops to 0 or when this skill is held.
>
> During [Boisterous Tea Party], using the skill again will switch the field effects in the order of the [Tea Party Guests] — [Nightingale], [Hound], [Unicorn], and [Butterfly].
>
> Using the skill again outside the range of [Boisterous Tea Party] will relocate it to Fina's current location.

| Skill parameter | Values in data order | Affected by |
| --- | --- | --- |
| Sanity Cost | 10 | Skill Efficiency |
| Sanity Cost per second | 12 | Skill Efficiency, Skill Duration |
| [Boisterous Tea Party] Effect Radius | 10m | Skill Range |
| DoT |  | Skill Intensity |
| Additional DMG Duration | 12s | Skill Duration |

**Boisterous Tea Party**

> Generates an elemental field based on the type of the [Tea Party Guests] — [Nightingale] for Hydro, [Hound] for Pyro, [Unicorn] for Electro, and [Butterfly] for Anemo.
>
> When the field appears or its element shifts, Fina and allies  deal an instance of additional damage matching the field's type. While [Boisterous Tea Party] is active, the field also deals elemental damage to enemies within range every 2s.

**Sub-skills** · Boisterous Tea Party

### "Bad Sorcerers Hate Sunlight!"

Passive

> Grants additional Lumino Damage that lasts throughout the battle. Each time ["On a Warm Afternoon"] is used, grants 6 stacks of [Taleweaver Quill]. While [Boisterous Tea Party] is active, generates 1 stack of [Taleweaver Quill] per second (up to 30 stacks).

| Skill parameter | Values in data order | Affected by |
| --- | --- | --- |
| Additional DMG<br>Throughout the Battle |  | Skill Intensity |
| [Taleweaver Quill]Each Stack's Additional DMG |  | Skill Intensity |
| [Taleweaver Quill]Duration | 15s | Skill Duration |

**Taleweaver Quill**

> Deals additional Lumino Damage.

### "To Be Continued"

Passive

> Using ["On a Warm Afternoon"] increases the user's and allies' damage based on the number of [Taleweaver Quill] stacks.

| Skill parameter | Values in data order | Affected by |
| --- | --- | --- |
| DMG Boost | 1%×[Taleweaver Quill] Stack |  |
| Duration | 12s | Skill Duration |

### "Advance, Poker Card Soldiers!"

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases Weapon DMG for self and allies proficient in Swords or Assault Rifles.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | Targets granted the ability to deal additional elemental damage by [Boisterous Tea Party] gain an effect that increases their PEN stats by 6% for each type of additional damage effect they possess. |
| Intron 2 | Increases max [Taleweaver Quill] stacks to 45. Using ["On a Warm Afternoon"] grants 3 additional stacks. While [Boisterous Tea Party] is active, gains 1 extra stack per second. |
| Intron 3 | ["On a Warm Afternoon"] Level +2; ["Bad Sorcerers Hate Sunlight!"] Level +1. |
| Intron 4 | Each stack of [Taleweaver Quill] increases Fina's Skill Intensity by 2% and Skill Range by 1%. |
| Intron 5 | ["Let the Tea Party Begin!"] Level +2; ["Bad Sorcerers Hate Sunlight!"] Level +1. |
| Intron 6 | During [Boisterous Tea Party], when Fina deals weapon damage, for each Bonus Effect the target is suffering, the CRIT Chance of this attack is increased by 24%, and the elemental type of the damage is converted to the target's weakness type. |

## Ascension

Ascension material sets 1 through 6 correspond to expedition trait stages 0 through 5, respectively.

| Set | Materials |
| --- | --- |
| 1 | Coin ×5200, Filthoid Clot ×10, Lense of Enlightenment ×5 |
| 2 | Coin ×10400, Statue Debris ×5, Golden Floriated Diadem ×7 |
| 3 | Coin ×16300, Statue Debris ×10, Golden Floriated Diadem ×15 |
| 4 | Coin ×34700, Statue Debris ×20, Copy of Elysian Hymnal ×6 |
| 5 | Coin ×81600, Statue Debris ×40, Copy of Elysian Hymnal ×12 |
| 6 | Coin ×243000, Statue Debris ×80, Copy of Elysian Hymnal ×25 |
| Total | Coin ×391200, Filthoid Clot ×10, Lense of Enlightenment ×5, Statue Debris ×155, Golden Floriated Diadem ×22, Copy of Elysian Hymnal ×43 |
