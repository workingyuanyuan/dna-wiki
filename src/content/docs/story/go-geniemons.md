---
title: "Go, Geniemons!"
description: "Go, Geniemons! is a quest of Chapter Noctoyager."
appliesTo: "Duet Night Abyss 1.8, global service; names, values and game text from the client data at commit cf0dd61f26"
caveat: "The game fills in names in braces such as {nickname}."
lastVerified: 2026-12-20
aliases:
  - "魔靈啊魔靈"
  - "魔灵啊魔灵"
  - "おお、ジェネモンよ"
  - "마령아 마령아"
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

## Snow's fussing over something — better go check in on her
> Snow's in a fuss again over something at the Sanctuary.
>
> It's likely nothing — but you'd best humour her and see what's going on.

> **Snow**: Little Minion! BIG NEWS! I mean, like, really, really big!

> **Snow**: I haven't seen it yet, but just thinking about it — ooh, I'm getting goosebumps already!

> **{nickname}**: Calm down and take a breath. What's going on?

> **Snow**: No time to breathe! Listen, someone spotted a GIGANTIC pig outside Icelake! And it's taller than you, with a head the size of a van. And if it stomps its hoof — Bam! The city walls will come down!
> - Oh wow, should we go with roast or braised? What's your pick? ([Branch 1](/story/go-geniemons/#branch-1))
> - So... the "big news" is that someone saw a really big pig? ([Branch 2](/story/go-geniemons/#branch-2))

### Branch 1

> **Snow**: What are you talking about? Are you thinking with your stomach again?

### Branch 2

> **Snow**: ...Of course it's more than that. As the mighty Demon King, I don't just freak out over a big pig.

> **Snow**: Anyway, I'm really curious! Come on, let's go check it out! You weren't doing anything important, right?

## Head to the Lakeside of Lamenting Lake and look for the giant pig
> Rumour has it there's a giant pig roaming near Icelake. Could it be true? How big could it be? Best see for yourself...

> **Snow**: Here we are! South of Lamenting Lake, by the big slope! This is where people said they saw the giant pig!

> **{nickname}**: I don't see anything...

> **Snow**: Well, it can't be here all the time, right? Maybe it just wandered off somewhere.

> **{nickname}**: Alright, I'm leaving...

> **Snow**: Wait, wait! Look over there! See those two? They've been standing there. Maybe they're waiting for the giant pig too! Let's go ask them!

> **Snow**: Come on~ If they're not, we'll head back.

> **Snow**: Hello, may I ask—

> **Sidekick with a Snake**: Shhh! Keep it down. Can't you see we're expecting something?

> **Snow**: Oh! My bad! Soooo... you're also here for—

> **Dog-Loving Geniemon Hunter**: Yep. What, you guys too? First come, first served! No cutting in line!

> **Snow**: Huh? There's even a queue for this...? I mean, it's huge... There's enough for everyone! But fine, we'll just watch from the sidelines. Once you're done, we'll take a closer look.

> **{nickname}**: Why do I feel like you're not talking about the same thing...

> **Dog-Loving Geniemon Hunter**: What else would it be? Anyone who comes here is obviously for—

> **Dog-Loving Geniemon Hunter**: NOW! Pull the rope!

> (A few small creatures wobble into view, their tiny heads bobbing as they sniff around.)

> **Dog-Loving Geniemon Hunter**: Not bad this time! Got one we haven't seen before — let's take 'em all back.

> **Snow**: Huh? Wait— What are you doing?

> **Lively Voice**: Don't hurt the Geniemons! Filbert, knock them off!

> **Dog-Loving Geniemon Hunter**: Ugh, for crying out loud... How many more times do we have to run into her? Hurry up, grab all the Geniemons and move!

> **Lively Voice**: They're getting away! Sir/Miss, and your little friend, could you give me a hand?

> **Snow**: Whoa... The giant pig is REAL! And it talks! Okay, I say we do what it says — those guys looked super sketchy anyway!

## Trust the giant pig and drive off the shady characters
> So much for animal lovers — turns out they're wretched poachers. Good thing the pig showed up.
>
> Fight side by side with your new ally and teach them a lesson!

## Talk to the "giant" pig
> With the poachers dealt with, you finally had time to take a closer look at the pig.
>
> Wait... did it just talk? Or was it someone else?

> **Snow**: Oof, they ran so fast and disappeared in a flash! Should we chase them?

> **{nickname}**: They bolted like they knew every shortcut in this place. There's no way we're catching up. Besides, let's not forget why we're here.

> **{nickname}**: So... this is the giant pig that's "taller than me" and has "a head the size of a van"? You were taken in by exaggerated words, Snow.

> **Snow**: Well... okay, maybe it's not exactly as big as I said, but it's still pretty big! And don't forget — it TALKS! That's got to be worth looking into!

> **？？？**: Oink, oink...

> **{nickname}**: Yeah, except it doesn't seem like it actually talks...

> **???**: That was me!

> **Truffle**: Hello, I'm Truffle. I came from really far away. And this big sweetheart here is Filbert — my best friend and most trusted partner. Thank you for helping us save the Geniemons and drive away those Geniemon hunters!

> **Snow**: Geniemon hunters...?

> **Truffle**: Yep, those guys back there — they go by the name "Geniemon Hunters," which sounds not cool at all, because they've been running around catching every Geniemon they can find.

> **Truffle**: Do you know about Geniemons? They're the ones — Though coming in all sorts of different species, they're all actually Geniemons.
> - Kind of like how Charons and Solas look different but are both human? (Impression · Wisdom +3 · [Branch 3](/story/go-geniemons/#branch-3))
> - Kind of like how guns and bows look different but are both ranged weapons? (Impression · Benefit +3 · [Branch 4](/story/go-geniemons/#branch-4))
> - Kind of like how snow and mist look totally different but are both mainly made of water? (Impression · Chaos +3 · [Branch 5](/story/go-geniemons/#branch-5))

### Branch 3

> **Truffle**: Exactly! You figured that out so fast! You must be really smart!

### Branch 4

> **Truffle**: Yeah, kind of like that. You must be really good at fighting to think of a weapon analogy first.

### Branch 5

> **Truffle**: Uhhh... I think I get what you mean, but something about it feels off...

> **Truffle**: Anyway, I read about it in a book that Geniemons tap into the power of Phoxene and become various forms to adapt to different environments.

> **Truffle**: Like, if they hang around fire too close, they turn into toasty, fluffy "Zippyro"; while staying in the dark long enough, they go all shadowy and become "Equinex" to blend in. Most people don't understand how it works, so they think it's evil magic and get scared of them.

> **Truffle**: But because they can use the power of Phoxene, they've attracted the attention of a group intent on capturing them. I don't know what they're up to, but I know it's nothing good...

> **Truffle**: So I've been hanging around for the past few days, waiting to make them regret their actions.

> **Snow**: Ohhh, I get it! They hunt Geniemons, and you hunt them! That makes you a "Geniemon Hunter Hunter"!

> **Truffle**: Geniemon Hunter Hunter...? That's a bit of a mouthful... but I guess it fits! Hehe, those guys run off the second they see me!

> **Truffle**: Alright, let me know if you run into those bad guys again. And little ones, now go home and stay safe. Don't let those mean hunters catch you again.

> **Truffle**: Hmm? Why's this one still sitting here? Is it injured? Hmm... I'm always out in the wild, and I'm afraid I won't be able to take good care of it... Sir/Miss, could you help me out?

> **Truffle**: Here, take the Yum Treat! Geniemons love it. If you're lucky, open one and they'll follow you right away! If not, just give them a few more.

## Obtain a Geniemon
> The Geniemons system is now unlocked. Feed a Geniemon and become friends with it to assist you on your journey ahead.

## Obtain a Geniemon
> The Geniemons system is now unlocked. Feed a Geniemon and become friends with it to assist you on your journey ahead.

> **Rescued Geniemon**: Da da...?

> **Truffle**: Yes, that's how it works! You're amazing, Sir/Miss! Look at that — the little guy perked right up! I think it really likes you!

> **Rescued Geniemon**: Da da! Da da da!

> **Snow**: What is it, chirpy?

> **Truffle**: Uh, it's talking to him/her.

> **Truffle**: This little one says you feel familiar, like someone it can trust, and it wants to go with you! You take care of it, and it could come through for you in a pinch!

> **Rescued Geniemon**: Da da da da!
> - Sure, you can count on me. ([Branch 6](/story/go-geniemons/#branch-6))
> - Wait, you can understand the Geniemon language? ([Branch 7](/story/go-geniemons/#branch-7))

### Branch 6

> **Rescued Geniemon**: Da da— !

### Branch 7

> **Truffle**: Yep! Actually, even though Filbert's way bigger, she's a Geniemon too.

> **Truffle**: So if you ever run into a lost Geniemon, try treating it to a Yum Treat to get it to follow you. That way, it won't end up in the hands of those bad Geniemon hunters.

> **Snow**: Alright! If the Geniemon Hunter Hunter says so, I'll make sure Little Minion collects tons of his/her own little minions!
