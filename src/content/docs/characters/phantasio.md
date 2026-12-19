---
title: "Phantasio"
description: "Phantasio is an Umbro character using the Greatsword and Shotgun, added in version 1.0."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Phantasio is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2025-10-28"
aliases:
  - "幻景"
  - "ファンタジオ"
  - "환상"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-hj.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![Phantasio](/art/characters/phantasio.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Umbro |
| Weapon proficiency | Greatsword, Shotgun |
| Roles | DPS |
| Faction | No Affiliation |
| Title | Unsung Songster |
| Birthplace | The Hyperborean Empire |
| Birthday | October 9 |
| Voice actor (Chinese) | 吕思衡 |
| Voice actor (Japanese) | KENN |
| Voice actor (English) | Jack Ayres |
| Voice actor (Korean) | 장서화 |
| Version added | 1.0 (2025-10-28) |
| How obtained | Free with “Secret Letter: Phantasio” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Phantasio: Profile](/profiles/phantasio/) |

## Skill upgrade materials

Each upgrade cost applies separately to **Recitativo**, **Curtain Up** and **On Stage**.

| Upgrade order | Materials per skill |
| --- | --- |
| 1 | Coin ×1400, Filthoid Clot ×3, Statue Debris ×1 |
| 2 | Coin ×2600, Filthoid Clot ×6, Statue Debris ×2 |
| 3 | Coin ×3200, Filthoid Clot ×9, Statue Debris ×3, Luno Memento ×4 |
| 4 | Coin ×7300, Filthoid Clot ×15, Statue Debris ×5, Luno Memento ×6 |
| 5 | Coin ×9000, Filthoid Clot ×30, Statue Debris ×10, Luno Memento ×8 |
| 6 | Coin ×30000, Luno Memento ×10, Filthoid Tentacle ×6, Ring of Severed Fear ×1 |
| 7 | Coin ×47000, Luno Memento ×10, Filthoid Tentacle ×8, Ring of Severed Fear ×1 |
| 8 | Coin ×90000, Filthoid Polymer ×1, Ring of Severed Fear ×2, Twilight Tread ×1 |
| 9 | Coin ×170000, Filthoid Polymer ×2, Ring of Severed Fear ×2, Twilight Tread ×1 |
| Total per skill | Coin ×360500, Filthoid Clot ×63, Statue Debris ×21, Luno Memento ×38, Filthoid Tentacle ×14, Ring of Severed Fear ×6, Filthoid Polymer ×3, Twilight Tread ×2 |

## Skills

### Recitativo

Damage skill

> Deals Umbro Damage to enemies in front and inflicts 5 stacks of [Adagio] on them, up to 10 stacks. The remaining time of the effect is refreshed with each new stack gained.
>
> When in [Bestial Fury] state, this skill is replaced with [Aria].

### Curtain Up

Buff skill

> Enters [Bestial Fury] state and continuously consumes Sanity; when Sanity drops to 0, [Bestial Fury] state ends.
>
> Weapons can not be used during [Bestial Fury] state.
>
> Melee Attack is replaced with [Furious Claws], performing up to four consecutive attacks to deal Umbro Damage. When used in the air, Phantasio performs Plunging Attack and deals Umbro damage to enemies within range.
>
> Ranged Attack is replaced with [Mournful Howl], firing an energy beam to deal Umbro Damage.
>
> When the 3-hit of [Furious Claws] and [Mournful Howl] deal damage, triggers [Duo]; when the 4-hit of [Furious Claws] and the Plunging Attack deal damage, triggers [Fermata].

### On Stage

Passive

> When in [Bestial Fury] state, increases Attack based on Phantasio's Max Sanity.
>
> Phantasio gains [Immersion] by using skills, with the [Immersion] cap equal to Phantasio's Max Sanity. Using [Recitativo] or [Aria] gains a certain amount of [Immersion]; when in [Bestial Fury] state, continuously gains [Immersion] per second.
>
> When [Immersion] reaches its maximum in [Bestial Fury] state, Phantasio enters [Bestial Fury: Devotion] state.

### Concerto

Passive

> When the 3-hit of [Furious Claws] and [Mournful Howl] deal damage, there is a chance to inflict 1 [Adagio] stack on the target.

### Scales of Justice

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases ATK for self and Umbro allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | [Immersion] gained from [Duo] is increased to 1.5% of Max Sanity. |
| Intron 2 | When using the 3-hit of [Furious Claws] and [Mournful Howl], decreases Damage Taken by 25% and increases the chance of inflicting [Adagio] through [Concerto] to 100%. |
| Intron 3 | [Recitativo] Level +2, [On Stage] Level +1. |
| Intron 4 | When dealing damage with the 4th hit of [Savage Claws] or a Plunging Attack, increases damage by 110% if the target has 10 stacks of [Adagio]. |
| Intron 5 | [Curtain Up] Level +2, [On Stage] Level +1. |
| Intron 6 | [Presto] grants an additional 90% Morale Increase. When [Duo]'s [Immersion] is triggered, extends [Presto]'s duration by 0.2s. |

## Ascension

| Stage | Materials |
| --- | --- |
| 1 | Coin ×5200, Filthoid Clot ×10, Rust-Etched Dagger ×5 |
| 2 | Coin ×10400, Statue Debris ×5, Obsidian Key ×7 |
| 3 | Coin ×16300, Statue Debris ×10, Obsidian Key ×15 |
| 4 | Coin ×34700, Statue Debris ×20, Tome of the Noclunism Ritual ×6 |
| 5 | Coin ×81600, Statue Debris ×40, Tome of the Noclunism Ritual ×12 |
| 6 | Coin ×243000, Statue Debris ×80, Tome of the Noclunism Ritual ×25 |
