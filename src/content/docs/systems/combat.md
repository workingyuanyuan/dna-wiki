---
title: Damage Formula
description: "Damage in Duet Night Abyss is a base value multiplied by DEF, element, HP, bonus and CRIT terms."
aliases:
  - "Combat formulas"
  - "DMG formula"
  - "傷害公式"
  - "傷害計算"
  - "乘區"
  - "伤害公式"
  - "伤害计算"
  - "乘区"
  - "ダメージ計算式"
  - "ダメージ計算"
  - "대미지 공식"
  - "데미지 공식"
appliesTo: "Global service: formulas and tests of 2025-11-05 to 2026-02-13; game text and values of the client data at cf0dd61f26 (version 1.8)"
caveat: "Every hit varies at random by up to 5% either way, so one number on screen neither proves nor disproves a formula."
lastVerified: 2026-12-23
sources:
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client data, weapons (weapon.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/weapon.data.ts
  - title: "Client data, enemies (monster.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/monster.data.ts
  - title: "Client data, level growth (levelup.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/levelup.data.ts
  - title: "Damage functions read from the client (damage-truth.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/damage-truth.ts
  - title: "Boarhat, damage formula guide (2025-11-06)"
    url: https://boarhat.gg/games/duet-night-abyss/guide/damage-formula-guide/
  - title: "LiYnd, damage formula on Arca Live (Korean, 2025-12-24, edited 2026-02-13)"
    url: https://arca.live/b/dnabyss/157683664
  - title: "드레스타, Slash and Spike test on Arca Live (Korean, 2025-12-14)"
    url: https://arca.live/b/dnabyss/156722738
  - title: "유니짜잔, Morale and Resolve test on Arca Live (Korean, 2025-11-05)"
    url: https://arca.live/b/dnabyss/152832884
  - title: "시료, damage formula and stats on Arca Live (Korean, 2025-12-10)"
    url: https://arca.live/b/dnabyss/156347242
  - title: "All Things How, elemental weaknesses (updated 2025-11-07)"
    url: https://allthings.how/duet-night-abyss-elemental-weaknesses-how-the-advantage-chain-works/
  - title: "9Game, damage formula (Simplified Chinese, 2025-11-22)"
    url: https://www.9game.cn/ezlx/11539086.html
---

## Formula

Damage = base damage × DEF × element × Morale × Resolve × DMG Boost × CRIT × Additional DMG × damage taken × independent bonuses × off-balance × random factor.

Bonuses of one kind add together; different kinds multiply. “Game text” is wording shown in the game, “game data” a value in its files, “program code” a formula players read out of the game program, “player test” a relation found from damage numbers on screen, and “player formula” one published without its measurements.

## Base damage

| Damage | Calculation | Evidence |
| --- | --- | --- |
| Skill DMG | Character ATK × skill multiplier × Skill Intensity (100% without bonuses). Skills that scale with HP or DEF use that stat instead of ATK | Player formula[^ly][^si] |
| Weapon DMG | Hit multiplier × (character ATK + weapon ATK × Slash or Spike Bonus Effect) | Player test[^dr]; Player formula[^ly] |
| Consonance Weapon DMG | As Weapon DMG, with the Consonance Weapon’s own ATK, and also × Skill Intensity | Player formula[^ly][^si] |
| Character ATK | Base ATK × (1 + ATK bonus) × (1 + element ATK bonus). The ATK bonus of the Trial Rank adds to the other ATK bonuses | Program code[^bh]; Player formula[^ly] |
| Weapon ATK | Base ATK × (1 + weapon ATK bonus) × (1 + Slash, Spike or Smash ATK bonus) × 1.2 if the character is proficient with the weapon type | Program code[^bh]; Player formula[^ly] |

| Damage type | Bonus Effect on weapon ATK | Evidence |
| --- | --- | --- |
| Slash | × 2 against Shield | Player test[^dr]; Player formula[^ly] |
| Spike | × 1.5 against HP | Player formula[^dr][^ly] |

9Game’s formula has these two the other way round, 1.5 for Slash and 2 for Spike;[^jy] the damage measured for Slash fits 2, not 1.5.[^dr] Character ATK is not raised by either effect. A Demon Wedge that strengthens the effect by 80% multiplies it again: 2 × 1.8 = 3.6 for Slash.[^dr]

## Multipliers

| Multiplier | Calculation | Evidence |
| --- | --- | --- |
| DEF | K ÷ (K + enemy DEF × (1 − ignored DEF)). K is 300 when the character’s level is at least the enemy’s. Damage to Shield ignores DEF: × 1 | Program code[^bh][^dt]; Player formula[^ly] |
| Element | Advantaged element × 5, any other element × 0.5, enemy without an element × 1; then × (1 + PEN Stats) | Game text; Player formula[^ly] |
| Morale | 1 + Morale × HP% | Player test[^yz]; Program code[^bh] |
| Resolve | 1 + Resolve × 4 × (1 − HP%) × (1.5 − HP%); below 25% HP counts as 25% | Player test[^yz]; Program code[^bh] |
| DMG Boost | 1 + all applicable increases − decreases. Skills count Skill DMG bonuses; weapons and Consonance Weapons count Weapon DMG and attack-type bonuses | Program code[^bh]; Player formula[^ly] |
| CRIT | 1 + CRIT level × (CRIT Damage − 1) on a CRIT hit; on average 1 + CRIT Chance × (CRIT Damage − 1). Skill DMG cannot CRIT | Program code[^bh][^dt] |
| Additional DMG | 1 + the sum of all Additional DMG. It appears as a number of its own and makes its own CRIT roll | Player formula[^ly] |
| Damage taken | (1 + the sum of increases on the enemy) × (1 − each decrease), with every decrease a factor of its own | Player formula[^ly] |
| Independent bonuses | Each bonus marked “independent” is a factor of its own | Game text; Player formula[^ly] |
| Off-balance | × 1.5 while the enemy’s Stance is broken; some effects raise it | The value: Player formula[^jy]; the effects: game text |
| Random factor | 0.95 to 1.05 | Player test[^yz]; Program code[^bh] |

## Enemy DEF and level

Most ordinary enemies have 130 DEF, some, such as the Assault Private, 200, and most elite enemies 300. Enemy ATK, HP and Shield grow with level; DEF has no growth value (game data).

Against an enemy of a higher level, K is lower, and the sources disagree on how much. Boarhat and LiYnd subtract 1 per level of difference;[^bh][^ly] the client’s damage functions subtract 10 per level and count the enemy’s level as at most 80.[^dt] In both, a difference above 20 levels counts as 20.

| Enemy level above the character’s | 130 DEF | 200 DEF | 300 DEF |
| --- | --- | --- | --- |
| 0 or lower | 69.8% | 60.0% | 50.0% |
| 10, minus 1 per level | 69.0% | 59.2% | 49.2% |
| 20, minus 1 per level | 68.3% | 58.3% | 48.3% |
| 10, minus 10 per level | 60.6% | 50.0% | 40.0% |
| 20, minus 10 per level | 43.5% | 33.3% | 25.0% |

## Element and PEN

| Enemy’s element | Advantaged element[^at] |
| --- | --- |
| Hydro | Electro |
| Pyro | Hydro |
| Anemo | Pyro |
| Electro | Anemo |
| Lumino | Umbro |
| Umbro | Lumino |

- The game text gives the advantaged element 400% more damage and any other element 50% less. Boarhat gives 300% more, a factor of 4.[^bh]
- PEN Stats of 10% raise the element factor from 5 to 5.5 and from 0.5 to 0.55.[^bh][^ly] 9Game and 시료 add PEN Stats to the factor instead: 5.1 and 0.6.[^jy][^si]
- LiYnd applies the element factor to the whole weapon hit;[^ly] 9Game applies it only to the part that comes from character ATK.[^jy]

## Resolve by HP

| HP | 100% | 90% | 75% | 60% | 50% | 40% | 30% | 25% or less |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Damage per 1% Resolve | 0% | 0.24% | 0.75% | 1.44% | 2% | 2.64% | 3.36% | 3.75% |
| Damage per 1% Morale | 1% | 0.9% | 0.75% | 0.6% | 0.5% | 0.4% | 0.3% | the HP% |

9Game’s formula has 2 in place of the 4, which halves the effect of Resolve;[^jy] the damage measured at different HP gave 4.[^yz]

## CRIT above 100% and Combo Level

- Each full 100% of CRIT Chance is one CRIT level, and the rest is the chance of one more: at 150%, every hit is a CRIT and half of them are level 2.[^si][^dt] LiYnd keeps level 1 until CRIT Chance reaches 200%.[^ly]
- Charged Attack damage is multiplied by the Combo Level it is made at: D 1, C 2, B 3, A 5.[^ly][^dt] For S, LiYnd gives 8[^ly] and the client’s damage functions 9.[^dt]

## Measured weapon hits

Level 80 [Outsider](/characters/outsider/) with the level 80 Slash weapon [Wanewraith](/weapons/wanewraith/): character ATK 251.04 × (1 + 220%) = 803.33, weapon ATK 238.49, first hit 35% (105% in version 1.8), DMG Boost 54%, CRIT Damage 200%. The hits land on Shield, so DEF does not count.[^dr]

| Hit | Calculation | Result | Range with ±5% | Shown in the game |
| --- | --- | --- | --- | --- |
| No CRIT, no effect | (803.33 + 238.49) × 35% × 1.54 | 561.54 | 533.5–589.6 | 540–582 |
| CRIT | 561.54 × 2 | 1,123.08 | 1,066.9–1,179.2 | 1,080–1,159 |
| Slash Bonus Effect | (803.33 + 238.49 × 2) × 35% × 1.54 | 690.09 | 655.6–724.6 | 660–727 |
| Slash Bonus Effect, CRIT | 690.09 × 2 | 1,380.17 | 1,311.2–1,449.2 | 1,327–1,431 |
| Slash Bonus Effect, effect +80% | (803.33 + 238.49 × 3.6) × 35% × 1.54 | 895.76 | 851.0–940.5 | 855–934 |
| Slash Bonus Effect, effect +80%, CRIT | 895.76 × 2 | 1,791.52 | 1,701.9–1,881.1 | 1,723–1,855 |

Of the twelve limits shown in the game, eleven lie inside the calculated range; 727 is 0.3% above it. At 1.5 instead of 2, the Slash Bonus Effect would give 625.8 and at most 657.1.

The same character with the level 73 ranged weapon [Dreamweaver’s Feather](/weapons/dreamweavers-feather/): (251.04 × (1 + 20% + 250%) + 171.88) × 20% × (1 + 54% + 20% + 40%) = 471.11, shown as 451–481; with CRIT Damage 240%, 1,130.67, shown as 1,080–1,185. The 250% is the ATK bonus of Trial Rank 64.[^ly]

## Skill hit, step by step

[Outsider](/characters/outsider/)’s [Fang Spike] at skill level 10 (2,016%, Anemo) hits an Electro enemy of the same level with 300 DEF. Assumed stats: character ATK 803.33, Skill Intensity 150%, Skill DMG bonus 30%, PEN Stats 10%, Morale 20%, full HP.

| Step | Calculation | Result |
| --- | --- | --- |
| Base damage | 803.328 × 2,016% × 150% | 24,292.64 |
| DMG Boost | × (1 + 30%) | 31,580.43 |
| DEF | × 300 ÷ (300 + 300) | 15,790.22 |
| Element and PEN | × 5 × (1 + 10%) | 86,846.18 |
| Morale | × (1 + 20% × 100%) | 104,215.42 |
| Random factor | × 0.95 to 1.05 | 99,004.6–109,426.2 |

[^bh]: [Boarhat, damage formula guide (2025-11-06)](https://boarhat.gg/games/duet-night-abyss/guide/damage-formula-guide/)
[^ly]: [LiYnd, damage formula on Arca Live (Korean, 2025-12-24, edited 2026-02-13)](https://arca.live/b/dnabyss/157683664)
[^dr]: [드레스타, Slash and Spike test on Arca Live (Korean, 2025-12-14)](https://arca.live/b/dnabyss/156722738)
[^yz]: [유니짜잔, Morale and Resolve test on Arca Live (Korean, 2025-11-05)](https://arca.live/b/dnabyss/152832884)
[^si]: [시료, damage formula and stats on Arca Live (Korean, 2025-12-10)](https://arca.live/b/dnabyss/156347242)
[^jy]: [9Game, damage formula (Simplified Chinese, 2025-11-22)](https://www.9game.cn/ezlx/11539086.html)
[^at]: [All Things How, elemental weaknesses (updated 2025-11-07)](https://allthings.how/duet-night-abyss-elemental-weaknesses-how-the-advantage-chain-works/)
[^dt]: [Damage functions read from the client (damage-truth.ts) at cf0dd61f26](https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/damage-truth.ts)
