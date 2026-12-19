---
title: "Zen and the Art of Locomotive Maintenance"
description: "Zen and the Art of Locomotive Maintenance is a quest of Chapter Noctoyager."
appliesTo: "Duet Night Abyss 1.8, global service; names, values and game text from the client data at commit cf0dd61f26"
caveat: "The game fills in names in braces such as {nickname}."
lastVerified: 2026-12-20
aliases:
  - "禪與火車維修藝術"
  - "禅与火车维修艺术"
  - "禅と列車整備の芸術"
  - "참선으로 깨닫는 기차 수리의 예술"
sources:
  - title: "Duet Night Abyss – July 28, 2026 [Paradise Prelude] Version Update Notes"
    url: https://store.steampowered.com/news/app/3950020/view/1839041357036705
  - title: "Client data, quest chains (questchain.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/questchain.data.ts
  - title: "Client data, quest dialogue (quest.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/quest.data.ts
  - title: "Client data, NPCs (npc.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/npc.data.ts
  - title: "Client text in five languages (translations.data.ts) at cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

## Report back to the Screwdriver Union
> However you handled it, you successfully completed Lorent's request and cooled most of the workers' interest in Mr Jack's game. It's time to return to the Screwdriver Union and collect your reward.

> (You and Snow return to the Screwdriver Union. As you approach the entrance, you spot a familiar figure loitering outside, a cigarette clamped between his teeth. He sees you, stubs it out, and turns to face you.)

> **Kroger**: Back already, huh? Gotta say, I didn't think you had it in you. Heard you turned Jack's little parlour inside out. Now the workers are back on the job instead of chasing easy money.

> **{nickname}**: It was nothing. What are you doing out here?

> **Kroger**: The chairman's back. Lorent's talking to her right now.

> **Snow**: Wait, what? I thought you and Lorent were the ones running the Screwdriver Union. Since when do you have a chairman?

> **Kroger**: Who told you that? Don't believe every rumour you hear. Though, knowing Maggie, she probably started that one herself. Nobody else wants the job.

> **{nickname}**: Maggie?

> **Kroger**: Come on. We'll talk inside. The people you need to meet are all in there.

> **Lorent**: We're dealing with it, one thing at a time. Just try not to make any more trouble while we clean up this mess, all right? Now — have you found the ledger yet?

> **Maggie**: What ledger? No idea what you're talking about.

> **Lorent**: Don't play dumb, Maggie. You know exactly what I'm talking about. It's important.

> **Maggie**: Tch... yeah, yeah, I know. I've already got the kids up on the skylights asking around. These things take time, you know. Eisenbahn's been keeping us on a pretty short leash lately.

> **Lorent**: Fine. As for the other matter... Wait.

> **Lorent**: Well, look who's back. Our hero.
> - Hello, everyone. (Impression · Morality +3 · [Branch 1](/story/zen-and-the-art-of-locomotive-maintenance/#branch-1))
> - Rejoice! Your saviour has returned! (Impression · Chaos +3 · [Branch 1](/story/zen-and-the-art-of-locomotive-maintenance/#branch-1))

### Branch 1

> **Maggie**: Hero? What'd he/she do?

> **Kroger**: He/She tore Jack's little parlour apart. Lorent didn't tell you? All those hooks that bastard had planted in the ironworks got rooted out with it. Puts me in a damn good mood just thinking about it.

> **Lorent**: It's not all good news. Now we'll need people to cover those shifts for now.

> **Kroger**: Ah, to hell with that. They never did any work anyway. Spent all day dragging people off to gamble.

> **Maggie**: Ohhh, so you're the one who did all that! Nice to meet you. I'm Maggie, Chairman of the Screwdriver Union.

> **Snow**: And me! Me too! I helped take down the parlour!

> **Maggie**: And you've got a Luno tagging along? What's she do, then? Is she like that one at the platform who won't shut up about trains? Only this one won't shut up about you?

> **Snow**: Hey! Watch it! I am the Pure-White Redeemer ☆ Demon King of Light! Loyal companion to my Little Minion! Ace Phoxhunter of The Asphodel — Snow!

> **Maggie**: Right. So he/she does all the work, and you stand there making up fancy titles. You're just there for show, then? Same as me.

> **Snow**: What's that supposed to mean? For your information, I am—

> **{nickname}**: Snow, you can list your mighty titles later...

> **Lorent**: Well. As you've probably gathered, the Chairman of the Screwdriver Union is, in fact, a child.

> **Lorent**: Having a figurehead wasn't exactly the plan. The problem was, no adult was willing to take the position. Being Chairman of the Screwdriver Union means openly standing up to Eisenbahn.

> **Maggie**: Mhm. They told me, "It's just like being in charge of the kids up on the skylights. Only now, you get to boss around all the workers at the station too. Proper big-shot stuff, right?"

> **Maggie**: So I said yes. Then I got here and realised they'd handed me a sack of crap and called it a crown.

> **Lorent**: Kroger, I've told you not to use that kind of language around her. Look at her now.

> **Kroger**: Oh, piss off. How's that on me? She picked up plenty of it herself out there.
> - What do you mean by "openly standing up to Eisenbahn"? ([Branch 2](/story/zen-and-the-art-of-locomotive-maintenance/#branch-2))
> - Why her, of all people? ([Branch 3](/story/zen-and-the-art-of-locomotive-maintenance/#branch-3))

### Branch 2

> **Lorent**: You've got a decent idea of what the Screwdriver Union is by now, haven't you? We're a workers' union here at the station. We look out for one another. But when all's said and done, we're still workers. We make our living under the people at the top.

> **Lorent**: Whether we eat well or go hungry depends on what they decide. If management's in a good mood, maybe there's an extra loaf of bread on our table. If they're not, we might go two days without a proper meal.

> **Lorent**: And who sits at the top of Bloomfield Station?

> **Maggie**: Eisenbahn's the sun above us! The very reason this station shines! Eisenbahn's the ground beneath us! The very reason this station stands!

> **Kroger**: Whoa! Don't look at me. I never taught her that. I couldn't make myself sing that rubbish if you paid me.

> **Maggie**: That's what those bloody nobles at the Steamwhistle Salon sing.

### Branch 3

> **Kroger**: Don't underestimate her. She's got a name all across the station — Mad Maggie.

> **Maggie**: Uh-uh. It's Maggie the Mighty! Back in the day, I grabbed a wrench in each hand and fought my way down from the skylights to the underground ironworks. Anyone who crossed me got WHAM! WHAM! Three days and three nights, I fought without stopping! Rivers of blood!

> **Maggie**: Wrench up, wrench down, up and down! Didn't blink once!

> **Kroger**: She picked that one up from a bunch of drunks. Nothing to do with me.

> **Lorent**: That's rich, coming from you. You're one of those drunks yourself. The worst of them, in fact.

> **Lorent**: Anyway. The point is, Maggie is more or less the boss of the kids who work up on the skylights. Bringing her on board was our way of tying them together with the adult workers.

> **{nickname}**: I think I understand now. But there's still one thing I'm curious about.

> **{nickname}**: With things the way they are... what leverage do you actually have against Eisenbahn? Or put another way, what's stopping him from crushing the Union outright?

> **Maggie**: Now that's a good question! Right on the mark! Lorent, go on — give him/her that fancy load of rubbish you always give.

> **Lorent**: ...Do you know why we're called the Screwdriver Union?

> **Snow**: I do, I do! Coney told us! You were named after some genius engineer from the Alchemy Academy, right? The one who even improved Phoxichor engines!

> **Lorent**: Then Coney gave you the basics. That engineer died not long after founding the Union, but his knowledge didn't die with him. Before he passed, he taught the workers what he knew. They passed it down from one generation to the next, and we still carry it today.

> **Snow**: Ohhh, I get it~ So you know things about Phoxichor engines that Eisenbahn doesn't!

> **Lorent**: Exactly. We rely on Eisenbahn for our wages, but Eisenbahn relies on us to keep his Phoxichor engines running.

> **Lorent**: That's the balance we're trapped in. He can work us to the bone, but he can't afford to drive us away completely. We can push back, but only so far. At the end of the day, he still controls the work we need to survive.

> **Maggie**: Tch... bunch of cowards. If you ask me, we should grab our wrenches and smash every one of Eisenbahn's house dogs.

> **Kroger**: Now that's a plan I can get behind.

> **Lorent**: ...Before anyone starts swinging a wrench, there is something else we need your help with...

> **{nickname}**: Me? Again?

> **Lorent**: Sorry, but yes — again. One of our people has gone missing. He's the current keeper of the Screwdriver Union's engineering know-how. Everyone calls him the Sleep-On-It Zen Master.

> **Snow**: The Sleep-On-It Zen Master...? How do you even end up with a name like that?

> **Kroger**: Because the man's an idiot. Ask him a question and he'll never answer you on the spot. He'll go home, sleep on it, then come back the next day as if the answer came to him in some grand bloody revelation.

> **Maggie**: He calls it Zen and the Art of Locomotive Maintenance. I think he just wanted an excuse to go drinking.

> **Kroger**: Funny thing is, he only got into all that Zen nonsense after a night out drinking with some Starweavers from Huaxu. Pinched the whole idea and started acting like it was his life's philosophy. Load of rubbish, if you ask me.

> **Lorent**: Anyway. He's gone missing, and we need someone to find him. Our last lead points to one of the foremen, so...
> - Let me guess. You need me to look into it? (Impression · Empathy +3 · [Branch 4](/story/zen-and-the-art-of-locomotive-maintenance/#branch-4))
> - So I'm working for free again? (Impression · Benefit +3 · [Branch 5](/story/zen-and-the-art-of-locomotive-maintenance/#branch-5))

### Branch 4

> **Lorent**: ...Right. As I said, our last lead points to one of the foremen.

### Branch 5

> **Maggie**: Exactly! But you're right. You've been helping us all this time, and you're not even one of us. So I've decided — you can have my title. From now on, you're Chairman of the Screwdriver Union!

> **Lorent**: Truth be told, he's one of Eisenbahn's lapdogs. Start digging into him, and you're practically picking a fight with Eisenbahn himself. Especially since they know every face in the Union.

> (She solemnly lifts an imaginary crown from her head and tries to place it on yours, only for Kroger to stop her at once.)

> **Lorent**: Under the circumstances, an outsider is our best option. A fresh face. Someone who won't be staying at the station for long.

> **Kroger**: You little menace, knock it off!

> **{nickname}**: Fine, fine. I'll help you.

> **Lorent**: You know, there's a reason I keep turning to you. People like us learn not to expect kindness from anyone. But somehow, you still have some to spare.

> **Snow**: Pff, save it! That's exactly what people say when they're trying to sweet-talk you into more work! So lame!

> **Maggie**: Exactly! See? Even the Luno sees through you, Lorent. You're a jerk.

> **Lorent**: Yes, yes, I deserve that. And you're right — it's not fair to keep asking you to do this on your own. So this time...

> **Lorent**: Kroger is coming with you.

## Go to the ironworks
> Before you can even collect your reward for the last request, another one lands in your lap. At your first meeting with the actual chairman of the Screwdriver Union, you discover — to your surprise — that the chairman is only a child. Somehow, one small act of kindness leaves you with the job of finding the union's Sleep-On-It Zen Master. Since you've already agreed, you might as well help them one last time.

> **Snow**: We're back here again...? Haven't we been running in circles through this place all day?

> **Kroger**: Pff. I've been running in circles round here for years. Keeps life interesting, doesn't it? New faces every day.

> **Snow**: Really? They all look the same to me. Tired.

> **{nickname}**: Let's stay focused. Which one is the foreman Lorent wanted us to talk to?

> **Kroger**: Easy. Look around. See the bloke strutting about like he owns the place, with that smug grin you just want to punch off his stupid face? That's your foreman.

> **{nickname}**: ...That does narrow it down.

> **Kroger**: Work here a few days and you'll stop smiling too.

> **Snow**: So how are we supposed to ask him about the Sleep-On-It Zen Master? Play the sympathy card again? I'm ready!

> **Kroger**: The sympathy card? On a foreman? Now that's funny. The workers here are miserable for real. Foremen hear sob stories all day long. They won't blink at your little act.

> **Kroger**: That said... I've got an idea. Might be a bit risky, though.

> **{nickname}**: (How should we go about this?)
> - (Come up with your own plan.) ([Branch 6](/story/zen-and-the-art-of-locomotive-maintenance/#branch-6))
> - (Hear Kroger out.) ([Branch 7](/story/zen-and-the-art-of-locomotive-maintenance/#branch-7))

### Branch 6

> **{nickname}**: If these foremen are all Eisenbahn's men, then we'll act like Eisenbahn's biggest admirers.

### Branch 7

> **{nickname}**: Let's hear it. We're not scared of a little risk.

> **Kroger**: Admirers? Of Eisenbahn? How'd you say that with a straight face? Ugh... now you've got me thinking about it. Makes my skin crawl.

> **Kroger**: Hah. Got some guts, I'll give you that. Fine, then I'd better not disappoint. Here's the plan: we rough him up till he talks. See that spot over there?

> **{nickname}**: Do you know this foreman's name?

> **Snow**: Where?

> **Kroger**: His name? Olaf.

> **Kroger**: Right there. That spot. Here's how it goes. I'll shout when it's time. Then I act drunk and kick up a fuss. I jump you, you scream for help and run over there. Make enough noise to catch the foreman's eye and draw him in.

> **{nickname}**: Olaf... Right. Snow, let's go.

> **{nickname}**: ...Jump me?

> **Kroger**: Pretend to. Don't get precious. Make sure to make a racket, and get the foreman looking this way. Soon as he comes over... we jump him.

> **Snow**: ...Jump him?

> **Kroger**: Yeah. You two really are friends, aren't you? Even say the same things. Anyway, that's the plan. Let me know when you're ready.

## Trick the foreman
> Your group manages to find the foreman — the last person to see the Sleep-On-It Zen Master before he disappeared. When it comes time to decide how to get him to talk, you reject Kroger's suggestion and offer another way.

> **{nickname}**: Excuse me, sir.

> **Olaf**: Hm? Who're you? Don't think I've seen you before. You don't work at the ironworks, that's for sure.

> **{nickname}**: No. But I know who you are. Olaf, one of Mr Eisenbahn's most trusted foremen.

> **Olaf**: You know my name? Wait... Don't tell me I've finally made it into one of the Steamwhistle Salon's rankings. Which one was it? Employee of the Year? Stationmaster's Favourite?

> **Olaf**: Ahem. Well... either one would make sense. I have been doing excellent work lately. Come to think of it, Mr Eisenbahn has been trusting me with more and more important duties...

> **{nickname}**: Exactly. You're quite the name at the Steamwhistle Salon these days. Some people are even saying you might replace Mr Eisenbahn's current adjutant and become his new right-hand man.

> **Snow**: That's right! We're here to interview you! The Steamwhistle Salon never misses a story about Mr Eisenbahn!

> **Olaf**: Oh, you're too kind. I wouldn't dare dream of replacing his adjutant. Employee of the Year, though... Well, that's certainly possible. So you're from the Steamwhistle Salon? Then you must be...

> **{nickname}**: That's right. And if you answer our questions, we'll make sure the right people at the Salon hear about it.

> **Olaf**: Oh, of course! Absolutely! Ask away! I'll tell you everything I know.
> - You mentioned Mr Eisenbahn had trusted you with some important work recently? ([Branch 8](/story/zen-and-the-art-of-locomotive-maintenance/#branch-8))

### Branch 8

> **Olaf**: Oh, nothing terribly important. Some of the workers have been getting sticky fingers lately. A few days ago, we caught a petty thief sneaking into the infirmary.

> **Olaf**: The Stationmaster ordered us to keep him locked up in there and make sure the Screwdriver Union didn't hear a word. Naturally, I was chosen to oversee the matter personally.
> - Stealing? From the infirmary? ([Branch 9](/story/zen-and-the-art-of-locomotive-maintenance/#branch-9))

### Branch 9

> **Olaf**: That's right. The thief's name is Hugh. Quiet fellow, normally. Never causes trouble. Maybe he'd had too much to drink that night. Anyway, he broke into the infirmary and started poking around before a patrol caught him red-handed.

> **Olaf**: We checked with the doctor on duty afterwards. Nothing was missing. Otherwise, he'd be in far worse trouble than he is now.
> - Why keep it from the Screwdriver Union? ([Branch 10](/story/zen-and-the-art-of-locomotive-maintenance/#branch-10))

### Branch 10

> **Olaf**: Oh, come now. The Steamwhistle Salon must know that much already. The Screwdriver Union is always making trouble for the Stationmaster. And now we've caught one of theirs red-handed. Naturally, the Stationmaster means to make use of it.

> **Olaf**: Though lately... well, you know how it is. We have someone important at the station, and the Stationmaster has been rather occupied. Once things settle down, I imagine he'll use Hugh to put the Union back in its place.
> - (That's all I needed to know.) ([Branch 11](/story/zen-and-the-art-of-locomotive-maintenance/#branch-11))

### Branch 11

> **{nickname}**: It seems Mr Eisenbahn really does trust you. Leaving such a delicate matter in your hands... I may have to move you up a few places on my list of his most capable subordinates.

> **Olaf**: R—Really? You mean that? Thank you! Thank you very much! I'll work even harder from now on! Please put in a good word for me!

> **{nickname}**: You've been very helpful. That will be all for today's interview.

> **Olaf**: Of course! Thank you for your time! See you around!

> (He snaps into a perfect Imperial salute, looking less like a foreman than a soldier reporting for duty.)

## Beat up the foreman
> Your group manages to find the foreman — the last person to see the Sleep-On-It Zen Master before he disappeared. When it comes time to decide how to get him to talk, you decide to go with Kroger's suggestion.

> **Snow**: Little Minion, why would you agree to a plan this stupid!?

> **Kroger**: AAAAAAARGH! Sod this job! I'd rather be having a beer than breaking my back here! You! Yeah, you! Foreman! This is your fault! I'm gonna kick your arse!

> **Snow**: Help! He's really coming after us!

> **Kroger**: Oi! What the hell!? I'm supposed to be hitting you! Why are you hitting me back!?

> **{nickname}**: Same difference. I'd rather not be the only one getting punched.

> **Kroger**: Bloody hell! Knock it off... Wait, he's coming! Get over there! Now!

> **Foreman**: What's going on here? Had too much beer and lost your mind again?

> **Snow**: Now! Get him!

> **Snow**: Nice punches, Little Minion!

> **Kroger**: Ugh... That wasn't the plan.

> **{nickname}**: If I'd really been trying to beat you up, you'd be on the floor with him.

> **Foreman**: Urgh... My head... My arse... Have you all lost your minds!?

> **Kroger**: Huh? Wait... Aren't you our foreman? Why are there three of you? You got twin brothers or something?

> **Foreman**: Kroger! Drinking on the job again, are you? You really want your pay docked this time? I'm telling you, even if Lorent comes begging on your behalf, it won't do a damn thing. You asked for this.

> **Kroger**: Nah. Don't like that answer.

> (Still playing the drunken lunatic, Kroger lunges forward and starts pummelling the foreman again.)

> **Foreman**: Stop it! Stop! Why do you always get like this when you're drunk!?

> **Kroger**: Mmm... Your twin brother's talking to me... Hmm? Now your twin's got a twin too...

> (Kroger shoots you a quick look, then dramatically "passes out" at your feet.)

> **Foreman**: You drunken bastard. You hopeless bloody idiot. And you — who the hell are you supposed to be? You hit me too! Don't think I didn't notice! You work here? I'll remember that face!

> **{nickname}**: Suit yourself.

> **Foreman**: Don't get clever with me! You'll regret this!

> **{nickname}**: Where's the Sleep-On-It Zen Master?

> **Foreman**: Sleep-On what? What are you talking about?

> **Snow**: Oh no! Little Minion, nobody told us his real name!

> **Kroger**: Hugh! One more drink! Just one more! Hugh! Where are you going?

> **{nickname}**: ...Where's Hugh?

> **Foreman**: Wait... You lot are in on this too? You're working with that thief?

> **Snow**: What? Hugh is a thief?

> **Foreman**: What is wrong with you people!? You beat the hell out of me, and now you're acting like you don't even know what's going on!? Did you lot hit me for nothing!?

> **{nickname}**: Cut the crap. Where's Hugh? Tell me, or I'll hit you again.

> **Foreman**: All right! All right! I'll talk! Don't hit me! Hugh snuck into the infirmary a while back, middle of the night. Tried to steal something. We caught him red-handed.

> **Foreman**: Nothing was missing when we checked, but the Stationmaster said to keep him there unless someone came looking. So he's been tied up in the infirmary ever since. If you want him, that's where he is.

> **Snow**: Huh? So they tied him up and just... waited for someone to come looking?

> **Foreman**: Stationmaster Eisenbahn wanted him kept there. We were just following orders. I've told you everything. Can I go now?

> **{nickname}**: Get lost.

> (The foreman scrambles away as fast as he can. Only then does Kroger spring back to his feet, looking remarkably refreshed.)

> **Kroger**: Heh heh...

> **{nickname}**: You enjoyed that, didn't you?

> **Kroger**: Heh heh... Maybe a little. Come on. Let's go.

## Head to the infirmary
> After prying the Sleep-On-It Zen Master's whereabouts out of Olaf, the foreman, you learn that Eisenbahn's men somehow mistook him for a thief and locked him up in the infirmary. Time to bust him out.

> **Kroger**: Back when Lorent said there was something special about you, I thought he was talking rubbish. Now... I think I see what he meant.

> **{nickname}**: What is it, kindness?

> **Kroger**: Pff. None of that crap. Can't tell you what it is. I can barely read, and I don't have the fancy words for it. Just... something. And it sure as hell isn't kindness.

> **Snow**: I know what it is! {nickname} has amazing fighting skills, and I have a very smart brain! Together, we are invincible!

> **Kroger**: Heh. Whatever it is, it's got nothing to do with you.

> (Kroger picks the infirmary lock with practised ease. Inside, you finally come face-to-face with the Sleep-On-It Zen Master himself — bound hand and foot, with a strip of tape over his mouth.)

> **Kroger**: Hahahaha! Look at you! Trussed up like a chicken!

> **Hugh**: Mmph! Mmph-mmph! MMPHHH!

> **Kroger**: What's that? Couldn't quite catch it. Hahahaha!

> **Snow**: Aww... poor guy. Little Minion, let's untie him first!

## Help Hugh "remember"
> After a less-than-friendly exchange, you finally learn why Hugh was arrested and what kind of trouble he's in. But the ironworks can't afford to lose an engineer — even one as hopelessly incompetent as him. And so, you decide to help him recover the manual he values more than life itself.

> **{nickname}**: Snow, this is rare.

> **Snow**: Hm? What is? What's rare?

> **{nickname}**: Two good ideas in one day. That has to be a personal best.

> (Kroger somehow turns up with several bottles of cheap, sharp-smelling liquor and lines them up neatly across the table.)

> **Kroger**: Three bottles of Rustgut and one bottle of rough spirits. Your usual, right? If that's not enough, I'll fetch more.

> **Hugh**: Should be enough... Unless you're drinking too.

> **Kroger**: And if I get drunk, who's supposed to get anything done? Less talking, more drinking. If that's enough, get on with it. Not like you're much use for anything else.

> **Hugh**: I'm useless? I'm the Union's Sleep-On-It Zen Master. You're the one who's good for nothing but drinking and picking fights. In fact, this whole mess started because you got drunk and beat me up last time—

> **Kroger**: Everyone in the Union knows I start swinging when I'm drunk! You're the idiot who picked a fight with a drunk and lost! Now stop yapping and drink, or I'll knock your teeth out.

> **Hugh**: You brute! Rabid dog! Violent lunatic! I'm not wasting another breath on a savage like you.

> **Snow**: Can these two get through a normal conversation without starting a fight?

> **{nickname}**: Guys, remember why we're here?

> (Hugh rolls his eyes at Kroger, grabs a bottle, and starts chugging without another word.)

> **Kroger**: Those inner-city toffs always want something to nibble while they drink. We've got no snacks, so we'll make do with conversation.

> **Snow**: You mean a little chat? Ooh, sounds fun! What should we talk about? Little Minion, you pick!

> - Let's talk about work. ([Branch 12](/story/zen-and-the-art-of-locomotive-maintenance/#branch-12))
> - Let's talk about your personal life. ([Branch 13](/story/zen-and-the-art-of-locomotive-maintenance/#branch-13))
> - Let's talk about the manual. ([Branch 14](/story/zen-and-the-art-of-locomotive-maintenance/#branch-14))

### Branch 12

> **Kroger**: Ha! Life down in the ironworks is grand. Every day, we clock in with big smiles, bright eyes, and hearts full of hope.

### Branch 13

> **Kroger**: Mine or his? Nothing worth hearing about me. Hugh, though... weren't you chasing that bakery girl for a while? What was it you did? Love letters? Flowers on her doorstep?

### Branch 14

> **Kroger**: Tell me something, Hugh. Was that manual really as useful as you made it sound? Did it actually have a fix for every problem in locomotive maintenance?

> **Kroger**: Best part is after work, of course. A few mates round a table, drink in hand, talking about how grand our lives are. Nothing better, eh, Hugh?

> **Kroger**: You've been here, what, a few years now? Must've fallen for half the girls at the station by now. Ever actually got anywhere with any of them?

> **Hugh**: More or less. For the usual problems, at least. Jammed parts, bad lubrication, routine maintenance... it covered most of what we deal with day to day. You know how it is. Nothing truly serious ever happens around here.

> **Hugh**: Heh... You're either joking or you've lost your mind.

> **Hugh**: What would you know? It's hard enough just scraping by here. Romance is something you worry about after you've got your life in order.

> **Hugh**: And when something does go seriously wrong, nobody comes to me. They go straight to Eisenbahn, that old bastard.

> **Kroger**: You think so? Sounds like your everyday to me. You wander into the ironworks, sort out a few little problems, then wander straight off to the tavern. Get blind drunk, wake up the next day, and there's still a line of workers coming to you, hat in hand.

> **Kroger**: Ah... wait. That's right. You did have a girlfriend once. Why'd that end again? Oh, right. You kept throwing her out of your room every night.

> **Kroger**: So let me get this straight. You used that manual to fix problems for years... and you still couldn't do without it? Hugh, you're a bloody idiot.

> **Hugh**: Could you not make it sound like I had it easy? Do you know what it's like, everyone calling you "Master" when you know you're one question away from being exposed as a fraud? Every day, I was terrified someone would ask me something the manual couldn't answer.

> **Kroger**: Do you know how cold Icelake gets after dark? Sending a girl out into that is practically attempted murder.

> **Hugh**: Hey, I have feelings, you know! How was I supposed to know the manual would disappear one day? And it's not like I remembered nothing. I remembered some of it. A little. A tiny little bit...

> **Kroger**: That's on you. Should've learned the trade properly in the first place.

> **Hugh**: That's because—

> **Kroger**: Right. The important bits. Like which way to turn a wrench.

> **Hugh**: You—! Ugh, forget it.

> **Kroger**: Never made sense to me before. Now it does. You had to read that manual in secret every night, didn't you? Couldn't have anyone finding out the truth behind the whole Zen Master thing. So out she went. Am I right?

> **Hugh**: ...

> (Hugh fails to think of a comeback. He falls silent and takes a long swig from the bottle.)

> **Hugh**: ...

> (Hugh fails to think of a comeback. He falls silent and takes a long swig from the bottle.)

> (Hugh fails to think of a comeback. He falls silent and takes a long swig from the bottle.)

> **Snow**: Hugh, remember that time you and Kroger got drunk, and he beat you up?

> **Hugh**: Hic... What? I'm not drunk... I'm Hugh! Kro-Kro-Kroger... hic! That rabid dog! Wasn't he here just now? Where'd he go? I should've—hic!—given him a proper beating!

> **Snow**: No idea. Maybe he went back to the ironworks. Want to go find him?

> **Hugh**: Right... hic! Find him... make him paaay... hic!

## Follow Hugh
> Under Kroger's relentless verbal assault, Hugh soon drinks himself into a stupor. Now all you need to do is follow close behind and watch where he stops — you never know where the missing manual might turn up.

> **Snow**: Whoa... Look at him wobbling all over the place. Are we sure this is going to work?

> **Kroger**: He's like this every time he gets drunk. He's fine. Besides, this was your idea, wasn't it?

> (The Sleep-On-It Zen Master stops here. Could this be where he lost the manual?)

> **Snow**: There's nothing here...

## Keep an eye on Hugh
> Following a drunk around is an absurd way to solve a problem, but at this point, it's the only lead you've got.

> **Passing Worker**: Hey, isn't that the Sleep-On-It Zen Master? What's he doing plastered at this hour?

> **Teasing Worker**: Sleep-On-It Sot, more like~ Leave him. We've got work to do.

> **{nickname}**: Sounds like everyone knows him around here.

> **Kroger**: Course they do. When half the machines in the ironworks have passed through your hands at some point, people remember your name. If only he'd lay off the drink...

> (The Sleep-On-It Zen Master stops here. Could this be where he lost the manual?)

> **Kroger**: Nothing here but rubbish!

## Keep following Hugh
> Is this really going to work...?

> (The Sleep-On-It Zen Master finally collapses by the roadside, out cold.)

> **Kroger**: Oi! You moron! Get up!

> **Snow**: Um... maybe try waking him up without kicking him?

> **Kroger**: Damn it! We've been trailing this idiot across half the station and found nothing. Bloody waste of time!

> **Ironworks Worker**: Excuse me...

> **Kroger**: What? Who the hell are you?

> **Ironworks Worker**: Mr Kroger... I—I'm not here for you. I'm looking for the Sleep-On-It Zen Master. He—

> **Kroger**: No Zen Master here. Just a drunken moron passed out on the ground.

> **Ironworks Worker**: Huh? He's that far gone? He was completely wasted a couple of days ago too, but at least he could still take a look at one of our machines.

> **{nickname}**: A couple of days ago?

> **Ironworks Worker**: Yeah. Haven't seen him in the ironworks these past few days. One of our machines has been acting up, and we didn't know who else to ask.

> **Kroger**: What's wrong with it? Is it holding up work?

> **Ironworks Worker**: Nothing major. Still, we'd feel better if someone looked at it. Since he's obviously in no state to help right now... would you mind coming over instead?

> **Snow**: Us? We don't know the first thing about fixing machines.

> **Kroger**: Doesn't matter. Just go and have a look. If you can't fix it, come back. I'm going to find a bucket of cold water and wake this idiot up properly.

## Inspect the malfunctioning machine
> After following Hugh around for ages without finding a thing, an ironworker comes looking for help with a malfunctioning machine, interrupting this ridiculous little chase. Kroger tells you to go take a look, though you're not at all sure you'll be any help.

> **Snow**: Stand aside! Let the great Demon King inspect the source of your suffering!

> **Ironworks Worker**: It's this thermometer. The Sleep-On-It Zen Master worked on it last time he came by, but for some reason it started acting up again a couple of days ago.

> **Ironworks Worker**: It's not essential, but we use it to check the warehouse temperature before newly delivered Phoxichor goes into storage. If it gets too cold, it can start to solidify.

> **{nickname}**: Put it here. Let me take a look.

> - (Inspect the front.) ([Branch 15](/story/zen-and-the-art-of-locomotive-maintenance/#branch-15))
> - (Inspect the back.) ([Branch 16](/story/zen-and-the-art-of-locomotive-maintenance/#branch-16))

### Branch 15

> **{nickname}**: (A perfectly ordinary thermometer. Cold metal casing. Smooth, clean lines. Beneath the glass cover, the needle points to a temperature that can't possibly be right.)

### Branch 16

> **{nickname}**: (A simple spring-loaded latch. Press the small tab, and the rear casing should come off.)

> **Snow**: All right! Huh? Why's the wobbling?

> **Ironworks Worker**: Ah, sorry. There's something off down here. I reported it for repair a couple of days ago, but nobody's done anything about it yet. Last time the Sleep-On-It Zen Master came by, he noticed it too.

> **Ironworks Worker**: I thought he was just swaying because he was drunk, but then he pulled something from his pocket and wedged it under the leg. Stopped the wobbling right away. Do you have anything we could use? If not, I can go and find a brick.

> **{nickname}**: I don't have anything on me. Could you?

> (The worker hurries off and returns moments later with a brick, which he wedges underneath.)

> **Snow**: That should do it! Now, let's see what's wrong with this thing!

> **{nickname}**: Looks like something's jamming the needle...

> **Snow**: Let me see! Hmm... Oh! It's a little pebble! How did that get in there? My hands are smaller — I'll fish it out!

> (Snow carefully removes the pebble jamming the needle. The needle gives a cheerful little twitch, then slowly settles on the correct temperature.)

> **{nickname}**: Looks like that did it.

> **Ironworks Worker**: That's amazing! You two must be geniuses! Honestly, I don't know what we would've done without you.

> **Snow**: Hehe~ Easy-peasy!

> **Ironworks Worker**: Well, I'd better go and tell the foreman the thermometer's working again. Now the next shipment of Phoxichor can come in on schedule. Thanks again!

> **Snow**: Don't mention it~ A little job like that is nothing for the great Demon King! Come on, Little Minion, let's go find Kroger and Hugh!

## Return to Kroger
> You and Snow solve the workers' problem with ease — and realise it was simple enough that even Snow could have handled it on her own. That leaves you wondering: if the ironworkers' everyday mechanical troubles are really this basic, what is the Sleep-On-It Zen Master actually for? Kroger is probably the only one who can answer that.

> (By the time you return, Hugh is sitting on the ground, soaked from head to toe and staring blankly into space. Kroger stands nearby, dragging on a cigarette.)

> **Kroger**: Hey, you're back. This idiot still hasn't sobered up properly. Any luck?

> **Snow**: It was too easy! The great Demon King and her Little Minion fixed it in no time!

> **{nickname}**: It was so simple I'm not sure it needed an engineer. If they'd looked a little closer, they could've fixed it themselves.

> **Kroger**: Heh. Thought so.

> **{nickname}**: That's odd, though, isn't it?

> **Snow**: Huh? What's odd, Little Minion?

> **{nickname}**: Hugh is the only engineer the ironworks has, and most of what he handles seems to be simple problems like that. If one manual was enough to make him look like an expert, why not share it and train more people?

> **{nickname}**: Whichever way you look at it, something doesn't add up.

> **Kroger**: And why do you think this idiot was the only apprentice who stayed?

> **Snow**: You two keep answering each other's questions with more questions... I'm completely lost.

> **Kroger**: The old engineer who trained Hugh was the best we had in the ironworks. A little thing like that thermometer? He could've fixed it in his sleep. If he'd wanted to, he could've improved locomotive blueprints. We figured more people should learn what he knew, so we had him start teaching the others.

> **Kroger**: And at first, it worked. Workers picked it up fast. The talented ones learned maintenance and repairs in no time, and they got damn good at their jobs.

> **Kroger**: Then they got good enough to realise they deserved better pay. So they went to management and asked for a pay rise. Said they'd walk if they didn't get one.

> **Kroger**: And you know what happened? Bloomfield Station didn't care if they stayed, left, or starved. Management didn't want skilled workers. They wanted obedient ones. So they told them they weren't worth the money and showed them the door. In the end... Hugh was the only one left.

> **{nickname}**: So Hugh wasn't the best one. He was...

> **Kroger**: The cheapest one.

> **Hugh**: Why is that the first thing I hear when I wake up? Life's hard enough. Where's the booze? I need another drink.

> **Kroger**: You stupid bloody moron! Forget the booze! Wake the hell up! We spent half the day chasing you all over the station and still didn't find your damn manual!

> **Hugh**: It's not a damn manual...! How can you even say that? That manual is brilliant. I'll never be half the engineer its author was.

> **Kroger**: Every word out of your mouth makes me want to punch something. So what now? We can't find the manual anywhere. But you've been using the thing for years. You must remember some of it, right?

> **Hugh**: I... I can't. I never thought I'd have to... I...

> **Kroger**: ...I want to punch you in the—

> **Snow**: Uh-uh! No fighting!!!

> **Ironworks Worker**: Zen Master! You're awake!

> **Snow**: Oh, it's you! The thermometer guy. What's wrong? Did it break again?

> **Ironworks Worker**: No, no! I came to return something.

> **Kroger**: What is it?

> **Ironworks Worker**: This.

> (The worker pulls a book from inside his coat and places it in Hugh's hands with a friendly smile.)

> **Ironworks Worker**: Remember this? You were completely plastered that day. Used it to prop up a loose bit. Then after you fixed the machine, you just walked off and left it there.

> **Ironworks Worker**: None of us can read, so we had no idea what kind of book it was. We thought if you were using it to prop up a loose bit, it couldn't be all that important. But one of the lads pointed out it was yours, and that we ought to return it out of respect. So... here I am.

> **Ironworks Worker**: You must be under a lot of pressure, helping people all day. No wonder you drink so much.

> **Kroger**: Him? Pressure?

> **Hugh**: No, no... I'm fine... Thank you! This means more to me than you know. This book is... it's practically my life!

> **Ironworks Worker**: Zen Master, are you crying? Ah, don't cry. If I'd known it meant that much to you, I'd have brought it back sooner. Sorry about all this.

> **Hugh**: No... It's all right... It's back. That's all that matters. Kroger, I can go back to the Union now. The manual's back!

> **Kroger**: ...Well, I'll be damned. After all that running around, this is how we find it?

> **Snow**: Well, however it happened, it's a happy ending!

> **Kroger**: I need to get this idiot back to the Union and report to the chairman. You get back to work.

> **Ironworks Worker**: Right. I'll be off, then. Mr Kroger, please say hello to Mr Lorent for me.

> **Kroger**: Sure. I'll tell him. As for you two...

> **{nickname} & Snow**: Huh...?

> **Kroger**: You're coming too.

## Return to the Screwdriver Union
> With the matter resolved, you've gained a clearer glimpse into the lives of the ironworkers under Eisenbahn's management. Now that you've found the Sleep-On-It Zen Master and the Maintenance Manual he relies on, surely it's time to collect your reward at last.

> **Maggie's Voice**: Lorent, just admit it! You're a bloody coward!

> **Lorent's Voice**: Maggie, not every problem can be solved by throwing punches. Besides, do you really think we have the strength to go up against him?

> **Maggie's Voice**: That's exactly what a coward would say!

> **Snow**: Does anyone in this Union ever do any actual work besides fighting...?

> **{nickname}**: ...Maybe Snow and I should just leave. The job's done, after all.

> **Kroger**: Oh, don't give me that. You've come this far already. Besides, the Union's always been a mess. Come on.

> (Before either of you can object, Kroger shoves you through the door.)

> **Lorent**: I'm not saying another word until you calm down.

> **Maggie**: You—

> **Kroger**: Bad time?

> **Lorent**: No. Couldn't be better.

> **Hugh**: Haha... Uh, hello, Lorent...

> **Lorent**: Hugh. Good to see you're alive. Why are you soaked through and reeking of alcohol? Where did they find you? In a gutter outside a tavern? Face-down in a barrel?

> **Kroger**: Worse. The infirmary. Eisenbahn's lot had him tied up in there. According to them, he was caught trying to steal something.

> **Maggie**: See!? That's what I've been saying! Eisenbahn's doing this on purpose. He's testing how far he can push us. First he had someone steal our ledger, then his people kidnapped Hugh — what's next?

> **Maggie**: Lorent, all you ever do is back down. You keep giving ground, and his dogs keep sinking their teeth deeper into us. By the time he takes the last thing we have to fight back with, it'll be too late!

> **Hugh**: I wasn't kidnapped! I went there myself! That's how I got caught!

> **Maggie**: You did what? Have you lost your mind? Has all that booze finally pickled your brain?

> **Hugh**: No... It's... complicated. I'd have to start from the beginning...

> **Kroger**: Tell her later. I brought back the people who got us out of this mess. We only found Hugh because of them. So how about we stop bickering for five minutes and thank them properly? Maybe even celebrate a little.

> **Snow**: Exactly! We've done so much for your Union. Surely it's time your great heroes received their reward!

> **Lorent**: Thank you so much. Without you, the Union would be in far worse shape than it already is. And after everything you've helped us with, I imagine you have a fairly clear picture of what we're up against.

> **Lorent**: As for a celebration... we can manage that. Would you stay for dinner? We'll skip the drinks, though. I don't trust Kroger not to start another scene.

> **{nickname}**: We still have something important to take care of. We can't stay.

> **Lorent**: Right... Of course. You did say from the start that you wouldn't be staying at the station for long.

> **Lorent**: Honestly, I don't know how you managed to get this much done in such a short time. If every station hand here were even half as productive as you, Bloomfield would have outdone the Imperial Capital's central station years ago.

> **Lorent**: Still, if you're in a hurry to leave, I won't keep you any longer. Here's something for your trouble, and...

> **Maggie**: Here. Take this too.

> (Maggie dashes over, pulls a screwdriver from her pocket, and places it solemnly in your hand.)

> **Maggie**: This is the biggest sign of trust the Screwdriver Union can give. Carry it with you, and any Union member who sees it will know what it means: if you ever need us, we'll do everything we can to help.

> **Kroger**: Whoa. Even I don't have one of those.

> **Maggie**: That's how we do things in the Screwdriver Union. Around here, we stand by our own. You stood by us when we needed it, and we don't have much to give back. So we're giving you the one thing we do have: our loyalty.

> **Maggie**: If you ever run into trouble, just bring that screwdriver back to this station. Everyone in the Screwdriver Union will know you're one of us. Say the word, and we'll come running. Blood, sweat, fists — whatever it takes. So? That loyal enough for you?

> **{nickname}**: Thank you. I'll treasure it.

> **Lorent**: Then I'm afraid this is where we part ways...

> **Hugh**: Take care. And next time you're back, drinks are on me.

> **Kroger**: So we can watch you drink yourself back into the infirmary? Hah!

> **Hugh**: Kroger! You know what? I don't need booze to work up the nerve this time. I'm going to give you a proper thrashing right now!

> **Kroger**: Bring it on, then. With those twig arms? I'd like to see you try—

> (Behind you, their bickering rises in a rough chorus, like screwdrivers and wrenches clattering against empty bottles. With that rowdy racket following you out, you and Snow leave the Union office behind.)

## Get Hugh out
> Following the trail, you locate the infirmary where Hugh is being held. Inside, you find the Sleep-On-It Zen Master himself — Hugh, bound hand and foot, and gagged.

> **Hugh**: Hah...! Oof... Finally. I can talk again!

> **Kroger**: Sleep-On-It Zen Master? More like the Hungover Zen Master. Hahaha! You've really outdone yourself this time, haven't you?

> **Kroger**: So, what happened? How much did you drink before you got yourself tied up in the infirmary?

> **Hugh**: I wasn't drunk... Why would I be drunk?

> **Kroger**: Rubbish. Nobody ends up like this sober. Never mind. You can explain yourself once we're back at the Union.

> **Hugh**: No! I can't! I can't go back to the Union!

> **Kroger**: ...What?

> **Hugh**: Anywhere else is fine. Just not the Union. Not right now.

> **Kroger**: Did they knock something loose in that head of yours? You're the Sleep-On-It Zen Master. Everyone's counting on you to keep those blasted locomotives running. If you don't go back, what are we supposed to do?

> **Hugh**: No... I...

> **Kroger**: Spit it out already, for f\*\*\*'s sake!

> **{nickname}**: Snow, cover your ears. That was rude.

> **Snow**: Too late. I already heard it...

> **Hugh**: I... I don't deserve to be called the Sleep-On-It Zen Master. It was all rubbish. I'm a fraud... It was all because of the book. The Maintenance Manual!

> **Kroger, {nickname} & Snow**: What!?

> **{nickname}**: Wait. I thought you inherited the founder's techniques.

> **Hugh**: "Inherited" makes it sound far grander than it was. Sure, some of the veteran engineers taught me a few things, but I never paid proper attention. Then I found that manual. It had answers to nearly every common mechanical fault you could think of.

> **Hugh**: So I thought, why bother learning the principles? Why crack my skull over measurements and adjustments when the answers were right there? Whenever something broke, I'd look it up, follow the steps, and there it was. Problem solved.

> **Snow**: Wait... So all that "sleep on it and find enlightenment" stuff... was just you going home to check the manual?

> **Hugh**: Exactly! There were several of us apprenticed under the veteran engineers. They all knew I had no head for machinery, and no one expected much from me. But one by one, the others left. And somehow... somehow the only hopeless case was the one who stayed.

> **Hugh**: I couldn't exactly tell everyone the truth, could I? So I made up that ridiculous Zen Master story. Whenever someone came to me for help, I'd say I needed to sleep on it. Then I'd memorise the problem, go home, dig through the manual, and come back the next day with an answer.

> **Snow**: Oh... So that's what was really going on...

> **Kroger**: Book or no book, I don't care. You kept the machines running before, didn't you? Then you can keep doing it now. Come on. You're coming back to the Union.

> **Hugh**: No! I can't! I can't go back!

> **Kroger**: Why the hell not!? What's gotten into you!?

> **{nickname}**: Calm down, Kroger. I think I know what this is about.

> **Kroger**: What?

> **{nickname}**: Sleep-On-It Zen Master — or should I just say Hugh? The thing you tried to steal from the infirmary... it was the Maintenance Manual, wasn't it?

> **Hugh**: Ah... hahah... I suppose you figured it out.

> **Snow**: We searched everywhere, but there's no sign of the manual!

> **Hugh**: I tore the infirmary apart before they tied me up. That snake of a doctor must've hidden it somewhere!

> **Kroger**: And what makes you so sure of that?

> **Hugh**: Because the other day, I woke up in the infirmary with the doctor standing over me, smiling down at me and asking if I felt all right. I didn't dare say a word, so I bolted the first chance I got. When I made it home, the manual was gone.

> **Hugh**: Nobody knew where I kept it — unless the rats in my room suddenly learned to read. So no one could've taken it from there. I must've had it on me when I went out drinking.

> **{nickname}**: Could someone have taken it before you got to the infirmary?

> **Snow**: Right! If the doctor had found something that important on you, wouldn't he have reported it straight to Eisenbahn?

> **Snow**: And if Eisenbahn knew about it, would his people really have left you tied up in here? They'd have been asking where the manual came from and how you got it.

> **{nickname}**: Good point... Snow, that was clever. Surprisingly clever.

> **Snow**: What do you mean, "surprisingly"!? I'm always clever!

> **Kroger**: They're right. Every time you get drunk, you lose your damn mind. You need to do something about that.

> **Hugh**: Oh, you're one to talk! You start picking fights the second you've had a few. That night, I was looking for you, actually.

> **Kroger**: Me? What for?

> **Hugh**: Last time you got drunk, you beat me black and blue. So I thought maybe... if I had a few drinks in me... I could...

> **Kroger**: What? Get drunk and settle the score?

> **Hugh**: That's not the point! This is your fault too! If you'd come drinking with me that night, none of this would've happened!

> **Kroger**: Piss off! You're begging for another beating, you know that? I ought to—

> **{nickname}**: Enough.

> **Snow**: Hehe~ Back at The Asphodel, whenever two customers looked ready to start swinging, Camilla would stick a knife in the chair between them and tell them to behave.

> **{nickname}**: Violence isn't going to fix this. Let's focus on the manual. If the doctor didn't take it, maybe you dropped it somewhere else. Do you remember anything?

> **Hugh**: I don't know... I don't even remember where I went that night. The whole night's a blur.

> **Snow**: I have an idea!

> **Kroger**: It had better be a good one. I'm in a punching mood.

> **Snow**: Lay one finger on me and my Little Minion will flatten you~ But the Demon King is feeling merciful today, so I'll let that slide. If Mr Hugh lost the manual while he was drunk, why don't we retrace his steps from when he started drinking?

> **{nickname}**: That... might actually work.

> **Hugh**: Maybe. But I can't promise I'll remember much. My memory's never been great.

> **Kroger**: We'll take what we can get. Not like we've got a better option.
