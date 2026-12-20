---
title: "Flora"
description: "Flora is an Umbro character using the Sword and Assault Rifle, added in version 1.4."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Flora is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2026-06-02"
aliases:
  - "芙羅拉"
  - "芙罗拉"
  - "フローラ"
  - "플로라"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-flora.webp
sources:
  - title: "New Version [Silver Torrent, Rising Star] Now Available"
    url: https://store.steampowered.com/news/app/3950020/view/1833968530898688
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
  - title: "Client data, weapons (weapon.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/weapon.data.ts
---

![Flora](/art/characters/flora.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Umbro |
| Weapon proficiency | Sword, Assault Rifle |
| Roles | DPS |
| Combat tags | Weapon DMG |
| Faction | The Hyperborean Empire |
| Affiliation | The Hyperborean Royal Family |
| Associated weapon | [Chainbreak Pinion](/weapons/chainbreak-pinion/) |
| Title | Mutinous Inflorescence |
| Birthplace | The Hyperborean Empire |
| Birthday | April 28 |
| Voice actor (Chinese) | 刘雯 |
| Voice actor (Japanese) | 原由実 |
| Voice actor (English) | Rachel Hurd-Wood |
| Voice actor (Korean) | 김가령 |
| Version added | 1.4, Part I (2026-06-02) |
| How obtained | Free with “Secret Letter: Flora” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Flora: Profile](/profiles/flora/) |

## Expedition traits

| Ascension stage at unlock (0 = initial) | Trait | Trait level |
| --- | --- | --- |
| 0 | Adventurer | 1 |
| 2 | Impression: Morality | 1 |
| 4 | Rapt Attention | 1 |

## Skill upgrade materials

Each upgrade cost applies separately to **Petal Pirouette**, **Blossom Ball** and **Invitation of Blossoms**.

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

### Petal Pirouette

Damage skill

> Tap to perform [Petit Pas], dealing Umbro DMG to enemies ahead. This counts as Melee Weapon DMG and grants 10 stacks of [Symphony].
>
> Hold to perform [Grand Jeté]. Release to end the skill early. Dash forward, dealing Umbro AoE DMG up to 5 times along the path. This counts as Melee Weapon DMG and grants 10 stacks of [Symphony].
>
> [Symphony] stacks up to 30 times. At max stacks, performing [Petit Pas] or [Grand Jeté] consumes no Sanity.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| [Petit Pas]Sanity Cost | 30 | Skill Efficiency |  |  |
| [Grand Jeté]DMG | 24%×2 · 30%×2 · 36%×2 · 42%×2 · 48%×2 · 54%×2 · 60%×2 · 66%×2 · 72%×2 · 78%×2 · 84%×2 · 90%×2 · 96%×2 · 102%×2 · 108%×2 · 114%×2 · 120%×2 · 126%×2 · 132%×2 · 138%×2 · 144%×2 · 150%×2 · 156%×2 · 162%×2 · 168%×2 · 174%×2 · 180%×2 · 186%×2 · 192%×2 · 198%×2 |  | 25 | 28 |
| [Grand Jeté]DMG Radius | 6m | Skill Range |  |  |
| [Grand Jeté]Sanity Cost | 30 | Skill Efficiency |  |  |
| [Symphony]DMG | 24%×5 · 30%×5 · 36%×5 · 42%×5 · 48%×5 · 54%×5 · 60%×5 · 66%×5 · 72%×5 · 78%×5 · 84%×5 · 90%×5 · 96%×5 · 102%×5 · 108%×5 · 114%×5 · 120%×5 · 126%×5 · 132%×5 · 138%×5 · 144%×5 · 150%×5 · 156%×5 · 162%×5 · 168%×5 · 174%×5 · 180%×5 · 186%×5 · 192%×5 · 198%×5 |  | 25 | 14 |
| [Symphony]DMG Radius | 3m | Skill Range |  |  |
| DMG Radius | 3m | Skill Range |  |  |

**Symphony**

> When a Normal Attack hits an enemy for the first time, consume 1 stack of [Symphony] to deal additional Umbro AoE DMG once in front of the character. This counts as Melee Weapon DMG.
>
> After casting [Finale], consume 5 stacks of [Symphony] to trigger additional Umbro AoE DMG 5 times around the character. This counts as Melee Weapon DMG.

**Sub-skills** · Symphony

### Blossom Ball

Buff skill

> Creates a [Blossom Ball] field that follows the caster. [Blossom Ball] continuously consumes Sanity, and ends when Sanity reaches 0 or when this skill is cast again. When the field ends, all [Thorns] are removed.
>
> While [Blossom Ball] is active, increases Melee Weapon CRIT DMG, grants Hitstun immunity, and triggers [Waltz] once per second.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 20 | Skill Efficiency |  |  |
| Sanity Cost per second | 30 | Skill Efficiency, Skill Duration |  |  |
| CRIT Damage Boost |  | Skill Intensity |  |  |
| [Blossom Ball] Radius | 10m | Skill Range |  |  |
| [Waltz]Path DMG |  |  | 5 | 15 |
| [Waltz]Path DMG Radius | 3m | Skill Range |  |  |

**Waltz**

> Consume 1 stack of [Reprise] to summon a doll at the edge of the field. The doll then dashes forward at high speed, dealing Umbro DMG to enemies in its path. This counts as Melee Weapon DMG. Gain 1 stack of [Thorns], up to 12 stacks.
>
> If [Reprise] is not active, or while casting [Finale], gain 1 stack of [Reprise] instead.

**Sub-skills** · Waltz

### Invitation of Blossoms

Passive

> When Melee Weapon DMG dealt by the caster lands a CRIT, the target becomes a [Courtly Marionette], and the caster gains 1 stack of [Reprise], up to 42 stacks. This effect can grant [Reprise] only once at regular intervals.
>
> When the target has 6 or more stacks of [Thorns], the caster's Melee Weapon Charged Attack is replaced with [Finale].

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| [Reprise] Cooldown | 1s/Melee Weapon ATK Speed |  |  |  |
| [Courtly Marionette] Duration | 6s | Skill Duration |  |  |
| [Finale]Charged Attack DMG | 99%+7%× [Thorns] Stacks · 120%+8%× [Thorns] Stacks · 141%+9%× [Thorns] Stacks · 162%+10%× [Thorns] Stacks · 183%+11%× [Thorns] Stacks · 204%+12%× [Thorns] Stacks · 225%+13%× [Thorns] Stacks · 246%+14%× [Thorns] Stacks · 267%+15%× [Thorns] Stacks · 288%+16%× [Thorns] Stacks · 309%+17%× [Thorns] Stacks · 330%+18%× [Thorns] Stacks · 351%+19%× [Thorns] Stacks · 372%+20%× [Thorns] Stacks · 393%+21%× [Thorns] Stacks · 414%+22%× [Thorns] Stacks · 435%+23%× [Thorns] Stacks · 456%+24%× [Thorns] Stacks · 477%+25%× [Thorns] Stacks · 498%+26%× [Thorns] Stacks · 519%+27%× [Thorns] Stacks · 540%+28%× [Thorns] Stacks · 561%+29%× [Thorns] Stacks · 582%+30%× [Thorns] Stacks · 603%+31%× [Thorns] Stacks · 624%+32%× [Thorns] Stacks · 645%+33%× [Thorns] Stacks · 666%+34%× [Thorns] Stacks · 687%+35%× [Thorns] Stacks · 708%+36%× [Thorns] Stacks |  | 25 | 105 |
| DMG Radius | 6m | Skill Range |  |  |

**Courtly Marionette**

> Units turned into [Courtly Marionettes] cannot act and are treated as being under a control effect.

**Finale**

> Consume all [Thorns] stacks to deal Umbro AoE DMG. The damage multiplier increases based on the number of stacks consumed. This counts as Melee Weapon DMG of a Charged Attack.

### Entranced

Passive

> Each stack of [Symphony] or [Reprise] consumed restores 1 Sanity.

### Scales of Justice

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases ATK for self and Umbro allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | Casting [Petit Pas] or [Grand Jeté] grants an additional 5 stack of [Symphony]. Each stack of [Symphony] consumed grants 1 stack of [Reprise]. While [Symphony] is active, Melee Weapon CRIT Rate increases by 75%. |
| Intron 2 | [Invitation of Blossoms] can now grant up to 2 stacks of [Reprise] per trigger. For every 6 stacks of [Reprise] the caster has, [Waltz]'s cooldown is reduced by 0.1s, down to a minimum of 0.5s. |
| Intron 3 | [Petal Pirouette] Level +2, [Invitation of Blossoms] Level +1. |
| Intron 4 | Sanity restored by [Entranced] increases to 3, and gains 2 additional Combo Points. |
| Intron 5 | [Blossom Ball] Level +2, [Invitation of Blossoms] Level +1. |
| Intron 6 | During [Blossom Ball], PEN stats increase by 30%. When casting [Finale], if [Thorns] is not at 12 stacks, immediately consume an equal number of [Reprise] stacks to make up the difference.<br>After casting [Finale], immediately trigger [Waltz] 5 times. These triggers are treated as though [Reprise] is active and do not consume [Reprise]. |

## Ascension

Ascension material sets 1 through 6 correspond to expedition trait stages 0 through 5, respectively.

| Set | Materials |
| --- | --- |
| 1 | Coin ×4160, Filthoid Clot ×10, Rust-Etched Dagger ×5 |
| 2 | Coin ×8320, Statue Debris ×5, Obsidian Key ×7 |
| 3 | Coin ×13040, Statue Debris ×10, Obsidian Key ×15 |
| 4 | Coin ×27760, Statue Debris ×20, Tome of the Noclunism Ritual ×6 |
| 5 | Coin ×65280, Statue Debris ×40, Tome of the Noclunism Ritual ×12 |
| 6 | Coin ×194400, Statue Debris ×80, Tome of the Noclunism Ritual ×25 |
| Total | Coin ×312960, Filthoid Clot ×10, Rust-Etched Dagger ×5, Statue Debris ×155, Obsidian Key ×22, Tome of the Noclunism Ritual ×43 |
