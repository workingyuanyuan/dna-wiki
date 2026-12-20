---
title: "Pears and Courtesy"
description: "Pears and Courtesy is a quest of Journey Across the Lands."
appliesTo: "Duet Night Abyss 1.8, global service; names, values and game text from the client data at commit cf0dd61f26"
caveat: "The game fills in names in braces such as {nickname}."
lastVerified: 2026-12-20
aliases:
  - "梨與禮"
  - "梨与礼"
  - "梨と贈り物"
  - "의좋은 사이"
sources:
  - title: "The Wind Awakening, Part Ⅱ – Update Notes"
    url: https://store.steampowered.com/news/app/3950020/view/1823825466499058
  - title: "Client data, quest chains (questchain.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/questchain.data.ts
  - title: "Client data, quest dialogue (quest.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/quest.data.ts
  - title: "Client data, NPCs (npc.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/npc.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

## Talk to Yang's father
> A father and child seem to be in need of help. Go and speak with them.

## Talk to Yang's father
> A father and child seem to be in need of help. Go and speak with them.

> **Yang's Father**: Excuse me, young man/lady — could you lend me a hand?

> **Yang's Father**: My boy's set on having a pear, but I can't step away just now. Could you buy two for us? Don't worry, I'll pay you properly.
> - Oh? He's paying... (Impression check · Benefit 50 · [Branch 1](/story/pears-and-courtesy/#branch-1))

### Branch 1

> **{nickname}**: Sure, I'll get them.

## Talk to Yang's father again
> You've bought the pears for Yang's father, but another father and his son have shown up beside him. Go see what's going on.

> **{nickname}**: I've brought the pears.

> **Yang's Father**: Thank you, young man/lady!

> **Yang**: Hooray — pears!

> **Zhang**: Pears... I want one too...

> **Zhang's Father**: Don't drool over someone else's food! That's not polite.

> **Yang's Father**: It's all right — there are two. Let the boys have one each.

> (Yang immediately reaches for the larger pear.)

> **Yang's Father**: Now, now — Zhang's our guest. You should give him the bigger one.

> **Yang**: ...All right. Here you go...

> (With obvious reluctance, he hands the larger pear to Zhang, who accepts it with delight.)

> **Zhang's Father**: Oh no, we can't take that! Yang's younger — you ought to be kind to a little brother. Come on, give the larger one back to him.

> **Zhang**: You have it, little brother...

> (He returns the larger pear, and Yang's smile immediately reappears.)

> **Yang's Father**: It's all right. Your lad's in a growth spurt — he needs the extra bit more.

> **Zhang's Father**: But you bought them. We already feel guilty taking one for nothing — we can't possibly take the bigger one as well...

> **Yang & Zhang**: ...

> (The two boys stare at you, silently begging you to stop this endless back-and-forth.)
> - How about I go and buy another two the same size? (Impression · Morality +3 · [Branch 2](/story/pears-and-courtesy/#branch-2))
> - Why not slice them and share? (Impression · Wisdom +3 · [Branch 3](/story/pears-and-courtesy/#branch-3))
> - I'm a foreigner, and I'm in a growth spurt too. Best give both to me. (Impression · Chaos +3 · [Branch 4](/story/pears-and-courtesy/#branch-4))

### Branch 2

> **Yang's Father**: No, no — we couldn't trouble you again...

### Branch 3

> **Yang's Father**: Goodness, no — in Huaxu, cutting a pear means parting ways. It's bad luck.

### Branch 4

> **Yang's Father**: Ha! This young man/lady has quite the sense of humour...

> **Yang's Father**: My apologies — we got so caught up that we kept you waiting.

> **Yang's Father**: Here, young man/lady — please take your payment.

> **Zhang's Father**: Oh, let me!

> **Yang's Father**: No, no — we can't let our guest pay!

> **Zhang's Father**: But I've come empty-handed today... it's the least I can offer.

> **Yang's Father**: It's quite all right! Besides, I already promised this young man/lady I'd pay for his/her help.
> - ...Tell you what — why don't the two of you split the payment? ([Branch 5](/story/pears-and-courtesy/#branch-5))

### Branch 5

> **Yang's Father**: Er... yes, I suppose that'll do.

> **Zhang's Father**: Heh, sharp thinking. Right then — half each!

> (The debate over the bigger pear shows no sign of stopping, but at least you've been paid. Best leave them to it.)

## Go to Starwharf to buy pears
> You remember there are quite a few vendors in Starwharf. Head there to buy pears for Yang's Father.

> You follow his directions to a nearby fruit stall and buy two pears.

> When you return, the father-and-son pair seems to have multiplied — now there are two sets.
