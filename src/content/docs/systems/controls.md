---
title: Controls
description: "On the default PC keys of Duet Night Abyss, E is the Combat Skill, Q the Ultimate Skill and 4 the Helix Leap."
aliases:
  - "操作方法"
  - "조작법"
  - "Keybinds"
  - "Default keys"
  - "按鍵"
  - "鍵位"
  - "按键"
  - "键位"
  - "キー配置"
  - "ボタン配置"
  - "조작키"
  - "Helix Leap"
  - "螺旋飛躍"
  - "螺旋飞跃"
  - "スピンジャンプ"
  - "스파이럴 점프"
appliesTo: "Global service: key lists published 2025-10-29 to 2026-01-21 (versions 1.0 and 1.1), controller notes of 2026-11-15; skill texts of the client data at cf0dd61f26 (version 1.8)"
caveat: "These are the default keys of versions 1.0 and 1.1. Players can change the PC keys and the controller layout, and version 1.8 added a Shooting-Focused option to the key bindings."
lastVerified: 2026-12-23
sources:
  - title: "Raison Detre, keyboard and controller settings (Japanese, 2026-01-21)"
    url: https://volx.jp/duet-night-abyss-keyboard-controller-setting/
  - title: "4Gamer, play report on the closed beta on PC (Japanese, 2025-02-20)"
    url: https://www.4gamer.net/games/747/G074787/20250205028/
  - title: "Vortex Gaming, settings guide (2025-10-29)"
    url: https://vortexgaming.io/en/postdetail/578365
  - title: "Vortex Gaming, movement guide (2025-11-04)"
    url: https://vortexgaming.io/en/postdetail/583610
  - title: "Vortex Gaming, graphics and key settings (Japanese, 2025-11-02)"
    url: https://vortexgaming.io/ja/postdetail/582075
  - title: "GameWith, How To Equip Allies (updated 2025-11-23)"
    url: https://gamewith.net/duetnightabyss/71347
  - title: "GameWith, Geniemon Pet Guide (updated 2025-12-03)"
    url: https://gamewith.net/duetnightabyss/71209
  - title: "GameWith, How to Refill Ammo Guide (updated 2025-11-18)"
    url: https://gamewith.net/duetnightabyss/71571
  - title: "GamingonPhone, combat system guide (2025-11-12)"
    url: https://gamingonphone.com/guides/duet-night-abyss-the-complete-combat-system-guide-and-tips
  - title: "LDPlayer, combat system guide (2025-03-05)"
    url: https://www.ldplayer.net/blog/duet-night-abyss-combat-system.html
  - title: "mlabo, controllers on the iOS version (Japanese, 2026-11-15)"
    url: https://mlabo.org/13393/
  - title: "AUTOMATON, play report on a pre-release test, PlayStation buttons (Japanese, 2025-06-12)"
    url: https://automaton-media.com/articles/reportjp/dna-20250612-344016/
  - title: "维度云, tips from a closed test, on TapTap (Simplified Chinese, 2025-06-20)"
    url: https://www.taptap.cn/moment/685219574710275386
  - title: "yemharc, settings post on Arca Live (Korean, 2025-10-29)"
    url: https://arca.live/b/dnabyss/152032908
  - title: "猫冬MT, Kezhou guide on Bilibili (Simplified Chinese, 2026-01-20)"
    url: https://www.bilibili.com/video/BV1LmkjBCEJD/
  - title: "December 1, 2026 [Where the Whistle Calls] Version Update Notes"
    url: https://store.steampowered.com/news/app/3950020/view/1850460853001414
  - title: "Client data, characters (char.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "Client data, Geniemons (pet.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/pet.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

## Combat keys

| Action | PC keyboard and mouse | PlayStation controller[^volx] | Xbox controller[^volx] |
| --- | --- | --- | --- |
| Melee Attack | Left click | □ | X |
| Charged Attack | Hold left click | Hold □ | Hold X |
| Ranged Attack | Right click | R2 | RT |
| Combat Skill | E | L1 + □ | LB + X |
| Ultimate Skill | Q | L1 + △ | LB + Y |
| Geniemon Support | Z | L1 + ○ | LB + B |
| Dodge | Left Shift | ○ | B |
| Slide (while moving), crouch (standing still) | Left Ctrl | R1 | RB |
| Helix Leap | 4, or hold Left Ctrl and press Space | L3 | L3 |
| Jump | Space | ✕ | A |
| Reload | R | L1 + R2 | LB + RT |
| Lock on to a target | Middle click | R3 | R3 |
| Tactical Backpack | Hold T | Hold L2 | Hold LT |

L1 and LB are held while the second button is pressed. L3 and R3 are the sticks pressed in. X on the keyboard is Revive.[^volx]

Left Shift dodges and Left Ctrl slides; one settings guide gives these two the other way round.[^vs]

## When a skill can be used

| Action | Condition | Key (PC) |
| --- | --- | --- |
| Combat Skill, Ultimate Skill | Sanity covers the cost, and both draw on the same Sanity; [Su Yi](/characters/su-yi/)'s Combat Skill spends Artificer Energy instead | E, Q |
| Geniemon Support | The [Geniemon](/geniemons/)'s cooldown is over: 20, 25, 30 or 40 seconds, depending on the Geniemon | Z |
| Charged Attack | Hits have built up Combo Points, which it spends; it is stronger at a higher Combo Level, up to S[^fg] | Hold left click |
| Ranged Attack | The magazine holds ammo; an empty one reloads by itself.[^vj] Enemies, chests and breakable objects give more ammo[^gwa] | Right click; R reloads |
| Dodge | A dodge is left: most characters have two, which come back over time[^ld] | Left Shift, just as a hit is about to land[^fg] |

Sanity comes back by itself, around two points every five seconds,[^gop] and from hitting enemies.[^fg] A skill with a Sanity cost per second ends when Sanity reaches 0. The time left on a skill's buff counts down to the right of the HP bar.[^mt]

## Weapons and teammates

Both weapons are in hand at all times: left click attacks with the melee weapon and right click with the ranged one. The player controls one character in battle and changes characters outside it.[^fg]

Combat Partners move, attack and use skills by themselves. A player alone can have two, two players one each, and three or more none.[^fg] In the open world, hold T (L2, LT) and choose a Character Sigil to summon one; in commissions the partners of the chosen team appear by themselves.[^gwb]

Some Ultimate Skills change what the attack buttons do while they last:

| Character | Left click | Right click |
| --- | --- | --- |
| [Berenica](/characters/berenica/) | Ymir (melee Consonance Weapon) | Ranged weapon |
| [Lisbell](/characters/lisbell/) | Samael (melee Consonance Weapon) | Ranged weapon |
| [Kezhou](/characters/kezhou/) | Phanosword, in place of the melee weapon | Ranged weapon |
| [Phantasio](/characters/phantasio/) | Furious Claws | Mournful Howl |
| [Su Yi](/characters/su-yi/) | Sword Aflash | Stars Ashower |

[Lynn](/characters/lynn/) with Hansel and Gretel and [Psyche](/characters/psyche/) with Icarus, both ranged Consonance Weapons, can only shoot and use skills until the Ultimate Skill ends.

## Tap, hold and press again

| Press (PC) | Character | Effect |
| --- | --- | --- |
| Hold E | [Eve](/characters/eve/) | Enters White Bunnies' Paradise; hold E again to leave |
| Hold E | [Flora](/characters/flora/) | Dashes with Grand Jeté; letting go ends it early |
| Hold E | [Zhiliu](/characters/zhiliu/) | Celestial Revelation: Xun; a tap is Celestial Revelation: Zhen |
| Hold E | [Truffle and Filbert](/characters/truffle-and-filbert/) | While riding Filbert, keeps charging until an obstacle |
| Hold E | [Camilla](/characters/camilla/) | Repeats the skill; holding left click during it does the same |
| Hold E | [Margie](/characters/margie/) | Repeats the skill |
| Hold E | [Rhythm: Flamewrought](/characters/rhythm-flamewrought/) | With Intron 2, in Deadeye Domain, locks on to an elite enemy; hold E again to let go |
| E again | [Falsi](/characters/falsi/) | In Ambush, Shadowpierce |
| E again | [Outsider](/characters/outsider/) | In Stealth, two Fang Spikes |
| E again | [Randy](/characters/randy/) | Takes back the Barrier |
| E again | [Su Yi](/characters/su-yi/) | Leaves Sunward |
| E, then left click in the air | [Yuming](/characters/yuming/) | Leaps, then plunges with Starlight Descent |
| Q again | [Berenica](/characters/berenica/), [Eve](/characters/eve/), [Flora](/characters/flora/), [Lisbell](/characters/lisbell/), [Lynn](/characters/lynn/), [Psyche](/characters/psyche/), [Rhythm](/characters/rhythm/), [Rhythm: Flamewrought](/characters/rhythm-flamewrought/), [Su Yi](/characters/su-yi/), [Truffle and Filbert](/characters/truffle-and-filbert/), [Yale and Oliver](/characters/yale-and-oliver/) | Ends the Ultimate Skill |
| Q again | [Kezhou](/characters/kezhou/) | Casts Feathers Chase Dust In Dreams, which costs Sanity again, hits the enemies in front and ends the Ultimate Skill |
| Q again | [Fina](/characters/fina/) | Inside the field of Boisterous Tea Party, switches it to its next effect; outside, moves it to Fina |
| Q again | [Katya](/characters/katya/) | Switches the Kitty Cannons to their next mode |
| Hold Q | [Fina](/characters/fina/) | Ends Boisterous Tea Party |
| Hold Q | [Katya](/characters/katya/) | Recalls the Kitty Cannons |
| Hold Q | [Zhiliu](/characters/zhiliu/) | With Intron 2 and one Talisman of each kind, Four Realms Align stays until Sanity runs out or a skill or weapon is used |
| Hold left click | [Lisbell](/characters/lisbell/) | With Samael, charges and spends Sanity; the attack comes on letting go, at the top Combo Level, or when Sanity runs out |
| Right click | [Rhythm: Flamewrought](/characters/rhythm-flamewrought/) | Ends Deadeye Domain, as Q does |
| Hold Space | [Su Yi](/characters/su-yi/) | Flies straight up until released or out of Artificer Energy |

## Movement

| Action | PC keyboard and mouse | PlayStation controller[^volx] | Xbox controller[^volx] |
| --- | --- | --- | --- |
| Move | W, A, S, D | Left stick | Left stick |
| Turn the camera | Mouse | Right stick | Right stick |
| Double jump | Space again in the air | ✕ again in the air | A again in the air |
| Sprint | Hold Left Shift; the sprint goes on until the character stops moving[^vm] | Hold ○ | Hold B |
| Run up a wall | Run at the wall and tap Space repeatedly[^fg] | ✕ | A |
| Interact | F[^volx] | △ | Y |
| Zoom in, zoom out | — | L1 + D-pad up, down | LB + D-pad up, down |

A Helix Leap is a slide followed by a jump, and 4 does both at once. It has no limit on its use.[^fg] Looking up before the jump makes it higher and longer.[^ld] In the air it works only while the double jump is unused.[^vm]

## Menus

| Menu | PC keyboard[^volx] | PlayStation controller[^volx] | Xbox controller[^volx] |
| --- | --- | --- | --- |
| Menu | Esc | OPTIONS | Menu button |
| Map | M | SHARE | View button |
| Characters (Armoury) | C | D-pad right + □ | D-pad right + X |
| Inventory | B | D-pad right + ○ | D-pad right + B |
| Quests | J | D-pad right + L2 | D-pad right + LT |
| Adventure (冒険 in Japanese) | L | D-pad right + ✕ | D-pad right + A |
| Forge | H | D-pad right + R2 | D-pad right + RT |
| Events | F1 | D-pad right + △ | D-pad right + Y |
| Bard's Tome | F2 | D-pad right + L1 | D-pad right + LB |
| Myriad | F3 | D-pad right + R1 | D-pad right + RB |
| Guide | G | L1 + D-pad left | LB + D-pad left |
| Navigation | V | L1 + R3 | LB + R3 |

Keyboard only: Enter opens the chat, Tab shows item information, P gives up a challenge and Left Alt shows the mouse pointer. The mouse wheel, or up and down on the D-pad, moves through choices.[^volx]

## Changing the keys

On PC, open the menu with Esc and choose the settings at the left edge of the screen; the keyboard and the controller each have a page there.[^volx] Helix Leap, Dodge, Slide, lock-on, the Ultimate Skill and the Tactical Backpack are among the PC keys that can be changed. A controller takes one of four layouts, Type 1 to Type 4; the buttons above are those of one layout.

## Abbreviations in guides

| Written | Meaning | Key (PC) |
| --- | --- | --- |
| E, E skill, 小技能, 战技 | Combat Skill | E |
| Q, ultimate, 大招, 终结技 | Ultimate Skill | Q |
| 普攻 | Normal Attack | Left click |
| 蓄力 | Charged Attack | Hold left click |
| 下砸 | Plunging Attack | Left click in the air |
| 点按, 短按 | Tap | The key named, pressed briefly |
| 长按 | Hold | The key named, held down |
| 换弹 | Reload | R |
| 主控 | The character the player controls | No key |
| 协战 | Combat Partner | No key; acts by itself |

[^volx]: [Raison Detre, keyboard and controller settings (Japanese, 2026-01-21)](https://volx.jp/duet-night-abyss-keyboard-controller-setting/)
[^fg]: [4Gamer, play report on the closed beta on PC (Japanese, 2025-02-20)](https://www.4gamer.net/games/747/G074787/20250205028/)
[^vs]: [Vortex Gaming, settings guide (2025-10-29)](https://vortexgaming.io/en/postdetail/578365)
[^vm]: [Vortex Gaming, movement guide (2025-11-04)](https://vortexgaming.io/en/postdetail/583610)
[^vj]: [Vortex Gaming, graphics and key settings (Japanese, 2025-11-02)](https://vortexgaming.io/ja/postdetail/582075)
[^gwb]: [GameWith, How To Equip Allies (updated 2025-11-23)](https://gamewith.net/duetnightabyss/71347)
[^gwa]: [GameWith, How to Refill Ammo Guide (updated 2025-11-18)](https://gamewith.net/duetnightabyss/71571)
[^gop]: [GamingonPhone, combat system guide (2025-11-12)](https://gamingonphone.com/guides/duet-night-abyss-the-complete-combat-system-guide-and-tips)
[^ld]: [LDPlayer, combat system guide (2025-03-05)](https://www.ldplayer.net/blog/duet-night-abyss-combat-system.html)
[^mt]: [猫冬MT, Kezhou guide on Bilibili (Simplified Chinese, 2026-01-20)](https://www.bilibili.com/video/BV1LmkjBCEJD/)
