---
title: "Lisbell"
description: "Lisbell is a Lumino character using the Greatsword and Shotgun, added in version 1.0."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Lisbell is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2025-10-28"
aliases:
  - "莉茲貝爾"
  - "莉兹贝尔"
  - "リズベル"
  - "리사벨"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-lzbe.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![Lisbell](/art/characters/lisbell.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Lumino |
| Weapon proficiency | Greatsword, Shotgun |
| Roles | DPS |
| Combat tags | Consonance Weapon, Weapon DMG |
| Faction | The Elysian Church |
| Title | Patience·Petulance |
| Birthplace | The Elysian Church |
| Birthday | August 8 |
| Voice actor (Chinese) | 蔡书瑾 |
| Voice actor (Japanese) | 阿澄 佳奈 |
| Voice actor (English) | Penelope Rawlins |
| Voice actor (Korean) | 김수영 |
| Version added | 1.0 (2025-10-28) |
| How obtained | Free with “Secret Letter: Lisbell” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Lisbell: Profile](/profiles/lisbell/) |

## Expedition traits

| Ascension stage at unlock (0 = initial) | Trait | Trait level |
| --- | --- | --- |
| 0 | Adventurer | 1 |
| 2 | Impression: Empathy | 1 |
| 4 | Impression: Empathy | 2 |

## Consonance weapon

| Item | Value |
| --- | --- |
| Name | Samael |
| Weapon type | Greatsword (Melee Consonance Weapon) |
| Damage type | Smash |
| Weapon CRIT Chance | 20% |
| CRIT Damage | 200% |
| Weapon Trigger Probability | 25% |

## Skill upgrade materials

Each upgrade cost applies separately to **In the Name of Patience**, **That's It!** and **Hmph!!**.

| Upgrade order | Materials per skill |
| --- | --- |
| 1 | Coin ×1120, Filthoid Clot ×3, Statue Debris ×1 |
| 2 | Coin ×2080, Filthoid Clot ×6, Statue Debris ×2 |
| 3 | Coin ×2560, Filthoid Clot ×9, Statue Debris ×3, Luno Memento ×4 |
| 4 | Coin ×5840, Filthoid Clot ×15, Statue Debris ×5, Luno Memento ×6 |
| 5 | Coin ×7200, Filthoid Clot ×30, Statue Debris ×10, Luno Memento ×8 |
| 6 | Coin ×24000, Luno Memento ×10, Filthoid Tentacle ×6, Ring of Chronal Reversion ×1 |
| 7 | Coin ×37600, Luno Memento ×10, Filthoid Tentacle ×8, Ring of Chronal Reversion ×1 |
| 8 | Coin ×72000, Filthoid Polymer ×1, Ring of Chronal Reversion ×2, Twilight Tread ×1 |
| 9 | Coin ×136000, Filthoid Polymer ×2, Ring of Chronal Reversion ×2, Twilight Tread ×1 |
| Total per skill | Coin ×288400, Filthoid Clot ×63, Statue Debris ×21, Luno Memento ×38, Filthoid Tentacle ×14, Ring of Chronal Reversion ×6, Filthoid Polymer ×3, Twilight Tread ×2 |

## Skills

### In the Name of Patience

Damage skill

> Lunges forward, dealing Lumino AoE DMG 3 times along the path, then slams down to deal more Lumino AoE damage.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 15 | Skill Efficiency |  |  |
| DMG | 274%×3+667% · 334%×3+815% · 394%×3+963% · 454%×3+1111% · 514%×3+1259% · 574%×3+1407% · 634%×3+1555% · 694%×3+1703% · 754%×3+1851% · 814%×3+1999% · 874%×3+2147% · 934%×3+2295% · 994%×3+2443% · 1054%×3+2591% · 1114%×3+2739% · 1174%×3+2887% · 1234%×3+3035% · 1294%×3+3183% · 1354%×3+3331% · 1414%×3+3479% · 1474%×3+3627% · 1534%×3+3775% · 1594%×3+3923% · 1654%×3+4071% · 1714%×3+4219% · 1774%×3+4367% · 1834%×3+4515% · 1894%×3+4663% · 1954%×3+4811% · 2014%×3+4959% | Skill Intensity | 80 | 28 |
| DMG Radius | 6m | Skill Range |  |  |

### That's It!

Buff skill

> Switches the user's melee weapon to [Samael], dealing Lumino DMG to enemies ahead. While wielding [Samael], use the skill is used again to withdraw [Samael].
>
> Normal Attacks with [Samael] chain up to 4 hits.
>
> While wielding [Samael], hold attack to charge — Sanity is consumed over time. While charging, gains [Impatience], generating combo points every 0.5s.
>
> Releasing attack, reaching max Combo Level, or running out of Sanity unleashes a powerful Charged Attack, dealing Lumino AoE DMG to enemies ahead.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 10 | Skill Efficiency |  |  |
| [Samael]1-Hit DMG |  | Skill Intensity | 25 | 42 |
| [Samael]2-Hit DMG |  | Skill Intensity | 25 | 49 |
| [Samael]3-Hit DMG | 200%×2 · 223%×2 · 246%×2 · 269%×2 · 292%×2 · 315%×2 · 338%×2 · 361%×2 · 384%×2 · 407%×2 · 430%×2 · 453%×2 · 476%×2 · 499%×2 · 522%×2 · 545%×2 · 568%×2 · 591%×2 · 614%×2 · 637%×2 · 660%×2 · 683%×2 · 706%×2 · 729%×2 · 752%×2 · 775%×2 · 798%×2 · 821%×2 · 844%×2 · 867%×2 | Skill Intensity | 15 | 24 |
| [Samael]4-Hit DMG | 189%+566% · 210%+629% · 231%+692% · 252%+755% · 273%+818% · 294%+881% · 315%+944% · 336%+1007% · 357%+1070% · 378%+1133% · 399%+1196% · 420%+1259% · 441%+1322% · 462%+1385% · 483%+1448% · 504%+1511% · 525%+1574% · 546%+1637% · 567%+1700% · 588%+1763% · 609%+1826% · 630%+1889% · 651%+1952% · 672%+2015% · 693%+2078% · 714%+2141% · 735%+2204% · 756%+2267% · 777%+2330% · 798%+2393% | Skill Intensity | 80 | 60 |
| [Samael]Normal Hit DMG Radius | 3m |  |  |  |
| [Samael]Plunge DMG |  |  | 33 |  |
| [Samael]Sliding Attack DMG |  |  | 47 |  |
| [Samael]Charged Attack DMG |  | Skill Intensity | 80 | 120 |
| [Samael]Charged Attack Damage: Level S | 179%+848% · 199%+943% · 219%+1038% · 239%+1133% · 259%+1228% · 279%+1323% · 299%+1418% · 319%+1513% · 339%+1608% · 359%+1703% · 379%+1798% · 399%+1893% · 419%+1988% · 439%+2083% · 459%+2178% · 479%+2273% · 499%+2368% · 519%+2463% · 539%+2558% · 559%+2653% · 579%+2748% · 599%+2843% · 619%+2938% · 639%+3033% · 659%+3128% · 679%+3223% · 699%+3318% · 719%+3413% · 739%+3508% · 759%+3603% | Skill Intensity | 80 | 120 |
| [Samael]Charged Attack AoE | 6m×6m |  |  |  |
| [Samael]Continuously Consumes Sanity while Charging | 25 | Skill Efficiency |  |  |
| [Samael]Sanity Cost While Charging | 15 | Skill Efficiency |  |  |
| [Samael]Gains Combo Points while Charging | 10 |  |  |  |
| [Samael]Reduced Damage Taken under [Impatience] | 30% |  |  |  |
| Skill DMG |  | Skill Intensity | 30 | 50 |
| Skill DMG Radius | 10m | Skill Range |  |  |

**Impatience**

> Grants immunity to Hitstun and reduces Damage Taken.

**Sub-skills** · Impatience

### Hmph!!

Passive

> When Combo Level increases, deals Lumino DMG to nearby enemies and enhances [Samael].
>
> At Combo Levels C/B/A/S, [Samael] gains Enhancement Lv.1/2/3/4 respectively. If Combo Level drops, the current Enhancement Level persists for a short time.
>
> While [Samael] is enhanced, the user's Consonance Weapon gains increased ATK Range and Trigger Probability based on the Enhancement Level.

| Skill parameter | Values in data order | Affected by | Toughness Damage |
| --- | --- | --- | --- |
| DMG |  | Skill Intensity | 45 |
| DMG Radius | 6m | Skill Range |  |
| +Weapon Attack Range | 1.2×[Samael] Enhancement Level |  |  |
| Trigger Probability Boost | 14%×[Samael] Enhancement Level · 18%×[Samael] Enhancement Level · 22%×[Samael] Enhancement Level · 26%×[Samael] Enhancement Level · 30%×[Samael] Enhancement Level · 34%×[Samael] Enhancement Level · 38%×[Samael] Enhancement Level · 42%×[Samael] Enhancement Level · 46%×[Samael] Enhancement Level · 50%×[Samael] Enhancement Level · 54%×[Samael] Enhancement Level · 58%×[Samael] Enhancement Level · 62%×[Samael] Enhancement Level · 66%×[Samael] Enhancement Level · 70%×[Samael] Enhancement Level · 74%×[Samael] Enhancement Level · 78%×[Samael] Enhancement Level · 82%×[Samael] Enhancement Level · 86%×[Samael] Enhancement Level · 90%×[Samael] Enhancement Level · 94%×[Samael] Enhancement Level · 98%×[Samael] Enhancement Level · 102%×[Samael] Enhancement Level · 106%×[Samael] Enhancement Level · 110%×[Samael] Enhancement Level · 114%×[Samael] Enhancement Level · 118%×[Samael] Enhancement Level · 122%×[Samael] Enhancement Level · 126%×[Samael] Enhancement Level · 130%×[Samael] Enhancement Level |  |  |
| [Samael] Enhancement Duration | 12s | Skill Duration |  |

### Can't Keep My Cool!!!

Passive

> Unleashing [Samael]'s Charged Attack at Combo Level S extends [Impatience] duration.

| Skill parameter | Values in data order | Affected by |
| --- | --- | --- |
| [Impatience] Duration | 12s | Skill Duration |

### Crimson Radiance

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases ATK for self and Lumino allies.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | Using [In the Name of Patience] increases Character ATK by 35% for 15s. |
| Intron 2 | When damage triggers a bonus effect, gain 1 additional combo point. |
| Intron 3 | [In the Name of Patience] Level +2, [Hmph!!] Level +1 |
| Intron 4 | When Combo Level increases, gains 5 additional combo points. |
| Intron 5 | [That's It!] Level +2, [Hmph!!] Level +1 |
| Intron 6 | After using [That's It!] or [Samael]'s Charged Attack, gains 30% additional Lumino Damage for 15 seconds. |
| Intron 7 | [Samael]'s Charged Attack restores 90% of the Combo Points consumed.<br>After using [Samael]'s Charged Attack at Combo Level S, gain 1 stack of [Impulse] for 10s, stacking up to 5 times. Gaining a stack refreshes the duration.<br>Each stack of [Impulse] grants 12% Skill Intensity and 5% PEN stats. |

## Ascension

Ascension material sets 1 through 6 correspond to expedition trait stages 0 through 5, respectively.

| Set | Materials |
| --- | --- |
| 1 | Coin ×4160, Filthoid Clot ×10, Lense of Enlightenment ×5 |
| 2 | Coin ×8320, Statue Debris ×5, Golden Floriated Diadem ×7 |
| 3 | Coin ×13040, Statue Debris ×10, Golden Floriated Diadem ×15 |
| 4 | Coin ×27760, Statue Debris ×20, Copy of Elysian Hymnal ×6 |
| 5 | Coin ×65280, Statue Debris ×40, Copy of Elysian Hymnal ×12 |
| 6 | Coin ×194400, Statue Debris ×80, Copy of Elysian Hymnal ×25 |
| Total | Coin ×312960, Filthoid Clot ×10, Lense of Enlightenment ×5, Statue Debris ×155, Golden Floriated Diadem ×22, Copy of Elysian Hymnal ×43 |
