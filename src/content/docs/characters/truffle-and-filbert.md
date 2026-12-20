---
title: "Truffle and Filbert"
description: "Truffle and Filbert is an Anemo character using the Polearm and Bow, added in version 1.0."
appliesTo: "Duet Night Abyss 1.8, global service; names and game text from the client data at commit cf0dd61f26"
caveat: "Truffle and Filbert is not pulled from a gacha: the character comes free with its Secret Letter from Covert Commissions, or from the Shop."
lastVerified: 2026-12-20
effectiveDate: "2025-10-28"
aliases:
  - "松露與榛子"
  - "松露与榛子"
  - "トリュフ&ヘーゼルナッツ"
  - "트러플과 헤이즐넛"
art:
  - title: "Official site (global): Characters"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "Image file"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-slyzz.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![Truffle and Filbert](/art/characters/truffle-and-filbert.webp)

## Basic information

| Item | Value |
| --- | --- |
| Element | Anemo |
| Weapon proficiency | Polearm, Bow |
| Roles | Support, Healing |
| Combat tags | Max HP |
| Faction | The Elysian Church |
| Title | Chop-Chop, Commissaries! |
| Birthplace | The Elysian Church |
| Birthday | June 1 |
| Voice actor (Chinese) | 蔡海婷 |
| Voice actor (Japanese) | 豊崎愛生 |
| Voice actor (English) | Lizzie Waterworth-Santo |
| Voice actor (Korean) | 강새봄 |
| Version added | 1.0 (2025-10-28) |
| How obtained | Free with “Secret Letter: Truffle and Filbert” from Covert Commissions, or bought in the Shop |
| Profile and voice lines | [Truffle and Filbert: Profile](/profiles/truffle-and-filbert/) |

## Expedition traits

| Ascension stage at unlock (0 = initial) | Trait | Trait level |
| --- | --- | --- |
| 0 | Impression: Empathy | 1 |
| 2 | Tamer | 1 |
| 4 | Fortune Favour | 1 |

## Skill upgrade materials

Each upgrade cost applies separately to **Trotters Trot-Trot**, **Tummy Full, Hands Full** and **Chop-Chop, Commissaries!**.

| Upgrade order | Materials per skill |
| --- | --- |
| 1 | Coin ×1400, Vermilion Teardrop ×3, Snowswift Tail Feather ×1 |
| 2 | Coin ×2600, Vermilion Teardrop ×6, Snowswift Tail Feather ×2 |
| 3 | Coin ×3200, Vermilion Teardrop ×9, Snowswift Tail Feather ×3, Luno Memento ×4 |
| 4 | Coin ×7300, Vermilion Teardrop ×15, Snowswift Tail Feather ×5, Luno Memento ×6 |
| 5 | Coin ×9000, Vermilion Teardrop ×30, Snowswift Tail Feather ×10, Luno Memento ×8 |
| 6 | Coin ×30000, Luno Memento ×10, Sacred Candle ×6, Ring of Justice Rekindled ×1 |
| 7 | Coin ×47000, Luno Memento ×10, Sacred Candle ×8, Ring of Justice Rekindled ×1 |
| 8 | Coin ×90000, Serum Syringe ×1, Ring of Justice Rekindled ×2, Twilight Tread ×1 |
| 9 | Coin ×170000, Serum Syringe ×2, Ring of Justice Rekindled ×2, Twilight Tread ×1 |
| Total per skill | Coin ×360500, Vermilion Teardrop ×63, Snowswift Tail Feather ×21, Luno Memento ×38, Sacred Candle ×14, Ring of Justice Rekindled ×6, Serum Syringe ×3, Twilight Tread ×2 |

## Skills

### Trotters Trot-Trot

Damage skill

> Commands [Filbert] to charge forwards, dealing Anemo Damage to enemies in the path. Upon hitting any obstacles, triggers Anemo AoE Damage at the endpoint. While this skill is active, heals Truffle and allies, and increases their damage.
>
> When Truffle rides on [Filbert], this skill is replaced with [Trotters Charge-Charge].

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| [Trotters Trot-Trot]Sanity Cost | 20 | Skill Efficiency |  |  |
| [Trotters Trot-Trot]Path DMG | 14%Max HP+15 · 18%Max HP+19 · 22%Max HP+23 · 26%Max HP+27 · 30%Max HP+31 · 34%Max HP+35 · 38%Max HP+39 · 42%Max HP+43 · 46%Max HP+47 · 50%Max HP+51 · 54%Max HP+55 · 58%Max HP+59 · 62%Max HP+63 · 66%Max HP+67 · 70%Max HP+71 · 74%Max HP+75 · 78%Max HP+79 · 82%Max HP+83 · 86%Max HP+87 · 90%Max HP+91 · 94%Max HP+95 · 98%Max HP+99 · 102%Max HP+103 · 106%Max HP+107 · 110%Max HP+111 · 114%Max HP+115 · 118%Max HP+119 · 122%Max HP+123 · 126%Max HP+127 · 130%Max HP+131 | Skill Intensity | 100 | 56 |
| [Trotters Trot-Trot]Endpoint DMG | 14%Max HP+15 · 18%Max HP+19 · 22%Max HP+23 · 26%Max HP+27 · 30%Max HP+31 · 34%Max HP+35 · 38%Max HP+39 · 42%Max HP+43 · 46%Max HP+47 · 50%Max HP+51 · 54%Max HP+55 · 58%Max HP+59 · 62%Max HP+63 · 66%Max HP+67 · 70%Max HP+71 · 74%Max HP+75 · 78%Max HP+79 · 82%Max HP+83 · 86%Max HP+87 · 90%Max HP+91 · 94%Max HP+95 · 98%Max HP+99 · 102%Max HP+103 · 106%Max HP+107 · 110%Max HP+111 · 114%Max HP+115 · 118%Max HP+119 · 122%Max HP+123 · 126%Max HP+127 · 130%Max HP+131 | Skill Intensity | 100 | 56 |
| [Trotters Trot-Trot]Endpoint DMG Radius | 6m | Skill Range |  |  |
| [Trotters Trot-Trot]Healing | 1.6%Max HP+30 | Skill Intensity |  |  |
| [Trotters Trot-Trot]DMG Boost Duration | 6s | Skill Duration |  |  |
| [Trotters Charge-Charge]Sanity Cost per Second | 6 | Skill Efficiency |  |  |
| [Trotters Charge-Charge]Endpoint DMG | 119%Max HP+125 · 146%Max HP+152 · 173%Max HP+179 · 200%Max HP+206 · 227%Max HP+233 · 254%Max HP+260 · 281%Max HP+287 · 308%Max HP+314 · 335%Max HP+341 · 362%Max HP+368 · 389%Max HP+395 · 416%Max HP+422 · 443%Max HP+449 · 470%Max HP+476 · 497%Max HP+503 · 524%Max HP+530 · 551%Max HP+557 · 578%Max HP+584 · 605%Max HP+611 · 632%Max HP+638 · 659%Max HP+665 · 686%Max HP+692 · 713%Max HP+719 · 740%Max HP+746 · 767%Max HP+773 · 794%Max HP+800 · 821%Max HP+827 · 848%Max HP+854 · 875%Max HP+881 · 902%Max HP+908 | Skill Intensity | 100 | 56 |
| [Trotters Charge-Charge]Endpoint DMG Radius | 6m | Skill Range |  |  |

**Trotters Charge-Charge**

> Hold for a sustained charge, continuously consuming Sanity and dealing Anemo Damage to enemies in the path. Upon hitting any obstacle, Filbert stops charging, dealing AoE Anemo Damage at the endpoint.

**Sub-skills** · Trotters Charge-Charge

### Tummy Full, Hands Full

Buff skill

> Truffle rides on [Filbert] and gains 100 points of [Passion For Work] and a Movement Speed boost, dealing Anemo Damage to enemies in the path when moving.
>
> When riding on [Filbert], Truffle is unable to use any weapon but can command [Filbert] to attack. When this skill is used again, Truffle dismounts and unleashes [Trotters Trot-Trot] once.

| Skill parameter | Values in data order | Affected by | Toughness Damage | Boss Toughness Damage |
| --- | --- | --- | --- | --- |
| Sanity Cost | 60 | Skill Efficiency |  |  |
| Path DMG | 119%Max HP+125 · 146%Max HP+152 · 173%Max HP+179 · 200%Max HP+206 · 227%Max HP+233 · 254%Max HP+260 · 281%Max HP+287 · 308%Max HP+314 · 335%Max HP+341 · 362%Max HP+368 · 389%Max HP+395 · 416%Max HP+422 · 443%Max HP+449 · 470%Max HP+476 · 497%Max HP+503 · 524%Max HP+530 · 551%Max HP+557 · 578%Max HP+584 · 605%Max HP+611 · 632%Max HP+638 · 659%Max HP+665 · 686%Max HP+692 · 713%Max HP+719 · 740%Max HP+746 · 767%Max HP+773 · 794%Max HP+800 · 821%Max HP+827 · 848%Max HP+854 · 875%Max HP+881 · 902%Max HP+908 | Skill Intensity | 100 | 14 |
| Filbert 1-Hit DMG | 126%Max HP+132 · 155%Max HP+161 · 184%Max HP+190 · 213%Max HP+219 · 242%Max HP+248 · 271%Max HP+277 · 300%Max HP+306 · 329%Max HP+335 · 358%Max HP+364 · 387%Max HP+393 · 416%Max HP+422 · 445%Max HP+451 · 474%Max HP+480 · 503%Max HP+509 · 532%Max HP+538 · 561%Max HP+567 · 590%Max HP+596 · 619%Max HP+625 · 648%Max HP+654 · 677%Max HP+683 · 706%Max HP+712 · 735%Max HP+741 · 764%Max HP+770 · 793%Max HP+799 · 822%Max HP+828 · 851%Max HP+857 · 880%Max HP+886 · 909%Max HP+915 · 938%Max HP+944 · 967%Max HP+973 | Skill Intensity | 40 | 14 |
| Filbert 2-Hit DMG | 158%Max HP+156 · 193%Max HP+192 · 228%Max HP+228 · 263%Max HP+264 · 298%Max HP+300 · 333%Max HP+336 · 368%Max HP+372 · 403%Max HP+408 · 438%Max HP+444 · 473%Max HP+480 · 508%Max HP+516 · 543%Max HP+552 · 578%Max HP+588 · 613%Max HP+624 · 648%Max HP+660 · 683%Max HP+696 · 718%Max HP+732 · 753%Max HP+768 · 788%Max HP+804 · 823%Max HP+840 · 858%Max HP+876 · 893%Max HP+912 · 928%Max HP+948 · 963%Max HP+984 · 998%Max HP+1020 · 1033%Max HP+1056 · 1068%Max HP+1092 · 1103%Max HP+1128 · 1138%Max HP+1164 · 1173%Max HP+1200 | Skill Intensity | 60 | 14 |
| Filbert Plunge DMG | 122%Max HP+128 · 150%Max HP+156 · 178%Max HP+184 · 206%Max HP+212 · 234%Max HP+240 · 262%Max HP+268 · 290%Max HP+296 · 318%Max HP+324 · 346%Max HP+352 · 374%Max HP+380 · 402%Max HP+408 · 430%Max HP+436 · 458%Max HP+464 · 486%Max HP+492 · 514%Max HP+520 · 542%Max HP+548 · 570%Max HP+576 · 598%Max HP+604 · 626%Max HP+632 · 654%Max HP+660 · 682%Max HP+688 · 710%Max HP+716 · 738%Max HP+744 · 766%Max HP+772 · 794%Max HP+800 · 822%Max HP+828 · 850%Max HP+856 · 878%Max HP+884 · 906%Max HP+912 · 934%Max HP+940 | Skill Intensity | 60 | 14 |

**Passion For Work**

> [Passion For Work] loses 5 point per second, and restores 1 when dealing damage upon knocking into a target. During [Trotters Charge-Charge], [Passion For Work] will not lose. When all [Passion For Work] points drop to 0, Truffle dismounts and unleashes [Trotters Trot-Trot] once.

**Sub-skills** · Passion For Work

### Chop-Chop, Commissaries!

Passive

> Gains 1 stack of [Heavyweight] for every second Truffle keeps moving, up to 10 stacks.
>
> [Heavyweight]: Increases Damage Dealt and decreases Damage Taken.

| Skill parameter | Values in data order | Affected by |
| --- | --- | --- |
| Duration | 18s | Skill Duration |

### Combat Supply

Passive

> When dealing Skill DMG, there is a chance to drop 1 [Ammo Supply Chest].

### Peep & Peck

Combat Partner

> [Available only when deployed as a Combat Partner]
>
> Increases Resolve for self and allies if 2 or more characters on the team share the same element.

## Introns

| Introns | Value |
| --- | --- |
| Intron 1 | Decreases the losing speed of [Passion For Work] by 50%. |
| Intron 2 | When using a skill, applies an Attack boost equivalent to 3% of Truffle's Max HP to her teammates for 10s, with a maximum boost of 300. |
| Intron 3 | [Trotters Trot-Trot] Level +2; [Chop-Chop, Commissaries!] Level +1. |
| Intron 4 | Increases the stack cap of [Heavyweight] to 20. When Truffle starts mounting [Filbert], gains 20 stacks of [Heavyweight]. |
| Intron 5 | [Tummy Full, Hands Full] Level +2; [Chop-Chop, Commissaries!] Level +1. |
| Intron 6 | After picking up [Activated Sal Volatile], [Tranquilizer Dewdrop], or [Ammo Supply Chest], Truffle gains 1 stack that increases her Skill Intensity by 45% for 15s, up to 3 stacks. |

## Ascension

Ascension material sets 1 through 6 correspond to expedition trait stages 0 through 5, respectively.

| Set | Materials |
| --- | --- |
| 1 | Coin ×5200, Vermilion Teardrop ×10, Withered Bough ×5 |
| 2 | Coin ×10400, Snowswift Tail Feather ×5, Galeweaver ×7 |
| 3 | Coin ×16300, Snowswift Tail Feather ×10, Galeweaver ×15 |
| 4 | Coin ×34700, Snowswift Tail Feather ×20, Oceanifly ×6 |
| 5 | Coin ×81600, Snowswift Tail Feather ×40, Oceanifly ×12 |
| 6 | Coin ×243000, Snowswift Tail Feather ×80, Oceanifly ×25 |
| Total | Coin ×391200, Vermilion Teardrop ×10, Withered Bough ×5, Snowswift Tail Feather ×155, Galeweaver ×22, Oceanifly ×43 |
