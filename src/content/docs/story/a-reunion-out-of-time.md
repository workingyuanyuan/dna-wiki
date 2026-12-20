---
title: "A Reunion Out of Time"
description: "A Reunion Out of Time is a quest of Journey Across the Lands."
appliesTo: "Duet Night Abyss 1.8, global service; names, values and game text from the client data at commit cf0dd61f26"
caveat: "The game fills in names in braces such as {nickname}."
lastVerified: 2026-12-20
aliases:
  - "錯時重逢"
  - "错时重逢"
  - "すれ違いの果てに"
  - "엇갈린 시간 속 재회"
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

## Speak with Lingling
> A shivering little girl is praying to Lord Argent. Go see what has frightened her.

> **Lingling**: I'm scared... waaah... Lord Argent up above, could Nana come keep me safe...?

> **Lingling**: If Lord Argent says yes, then I'll admit that I'm just a big scaredy-cat! I only told Mum and Dad I wasn't afraid so I'd sound brave...
> - If you're afraid, it's better to be honest about it. (Impression · Morality +3 · [Branch 1](/story/a-reunion-out-of-time/#branch-1))
> - If Lord Argent is watching over you, why do you still need Nana? (Impression · Wisdom +3 · [Branch 2](/story/a-reunion-out-of-time/#branch-2))
> - You can only pick one to protect you — Lord Argent or Nana. Who's it going to be? (Impression · Chaos +3 · [Branch 3](/story/a-reunion-out-of-time/#branch-3))

### Branch 1

> **Lingling**: Ah, y—you're right! I thought I was way braver than this... I didn't mean to hide it on purpose...

### Branch 2

> **Lingling**: Lord Argent can keep me from getting hurt... but Nana makes me feel safe inside. And They're super, super busy — They might not have time to come all the way down just for me...

### Branch 3

> **Lingling**: ...You sound just like those nosy aunties and uncles always asking, "Who do you love more, Mum or Dad?"

> **Lingling**: Aw... If Nana were here, I wouldn't have to stay home all by myself... and Lord Argent wouldn't have to come fix all the spooky stuff either...

> **{nickname}**: What happened, exactly?

> **Lingling**: You promise you won't get scared? There's been loads of strange things at my house! Like — thud! — books falling right off the shelf! I was way too scared to go near them...

> **Lingling**: And then one of them started chasing me! Like it had eyes! And legs!

> **Lingling**: And — and! Mum and Dad haven't been home lately, but I keep finding Skylilies on the windowsill! I asked around, but nobody said they brought them...

> **Lingling**: There's been tons of weird things like that!

> **Lingling**: Like one time, I scraped my knee, and in the middle of the night I heard this soft "fwooo, fwooo" like the wind... Then when I woke up — someone had already put herb paste on my knee!

> **Lingling**: And another time, a bunch of Loomhoppers got into my room! I hate bugs! Who let them in — was it some kind of mean prank?

> **{nickname}**: What about your parents?

> **Lingling**: Mum and Dad are Starweavers — they won't be back for a while. As for Nana... she went to Lord Argent's side. She's a star in the sky now.

> **Lingling**: As a star, Nana lights the way home for Mum and Dad... She watches me every night, no matter where I live — Haojing, Mistwharf... even if I went far, far away from Huaxu.

> **Lingling**: But... I still miss her so much. I'd rather have her here with me... not way up in the sky...

> **{nickname}**: (You realise now — Lingling's Nana must have passed away.)

> **Lingling**: Waah... waaaahhh!
> - Watching Lingling cry her heart out, it hits you: maybe what has been protecting her is a lingering wish strong enough to give birth to a Wishen. (Impression check · Empathy 20 · [Branch 4](/story/a-reunion-out-of-time/#branch-4))

### Branch 4

> **{nickname}**: I think I might have a lead. Maybe I can help you sort this out.

> **Lingling**: Huh? But you're not Nana... or Lord Argent...
> - Lord Argent sent me. (Impression · Chaos +3 · [Branch 5](/story/a-reunion-out-of-time/#branch-5))
> - Your Nana sent me. (Impression · Empathy +3 · [Branch 6](/story/a-reunion-out-of-time/#branch-6))
> - I'm a Phoxhunter. (Impression · Benefit +3 · [Branch 7](/story/a-reunion-out-of-time/#branch-7))

### Branch 5

> **{nickname}**: Ahem... Lord Argent heard your prayers and sent me — Their very own messenger — to help you.

### Branch 6

> **{nickname}**: I followed the stars here. Maybe one of them is your Nana.

### Branch 7

> **{nickname}**: I'm a Phoxhunter. Like you say in Huaxu — "paid to fix your troubles." If you've got something to offer, I'll take care of your problem.

> **Lingling**: Wow! So you're one of the mighty ones Lord Argent picked? I've only ever heard of people like you in stories — it's my first time meeting one for real!

> **Lingling**: \*sniff\*... I knew it... Nana's always watching over me... she's never really gone...

> **Lingling**: Oh! Just like when Mum and Dad hire sailors before going to sea! Then... I'll give you all my pocket money!

> **Lingling**: Thank you, then! My house is that way...

## Investigate Lingling's home
> Through your conversation, you learn that strange events have been occurring at her home. It's clearly unsafe to leave her there alone — go find out what's behind them.

## Piece together the clues
> Your investigation has revealed several notable clues inside Lingling's home. Review them carefully and see how they connect.

> **{nickname}**: I think I've figured it out. There's only one explanation — Lingling's Nana became a Wishen... and she's been trying to reach her.

> **{nickname}**: It's a simple truth, really — but since most people can't see a Wishen, it's no wonder they thought it was a ghost.

> **{nickname}**: The real question is... how do I help Lingling understand that this isn't a haunting, but the echo of a Wishen's will?
> - You've dealt with something similar before. There is someone who might be able to help. (Impression check · Wisdom 20 · [Branch 8](/story/a-reunion-out-of-time/#branch-8))

### Branch 8

> **{nickname}**: Back in Yu Abysm... it was Fushu who helped me see a Wishen.

> **{nickname}**: If I can help Lingling see her Nana again, maybe she won't be scared anymore... and maybe the Wishen can finally rest.

> **{nickname}**: Time to pay Fushu a visit.

## Head to the Hall of Ephemerality
> Your findings show that these disturbances were caused by a Wishen. Around Mistwharf, no one knows more about Wishen than Fushu — go seek her help at the Hall of Ephemerality.

> **Fushu**: Ah, {nickname}, we meet again.

> **Fushu**: Do you come on urgent business, or has some affliction led you here — that I might tend to it with the Art of Ephemerality?

> You tell Fushu all about Lingling.

> **Fushu**: I see... Such longing for one's kin — it is a feeling I know well. You have asked my aid, and so you shall have it.

> **Fushu**: However... there are matters I cannot set aside at present, and thus I cannot accompany the girl myself.

> **Fushu**: But I can weave the Art of Zhuyou into an object — ideally one tied to both the child and the Wishen. So long as she keeps it with her, she shall be able to see the Wishen.

> **Fushu**: If you have such an item in mind, bring it to me — and I shall begin the process. Will that suffice?

> **{nickname}**: Of course. Thank you, Fushu.

## Collect Skylilies
> According to Fushu, a bundle of Skylilies will allow Lingling to see the Wishen haunting her home. Go gather some Skylilies.

## Return to the Hall of Ephemerality
> These Skylilies should be enough. Take them back to Fushu at the Hall of Ephemerality.

> **Fushu**: You have done well. I shall begin at once — it will not take long.

> A while later.

> **Fushu**: It is done. The charm will hold for half an hour — no more — but it is entirely safe. You need not worry.

> **{nickname}**: Thank you so much, Fushu.

> **Fushu**: That bond between grandmother and grandchild... must be deep. Go now — let no moment be wasted.

> **{nickname}**: That should do it. Time to give them to Fushu.

## Speak with Lingling
> With the Skylilies now imbued with Fushu's spell, return to Lingling's home. It's time for her to confront the "culprit" behind the haunting.

> **{nickname}**: Your house was never haunted. It's just a Wishen, bound by longing, who couldn't bear to leave you.

> **Lingling**: !

> **Lingling**: Could it be... Nana!?

> **Lingling**: I prayed every single day for Nana to stay by my side... and she really did? I just didn't know?

> **Lingling**: Nana's the best... Lord Argent is second-best!

> **Lingling**: Even if I can't see her anymore... I can still sit with her in the sun, read her the bits of the newspaper she couldn't make out... Oh! And this time — it's my turn to sing her the lullaby!
> - I've found a way for you to see her — but it'll only last for half an hour. (Impression · Morality +3 · [Branch 9](/story/a-reunion-out-of-time/#branch-9))
> - I've found a way for you to see her — but it'll only last for half an hour, and it'll cost you extra. (Impression · Benefit +3 · [Branch 10](/story/a-reunion-out-of-time/#branch-10))

### Branch 9

> **Lingling**: Really!? I get to see Nana again?

### Branch 10

> **Lingling**: I'll give you all my pocket money! Is it enough, sir/miss?

> **{nickname}**: Here — take this. It'll let you see her.

> Lingling clutches the bouquet, shuts her eyes tight... and only dares to open them after a long moment.

> **Lingling**: ...?

> **Lingling**: I don't see anything! In Huaxu, if you lie, the Bi'an comes to drag you off! Still, I don't want to watch you get smacked... maybe you should start running.

> **{nickname}**: If the Wishen misses you that much, she won't be far. Want to try calling out to her?

> **Lingling**: Okay... I'll try...

> **Lingling**: Nana — I'm here! I miss you so much! Can I see you again — please?

> **Lingling**: Naaa–naaa—!

> **Wishen**: Pingping, when did you come home?

> **Wishen**: I... I've been waiting so long... Pingping, the sun's come out — let's pick some Skylilies to put in the vase.

> **Lingling**: Nana? It's me — Lingling! Who's P—

> **Wishen**: Pingping... it's noon now. Let's read for a while.

> **Wishen**: Pingping, it's afternoon... Let's take a walk. You like Loomhoppers, don't you?

> **Wishen**: Pingping, you scraped your knee? Does it hurt? Grandpa will give it some fwoo fwoo — pain, pain, go away... there, all better now.

> **Lingling**: No... this isn't right. That's not Nana... And I don't even like Loomhoppers...

> **{nickname}**: Hold on — did your Nana like Loomhoppers?

> **Lingling**: Nana used to catch them to cheer me up, but I was so scared I screamed, so she never did that again... I think maybe she did like them.

> **{nickname}**: Do you remember what your Nana's name was?

> **Lingling**: Oh! I remember now! Her name was Siping!

> **Wishen**: Pingping, when did you come home?

> **Wishen**: I... I've been waiting so long... Pingping, the sun's come out — let's pick some Skylilies to put in the vase.

> **Wishen**: Pingping... it's noon now. Let's read for a while.

> **{nickname}**: Looks like he mistook you for your Nana. He must be your Nana's grandfather, which makes him your...?

> **Lingling**: My great-great-grandfather! Nana always said I looked just like her when she was little... So it really was true!

> **Lingling**: Ah, so Nana wasn't born a Nana... She was a kid who had grown-ups who loved her, too...

> **Wishen**: Pingping, when did you come home?

> **Lingling**: I never met him... Nana said he passed away when she was still young, just after she moved to Haojing. She didn't find out in time, so she never got to say goodbye...

> **{nickname}**: That's why he became a Wishen — waiting for Siping to come home, even now.

> **Lingling**: That must be it...
> - Are you sad it wasn't Nana? (Impression · Empathy +3 · [Branch 11](/story/a-reunion-out-of-time/#branch-11))

### Branch 11

> **Lingling**: ...A little, I guess.

> **Lingling**: But... seeing Great-Great-Grandpa like this — I don't want Nana to end up the same... Stuck here, full of regrets...

> **Lingling**: Now I'm almost glad — Nana's wishes must've all come true before she became a star...

> **Lingling**: Maybe... she became a star so she could find her grandpa again. Maybe she wanted to chase Loomhoppers with him, like they used to... But even now, they still can't be together...

> **{nickname}**: Do you want to help him let go?

> **Lingling**: Absolutely!

## Collect Loomhoppers
> The Wishen lingering in Lingling's home isn't her grandmother — it's her great-great-grandfather, who has mistaken Lingling for his granddaughter Pingping. Help Lingling gather some Loomhoppers to fulfill his last wish.

## Speak with Lingling's great-great-grandfather
> With these Loomhoppers, Lingling's great-great-grandfather should finally be able to let go. Return to Lingling's home.

> **Lingling**: Look, Grandpa — I brought you Loomhoppers!

> **Wishen**: Pingping, when did you come home?

> **Lingling**: I've been back a while! We've spent so many days together — do you remember, Grandpa?

> **Lingling**: From now on, you won't have to catch Loomhoppers all by yourself! I'll pick Skylilies with you, read with you — we'll do all sorts of things together!

> **Lingling**: You don't have to be alone ever again!

> **Wishen**: Oh... Pingping's back... Pingping really came home...

> **Wishen**: I thought... I'd never see her again. But I knew she'd come back... my dear Pingping...

> **Wishen**: She must've lost her way... That's why it took her so long to come back...

> **Lingling**: That's right! I was just playing hide-and-seek with you, Grandpa! And now that you've found me, I'm not going anywhere. I'll be by your side for a long, long time...

> **Lingling**: Now you can see me every single day!

> **Wishen**: Is that so...? How wonderful... Finally...

> **Wishen**: Thank you... both of you...
> - I thought you were scared of Loomhoppers. (Impression · Wisdom +3 · [Branch 12](/story/a-reunion-out-of-time/#branch-12))
> - Does pretending to be Pingping count as lying? (Impression · Chaos +3 · [Branch 13](/story/a-reunion-out-of-time/#branch-13))
> - Now that they're both gone... do you feel lonely? (Impression · Empathy +3 · [Branch 14](/story/a-reunion-out-of-time/#branch-14))

### Branch 12

> **Lingling**: I am! They've got so many legs and they prickle my fingers... But if they meant something special to Great-Great-Grandpa and Nana... then I guess they're not that scary after all.

### Branch 13

> **Lingling**: I never said I was! Great-Great-Grandpa just thought I was! I'd never break the Nine Chapters!

### Branch 14

> **Lingling**: Not at all! I feel all warm inside. Even if they're gone, their love for me is still here — I can feel it.

> **Lingling**: Here! This is all of my pocket money — take it!

> **Lingling**: And I bet they've already found each other up there!

> **Lingling**: "Money for service," ahem, that's what Mum and Dad always say. It's a proud Starweaver tradition!

> **Lingling**: This whole thing means more to me than anything... so I want you to have all I've got! I hope that's enough, sir/miss!

## Piece together the clues
> Your investigation has revealed several notable clues inside Lingling's home. Review them carefully and see how they connect.

## Investigation

> The Haunted Old House

### A Bouquet of Flowers

> A cluster of Skylilies rests on the windowsill, their petals still damp with morning dew — someone must have placed them there recently.

### Clean Floor and Windows

> This quiet corner of EverSpring remains untouched. No footprints but Lingling's... nothing out of place at all.

### Family Photo Album

> Found near the doorway, the album is filled with family snapshots. In one, a younger Lingling holds a bunch of Skylilies, smiling beside Nana — right outside this very home.

### A Letter About the Move

> A letter explaining that Lingling's parents brought her back from Haojing to Mistwharf for work — temporarily staying in the old workers' dorm they once called home.
