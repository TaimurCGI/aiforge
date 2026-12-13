# X Article: fresh reader version (11 Dec)

Based on Taimur's X draft as of 11 Dec (his wording kept), with every line a stranger wouldn't follow made plain, and the unwritten sections V to IX filled in from x-article-paste.md in the same plain style. Chapter order follows his chapter list. Make each chapter title a heading. [ADD ...] lines are media.

Title: How To Make Pixar Style Story Reels With Claude + Higgsfield (Free Kit Inside)

---

hola amigos

This is a guide on how I make story first animated reels that got a marathon running app 2.5M views across 10 countries with zero ad spend. Up to 12% of viewers liked them and people kept commenting to ask for more

The top reel got 340K views on a brand new Instagram account where most reels were getting under 2K... and the idea behind it is simple

[ADD VIDEO 1: the 340K proposal reel]

It's a Pixar style story I made with Claude and Higgsfield for this app. Over 7 weeks the full set of these reels got them 2.5M organic views on new accounts in 10 countries without any ad spend... and now each one costs me about $15 of video to make

Anddd you don't need a running app for this. The same story structure works for any app or product that can be part of a big moment in someone's life. A proposal, a graduation or a surprise visit home

You might be wondering, how did this one blow up?

It's storytelling 101

The viewer finds out the secret before the person it's for. Here we hear him plan the proposal at dinner and she has no idea

And people felt it. Some of the comments (the bottom left is people asking for part 2)

[ADD IMAGE 1b: viewer comments]

Below is exactly how I make them and how to use the same structure for your own product. Every step and what failed and what it all cost me. And the whole system is in a free Claude kit at the end

(it's long so bookmark it now)

What you need
-> Claude
-> Higgsfield, an AI image and video platform, connected to Claude so Claude can use it directly. Nano Banana Pro for images and Seedance 2.5 for video
-> ffmpeg and Python for the edit. Claude runs both for you
(ElevenLabs only if you want separate voices. Seedance makes its own)

Chapters
I. The one thing every winner had
II. Using it for your product
III. The numbers behind it
IV. How I make one
V. What failed
VI. Every note becomes a check
VII. What this won't do for you
VIII. What it costs
IX. The free kit

I. The one thing every winner had

The viewer learns the secret before the person it's for

It's like watching someone walk up to their own surprise party. You already know what's behind the door so all you want is to see their face

In the proposal reel a guy tells her family at dinner that he wants to propose during her marathon. We know and she doesn't. So now you have to stay until his voice message plays in her earbuds 500 metres from the finish

Every winner had the same four parts
-> the most shocking line in the first half second ("I want to marry your daughter")
-> the viewer gets let in on the secret
-> one line says when it will happen ("500 metres before the finish line")
-> the payoff. He says the message again to her face at the finish and they hug

II. Using it for your product

Every product can be linked to a moment where it makes something big happen in someone's life. That moment will be the plot of your story. The marathon app plays voice messages from friends and family in a runner's earbuds during the race. So the moment was his message playing mid race and the proposal was the secret hidden inside it

So ask yourself... what moment does your product make happen? And what secret could the viewer know before the person it's for?

-> a food delivery app. A son orders his mum's favorite meal to her hospital bed
-> a banking app. He sends the last payment on his dad's loan
-> a language app. She learns Punjabi in secret so she can talk to her grandma on her birthday
-> a phone number company. In my Black Friday ad a grumpy man dials a mom's number from memory to return her bag. The number being easy to remember is the whole plot

III. The numbers behind it

The app posted on a separate Instagram account for each country. I didn't want to trust my gut so I scanned 409 of the videos posted for this client and broke down the 34 reels that passed 10K views. 8 of the 9 reels over 50K had this exact structure

On the same accounts the reels that kept the secret from the viewer until the end flopped
-> US account. 2K views when the viewer found out at the end and 60K when the family planned it in front of us
-> German account. 424 views when the secret was kept vs 167K when the viewer knew
-> Spanish account. 159 vs 23K

But the structure doesn't decide how big a reel gets. The same script got 144 views in Australia and 170K in Germany. What it decides is whether people stay. The German winner is about a girl who calls her stepdad Papa for the first time mid race. About 60% of viewers were still watching when she said it

Credit where it's due. The proposal story came from the client and I cut 11 lines and moved "I want to marry your daughter" to the very first frame. The German one was my script

IV. How I make one

1. Pick the story from the numbers
I count a reel on a new Instagram account as a winner at 3,000+ views and 100+ likes. Remake the winners first

2. Script
Someone speaks in the first half second and that line is also the first caption. Then the secret and when it will happen and the payoff. Under a minute

3. Character sheets
A character sheet is one image of a character from the front, three quarter, side and back. Every shot is made from it so the character looks the same all the way through. One character per sheet on plain grey. From my testing Nano Banana Pro works best for this

[ADD IMAGE 2: character sheet]

4. Sets and start frames
One empty set per location. Then a start frame for each clip. That's the first image of the clip with everyone in it already in place, and the video model animates from it. About 6 per reel. Each clip's camera cuts are written into its prompt

5. Storyboard
I approve the frames before a single second of video gets paid for

6. Video
Seedance 2.5 bec it was the only model that gave me good results. If you want to save costs use Seedance 2.5 Flash at 720p and upscale to 1080p. It's just as good as the full Seedance 2.5

This is the exact prompt behind the first 8 seconds of the 340K reel. Swap in your own people and place and keep the structure

[PROMPT BLOCK: unchanged from your draft]

7. Take check
AI voices sometimes skip or mispronounce words. So have Claude run every take through Whisper (speech to text) and check it word for word against the script. Plus a sound by sound check for the words Whisper mishears

8. Edit in code
Claude can do the editing for you with ffmpeg and Python. Captions come from the script and never from speech recognition. Music and sound go in during the edit

9. Review
Do a manual QC to make sure there are no glitches or inconsistencies and tell Claude to fix them if needed

V. What failed

-> Translating. Each country got the reel in its own language. On our biggest German reel the top comment was "The translation is sometimes really scary" with 52 likes. From then on every line was written in that language from the story itself and never translated

-> Fixing frames by editing them. It was slow and it only half worked. So now we make the frame again from the approved character sheets. A wrong frame fed back in just gets the same mistake again

[ADD IMAGE 3: before and after. Mum's sun hat was missing and Dad's flat cap came out as a baseball cap. One edit only half fixed it so the frame was made again]

-> Cheaper models. I tested Seedance 2.5 and Seedance 2.0 and Kling 3 and Kling 4 and Wan 3.0 on real story shots and only Seedance 2.5 gave good results. On Wan I wrote "the video doesn't make sense. all closeup angles are so bad"

-> Close ups after a cut. The video model only sees the start frame so it invents every new face after a cut... and the same man became two different people. Now group moments with no lines stay on the opening camera angle

VI. Every note becomes a check

If the problems you've told Claude to fix keep coming back again and again for every new batch, there's a solution

Every problem you flag should go in a log and it isn't done until a prompt rule or an automatic check enforces it

These are the rules Claude checks before anything gets made
-> someone speaks within the first half second
-> the viewer knows the secret before the person it's for
-> every line sounds like a real person talking
-> every image comes from the approved character sheets
-> one start frame per clip with everyone in that clip in it
-> never feed a wrong frame back in. Make it again
-> the video model gets the start frame and the prompt and nothing else
-> every prompt says which language to speak and says no music
-> nobody looks into the camera
-> cut it like a film. Our winners had about 25 shots of about 3 seconds each and most of them were faces. A remake of the same story with 4 wide shots where the camera never moved got 106 views
-> captions come from the script and never cover a face

VII. What this won't do for you

-> It won't give you a good story. A good model can't fix a bad story and several of our best ones came from the client's own ideas
-> One post per account tells you very little. The same script went from 144 views to 170K
-> A person still has to watch every video in every language. The AI flagged things wrong in both directions and I overruled it more than once

VIII. What it costs

I paid $0.23 a second for Seedance 2.5 at 720p and $0.15 for Flash. On Higgsfield you pay in credits so check its current prices

-> The 340K proposal reel. About $26 and $5 of that was retakes
-> The batch it came from. 9 countries for about $200 so about $22 a reel
-> A batch in 10 countries on Kling 4.0. About $13 a reel on first takes and then 47% of the spend went on fixes
-> The same story on Seedance 2.5 Flash in 10 countries. About $15 a reel

Retakes are where the money goes. Images and Claude usage and my time aren't in these numbers

IX. The free kit

Everything above is in a free Claude kit. 7 Claude skills (instruction files Claude follows) that run the whole process from picking the story to the final checks. The rules, the prompt structure and the problem log are all in it

story-reels-kit.pages.dev
Paste this Article's link there to unlock it. No email. Just follow so you see the next one

If you make something with it quote this Article with your reel and I'll share the best ones. And a like or RT helps more people find this

If you're a brand and you'd rather have this made for you my DMs are open

~T
