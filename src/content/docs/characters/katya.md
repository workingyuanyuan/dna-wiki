---
title: "Katya"
description: "Katya is a Pyro character using the Whipblade and Pistol, added in version 1.8."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Katya is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2026-12-01"
aliases:
  - "卡嘉"
  - "カーチャ"
  - "카지아"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-kajia.webp
sources:
  - title: "December 1, 2026 [Where the Whistle Calls] Version Update Notes"
    url: https://store.steampowered.com/news/app/3950020/view/1850460853001414
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
  - title: "Client data, weapons (weapon.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/weapon.data.ts
---

![Katya](/art/characters/katya.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Pyro |
| Weapon proficiency | Whipblade, Pistol |
| Roles | DPS, Support |
| Combat tags | Skill DMG Dealt |
| Faction | The Forsakens |
| Associated weapon | [The Genius's Rhapsody](/weapons/the-geniuss-rhapsody/) |
| Title | Beast-King of the Rabble |
| Birthplace | The Hyperborean Empire |
| Birthday | December 8 |
| Voice actor (Chinese) | 闫夜桥 |
| Voice actor (Japanese) | 長谷川育美 |
| Voice actor (English) | Holly Earl |
| Voice actor (Korean) | 민아 |
| Version added | 1.8 (2026-12-01) |
| How obtained | Free with “Secret Letter: Katya” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Katya: Profile](/profiles/katya/) |

## Skills

### Today's Surprise!

Damage skill

> Throws a bomb forward that bounces once before exploding. It deals Pyro Damage to enemies in its path and whenever it bounces or explodes.
>
> If [Kitty Cannons] are active and more than 20 metres away from Katya, using [Today's Surprise!] recreates a [Kitty Cannon] at her current location.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 24 | Skill Efficiency |  |  |
| Bounce DMG |  | Skill Intensity | 100 | 5 |
| Bounce DMG Range | 3m | Skill Range |  |  |
| Explosion DMG |  | Skill Intensity | 100 | 15 |
| Explosion DMG Range | 6m | Skill Range |  |  |
| Collision DMG |  | Skill Intensity | 5 |  |

### Ready, Aim, Meow!

Damage skill

> Summons 3 small [Kitty Cannons] in front of her to assist in combat.
>
> [Kitty Cannons] continuously consume Sanity and [Destructive Inspiration] while active. The [Kitty Cannons] are recalled when Sanity drops to 0 or when you press and hold the Ultimate Skill button.
>
> While [Destructive Inspiration] is above 0, [Kitty Cannons] gain a damage bonus.
>
> [Kitty Cannons] have three attack modes: [Rapid Fire Mode], [Piercing Mode], and [Bombardment Mode]. Press the Ultimate Skill button to switch between modes. Each mode grants different buffs to Katya and her allies.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 20 | Skill Efficiency |  |  |
| Sanity Cost per second | 20 | Skill Efficiency, Skill Duration |  |  |
| [Destructive Inspiration] Cost per Second | 20 |  |  |  |
| [Rapid Fire Mode] DMG |  | Skill Intensity | 3 |  |
| [Piercing Mode] DMG |  | Skill Intensity | 100 | 15 |
| [Bombardment Mode] DMG |  | Skill Intensity | 100 | 12 |
| [Bombardment Mode] DMG Range | 6m | Skill Range |  |  |

**Rapid Fire Mode**

> Continuously fires small projectiles that deal damage to enemies hit. This mode grants a Skill SPD Boost.

**Piercing Mode**

> Fires 1 piercing projectile that passes through enemies hit, dealing DMG. This mode grants an ATK SPD Boost.

**Bombardment Mode**

> Fires 1 bomb that explodes upon hitting an enemy or the ground, dealing damage to nearby enemies. This mode grants a Pyro DMG Boost.

**Sub-skills** · Rapid Fire Mode, Piercing Mode

### Love at First Mark!

Passive

> Katya can hold up to 600 [Destructive Inspiration]. Each use of [Today's Surprise!] grants 30 [Destructive Inspiration].
>
> When Katya's [Kitty Cannons] deal damage to enemies, they apply 1 [Ashen Mark] to the target. When enemies with [Ashen Mark] takes Pyro DMG from Katya's allies, [Ashen Mark] triggers, dealing 1 instance of DMG from Katya. After [Ashen Mark] is triggered, it cannot be reapplied to the same enemy for 2s.

| Skill parameter | Affected by | Toughness Damage |
| --- | --- | --- |
| [Ashen Mark] DMG | Skill Intensity | 20 |

### It's on Fire!

Combat Partner

> When Katya's skills deal damage, they have a chance to apply a Pyro bonus effect to the target based on the ranged weapon's trigger probability.

| Skill parameter | Values in data order |
| --- | --- |
| Effect Trigger Probability | 100%Ranged Weapon Trigger Probability |

### Novelty

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases Skill DMG for the user and allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | Starts with 300 [Destructive Inspiration]. When a weapon attack triggers an elemental bonus effect, gains 2 [Destructive Inspiration]. |
| Intron 2 | Increases Skill DMG by [Multishot] × 6% (independent), up to 30%. |
| Intron 3 | [Today's Surprise!] Level +2; [Love at First Mark!] Level +1. |
| Intron 4 | When [Ashen Mark] triggers, the marked target gains 1 stack of [Pyro Disruption]. |
| Intron 5 | [Ready, Aim, Meow!] Level +2; [Love at First Mark!] Level +1. |
| Intron 6 | When [Destructive Inspiration] exceeds 300, Katya gains 50% PEN stats. |

## Ascension

| Stage | Materials |
| --- | --- |
| 1 | Coin ×4160, Damaged Sal Volatile ×10, Flame Lizard Scale ×5 |
| 2 | Coin ×8320, Fuel Reagent ×5, Everbright Flame ×7 |
| 3 | Coin ×13040, Fuel Reagent ×10, Everbright Flame ×15 |
| 4 | Coin ×27760, Fuel Reagent ×20, Fire-Tempered Shackles ×6 |
| 5 | Coin ×65280, Fuel Reagent ×40, Fire-Tempered Shackles ×12 |
| 6 | Coin ×194400, Fuel Reagent ×80, Fire-Tempered Shackles ×25 |
| Total | Coin ×312960, Damaged Sal Volatile ×10, Flame Lizard Scale ×5, Fuel Reagent ×155, Everbright Flame ×22, Fire-Tempered Shackles ×43 |
