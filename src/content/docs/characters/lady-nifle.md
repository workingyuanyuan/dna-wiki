---
title: "Lady Nifle"
description: "Lady Nifle is a Lumino character using the Katana and Pistol, added in version 1.0."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Lady Nifle is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2025-10-28"
aliases:
  - "妮弗爾夫人"
  - "妮弗尔夫人"
  - "ニフル夫人"
  - "나이플 부인"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-nfefr.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![Lady Nifle](/art/characters/lady-nifle.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Lumino |
| Weapon proficiency | Katana, Pistol |
| Roles | DPS |
| Combat tags | Skill DMG Dealt |
| Faction | No Affiliation |
| Title | Ferrywoman of the Misty Sea |
| Birthplace | The Elysian Church |
| Birthday | February 29 |
| Voice actor (Chinese) | 姜贺 |
| Voice actor (Japanese) | 井上喜久子 |
| Voice actor (English) | Allegra Marland |
| Voice actor (Korean) | 이달래 |
| Version added | 1.0 (2025-10-28) |
| How obtained | Free with “Secret Letter: Lady Nifle” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Lady Nifle: Profile](/profiles/lady-nifle/) |

## Expedition traits

| Ascension stage at unlock (0 = initial) | Trait | Trait level |
| --- | --- | --- |
| 0 | Impression: Empathy | 1 |
| 2 | Impression: Empathy | 2 |
| 4 | Fortune Favour | 1 |

## Skill upgrade materials

Each upgrade cost applies separately to **Lunar Hunt**, **Misty Sea Requiem** and **Interwoven Cries**.

| Upgrade order | Materials per skill |
| --- | --- |
| 1 | Coin ×1400, Filthoid Clot ×3, Statue Debris ×1 |
| 2 | Coin ×2600, Filthoid Clot ×6, Statue Debris ×2 |
| 3 | Coin ×3200, Filthoid Clot ×9, Statue Debris ×3, Luno Memento ×4 |
| 4 | Coin ×7300, Filthoid Clot ×15, Statue Debris ×5, Luno Memento ×6 |
| 5 | Coin ×9000, Filthoid Clot ×30, Statue Debris ×10, Luno Memento ×8 |
| 6 | Coin ×30000, Luno Memento ×10, Filthoid Tentacle ×6, Ring of Chronal Reversion ×1 |
| 7 | Coin ×47000, Luno Memento ×10, Filthoid Tentacle ×8, Ring of Chronal Reversion ×1 |
| 8 | Coin ×90000, Filthoid Polymer ×1, Ring of Chronal Reversion ×2, Twilight Tread ×1 |
| 9 | Coin ×170000, Filthoid Polymer ×2, Ring of Chronal Reversion ×2, Twilight Tread ×1 |
| Total per skill | Coin ×360500, Filthoid Clot ×63, Statue Debris ×21, Luno Memento ×38, Filthoid Tentacle ×14, Ring of Chronal Reversion ×6, Filthoid Polymer ×3, Twilight Tread ×2 |

## Skills

### Lunar Hunt

Damage skill

> Creates 1 [Lunar Hunt] and replaces this skill with [Solar Eclipse].
>
> [Lunar Hunt]: Deals Umbro Damage to all enemies within range upon spawn and reduces their Movement Speed.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 12 | Skill Efficiency |  |  |
| [Solar Eclipse]Damage |  | Skill Intensity | 100 | 150 |
| [Solar Eclipse]Damage Radius | 3m | Skill Range |  |  |
| [Lunar Hunt]Damage |  | Skill Intensity | 100 | 150 |
| [Lunar Hunt]Damage Radius | 10m | Skill Range |  |  |
| [Solar Eclipse]ATK Reduced | 25% |  |  |  |
| [Solar Eclipse]ATK Decrease Duration | 3s |  | 100 | 150 |
| [Lunar Hunt]Movement Speed Decrease | 30% |  |  |  |
| [Lunar Hunt]Movement Speed Decrease Duration | 3s |  | 100 | 150 |

**Solar Eclipse**

> Creates 1 [Solar Eclipse] and replaces this skill with [Lunar Hunt].
>
> [Solar Eclipse]: Deals Lumino Damage to all enemies in range upon creation and reduces their ATK.

**Sub-skills** · Solar Eclipse

### Misty Sea Requiem

Buff skill

> Enters [Funeral Rite] status. Upon entry, if the user's Skill Range exceeds 100%, the excess is converted into Skill Intensity at a fixed ratio, and Skill Range is reduced to 100% for the duration.
>
> While under [Funeral Rite], gains Trigger Probability Increase for ranged weapons; [Lunar Hunt] and [Solar Eclipse] cost no Sanity; [Lunar Hunt] pulls enemies toward its centre; [Solar Eclipse] deals increased damage.
>
> [Funeral Rite] ends after a set duration or after casting a total of 6 [Lunar Hunt] and/or [Solar Eclipse].

| Skill parameter | Values in data order | Affected by |
| --- | --- | --- |
| Sanity Cost | 120 | Skill Efficiency |
| [Funeral Rite] Duration | 12s | Skill Duration |
| Enhanced [Solar Eclipse]<br>DMG Radius | 6m | Skill Range |
| Enhanced [Solar Eclipse]<br>DMG Boost Percentage |  | Skill Intensity |
| Enhanced [Lunar Hunt] DMG Radius | 10m | Skill Range |

### Interwoven Cries

Passive

> Based on the user's Trigger Probability for ranged weapons, casting [Lunar Hunt] has a chance to also spawn [Solar Eclipse] at the same location, which in turn may spawn another [Lunar Hunt]. [Solar Eclipse] and [Lunar Hunt] instances generated this way are not enhanced by [Misty Sea Requiem].

| Skill parameter | Values in data order |
| --- | --- |
| Effect Trigger Probability | 14%Ranged Weapon Trigger Probability · 18%Ranged Weapon Trigger Probability · 22%Ranged Weapon Trigger Probability · 26%Ranged Weapon Trigger Probability · 30%Ranged Weapon Trigger Probability · 34%Ranged Weapon Trigger Probability · 38%Ranged Weapon Trigger Probability · 42%Ranged Weapon Trigger Probability · 46%Ranged Weapon Trigger Probability · 50%Ranged Weapon Trigger Probability · 54%Ranged Weapon Trigger Probability · 58%Ranged Weapon Trigger Probability · 62%Ranged Weapon Trigger Probability · 66%Ranged Weapon Trigger Probability · 70%Ranged Weapon Trigger Probability · 74%Ranged Weapon Trigger Probability · 78%Ranged Weapon Trigger Probability · 82%Ranged Weapon Trigger Probability · 86%Ranged Weapon Trigger Probability · 90%Ranged Weapon Trigger Probability · 94%Ranged Weapon Trigger Probability · 98%Ranged Weapon Trigger Probability · 102%Ranged Weapon Trigger Probability · 106%Ranged Weapon Trigger Probability · 110%Ranged Weapon Trigger Probability · 114%Ranged Weapon Trigger Probability · 118%Ranged Weapon Trigger Probability · 122%Ranged Weapon Trigger Probability · 126%Ranged Weapon Trigger Probability · 130%Ranged Weapon Trigger Probability |

### Nightfall

Passive

> [Lunar Hunt] can trigger Umbro bonus effects. [Solar Eclipse] can trigger Lumino bonus effects.

### When the Sky Ran Gold

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases ATK for self and Lumino allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | Increases [Interwoven Cries] Effect Trigger Probability by 15% and its max Trigger Probability to 65%. |
| Intron 2 | When [Lunar Hunt] deals damage, [Solar Eclipse] gains +75% damage against the target for 3s. When [Solar Eclipse] deals damage, [Lunar Hunt] gains +75% damage against the target for 3s. |
| Intron 3 | [Lunar Hunt] Level +2, [Interwoven Cries] Level +1. |
| Intron 4 | Increases Lady Nifle's Healing Received by 50% and Sanity Recovery by 25%. |
| Intron 5 | [Misty Sea Requiem] Level +2; [Interwoven Cries] Level +1. |
| Intron 6 | When dealing damage using a ranged weapon, there's a 25% chance to summon either [Lunar Hunt] or [Solar Eclipse] at the target's location. This effect can only be triggered once every second. |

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
