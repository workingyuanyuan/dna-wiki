---
title: "As Always"
description: "As Always is a quest of Journey Across the Lands."
appliesTo: "Duet Night Abyss 1.8, global service; names, values and game text from the client data at commit cf0dd61f26"
caveat: "The game fills in names in braces such as {nickname}."
lastVerified: 2026-12-20
aliases:
  - "柳色如故"
  - "柳の色は昔のまま"
  - "버드나무 여전하고"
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

## Check on the little girl
> The little girl waiting under the eaves looks ready to fall asleep on her feet. Go and check on her.

## Check on the little girl
> The little girl waiting under the eaves looks ready to fall asleep on her feet. Go and check on her.

> **Qingqing**: Aw... why isn't he here yet...?

> (Eyes half-closed, the little girl mumbles under the eaves. As you walk past, she suddenly slumps forward.)

> **{nickname}**: Ah!?

> (You rush over. A light tap on her shoulder makes her blink awake, and she pushes herself upright.)

> **Qingqing**: Nnh...
> - Are you all right? ([Branch 1](/story/as-always/#branch-1))

### Branch 1

> **Qingqing**: Mm... I'm fine. Just really, really sleepy... Thank you, sir/miss.

> **{nickname}**: If you're tired, why not go home and get some rest?

> **Qingqing**: I'm waiting for my big brother! He's a Starweaver — always travelling around. But every year around this time, he brings me presents and a letter.

> **{nickname}**: Can't you wait for him at home?

> **Qingqing**: Then I'd miss him. He never comes inside — he leaves the presents at the door really early in the morning. By the time I wake up, he's already gone.

> **Qingqing**: So this year I'm waiting right here. I have to see him for real!

> **Qingqing**: But I don't know when he'll come, so I started waiting in the middle of the night... yawn... and he still hasn't come... yawn...
> - (Think about how you can help her.) (Impression check · Wisdom 40 · [Branch 2](/story/as-always/#branch-2))

### Branch 2

> **{nickname}**: What if he's not coming because he sees you waiting?

> **Qingqing**: Huh? What do you mean?

> **{nickname}**: Maybe he wants to surprise you.

> **Qingqing**: But I want to see him more than I want a surprise...

> **{nickname}**: Then I've got an idea.

> **{nickname}**: You go inside and pretend to sleep. I'll keep an eye on the door from over there — and if your brother comes, I'll grab him for you. What do you think?

> **Qingqing**: Yaaawn... huh!? You mean... you'll wait here for me? Really!? You're so kind, sir/miss!

> **{nickname}**: What's your brother's name?

> **Qingqing**: Zhaoyu.

> **{nickname}**: Got it.

> (Nodding drowsily, she totters indoors. You move to a corner and watch in silence.)

> (Yawn... you're feeling sleepy too.)

## Catch up to the man who just dropped off the gift
> After Qingqing leaves, the gift-bearer shows up right on cue. Catch up to him and get to the bottom of it.

> **{nickname}**: Wait!

> **The Gift-Bearing Man**: Huh!?

> **{nickname}**: You're Zhaoyu, aren't you?

> (He freezes at the name, then after a long silence finally speaks.)

> **The Gift-Bearing Man**: No... I'm not Zhaoyu.

> **The Gift-Bearing Man**: How did you know that name? Do you know him?

> **{nickname}**: I know his little sister. She's been expecting him.

> **The Gift-Bearing Man**: ...So Qingqing sat here because she wanted to see her brother. I see.

> **The Gift-Bearing Man**: But... she won't be able to.

> **{nickname}**: Why? Who are you?

> **The Gift-Bearing Man**: An old friend of his. Years ago, our caravan took ship for an overseas trade. The ship went down, and... Zhaoyu died saving me. I couldn't swim.

> **The Gift-Bearing Man**: I can never repay him. But I couldn't bear the thought of the little sister he cherished falling into grief. So I started doing this.

> **The Gift-Bearing Man**: Until she grows up, I'll bring gifts and letters in his place. Every year.

> **{nickname}**: ...I see.

> **The Gift-Bearing Man**: So please — don't tell her.

> **{nickname}**: I understand.

## Go back to Qingqing
> You agree to the request from Zhaoyu's friend and decide to help keep the white lie going. Go back to Qingqing and think of something to reassure her.

> (After thinking for a moment, you knock gently on the door.)

> (Qingqing walks out, yawning.)
> - Qingqing? ([Branch 3](/story/as-always/#branch-3))

### Branch 3

> **Qingqing**: What is it, sir/miss? Eh — what's that in your hands...? Did my brother come? Where is he?

> **{nickname}**: He's already gone.

> **Qingqing**: What!? But you said you'd stop him... sniff...
> - Your brother's working hard and doesn't want you to worry. (Impression · Empathy +3 · [Branch 4](/story/as-always/#branch-4))
> - Your brother's in a big business war — every second counts! (Impression · Wisdom +3 · [Branch 5](/story/as-always/#branch-5))

### Branch 4

> **{nickname}**: He said he's out in all weathers and has grown thin — he didn't want you to see him like that. He looked exhausted, so I didn't force him to stay.

### Branch 5

> **Qingqing**: A... business war? What's that?

> **Qingqing**: Is that so...? But not seeing him makes me worry even more... He's so silly...

> **{nickname}**: A game to see who can earn the most money the fastest. He wants first place — he can't spare even a second!

> **{nickname}**: He said once he's better, he'll come back to see you. Until then, make sure you look after yourself.

> **{nickname}**: He dropped the present and rushed off — I only learned what happened from his colleague.

> **Qingqing**: Okay! I'll go sleep a little... or he'll worry...

> **Qingqing**: I see! Then I'll go cheer him on!

> **Qingqing**: Thank you for helping me, sir/miss! See you... yaaawn...

> **{nickname}**: He said you just need to take good care of yourself. When he wins, he'll come home to see you.

> (She pays you, takes her gift with a contented smile, and slips inside.)

> (When she learns the truth one day... may it not take that smile from her...)

## Wait nearby
> You've decided to help Qingqing reunite with her brother. Find an inconspicuous spot nearby and wait for him to appear.

> (And sure enough — not long after she leaves, a young man appears. He glances around, sets a parcel at the door in haste, and turns to go.)
