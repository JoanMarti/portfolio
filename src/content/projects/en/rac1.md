---
title: RAC1
headline: "A radio website that explains what is on air"
summary: "A redesign concept for the most listened to radio station in Catalonia: live radio that makes sense, a home page that is easier to read, and a version of the site for each listener."
client: "RAC1 (own concept, not commissioned)"
sector: "Radio and media"
year: "2026"
role: "Product designer: research, strategy, UX and UI"
team: "Own concept, with Claude for analysis and prototyping"
duration: "December 2026"
tools: [UX audit, Benchmark, HTML prototype, Claude]
cover: onair
shot:
  src: /projects/rac1/result.webp
  alt: "Redesigned RAC1 home on desktop: the live programme with an audio wave that runs through the schedule, today’s programmes with their length, and the first stories about what is being discussed on air."
  note: "Independent concept. RAC1 and Grupo Godó have not commissioned or reviewed it. Sample headlines."
fold: [3, 4, 8]
featured: false
order: 4.8
kind: side-project
discipline: [product, visual]
tldr:
  - "RAC1 leads radio in Catalonia, but its website focuses on playing the shows and offering related information, when it could be more dynamic, clearer and personal to each listener."
  - "I measured the home, compared eleven radio stations and redesigned the website around what listeners come for: playing the live show, getting to the news more easily and, if they sign up, receiving information that fits their needs. The proposal covers the responsive website only. What works would later be reviewed for the native iOS and Android apps."
  - "A clickable prototype of four pages in two sizes, with seven moments in the morning show, a visible source on every story, a page that adapts to each listener and a plan to release it in phases. It has not been tested with listeners yet."
metrics:
  - value: "0 → 7"
    label: "named moments in the live show"
    method: "Today the player bar has no marks. In the prototype, El món a RAC1 is split into seven sections with a time and a title"
  - value: "0 → 100%"
    label: "of La Vanguardia stories show their source on the home"
    method: "Audit on 29 December 2026: 16 of 55 stories came from the newspaper and none said so on the home. In the prototype all of them do"
  - value: "38 → 6"
    label: "links in the main menu"
    method: "Counted on rac1.cat and in the prototype"
  - value: "4.0 → 5.2"
    label: "contrast of text on red"
    method: "Calculated with the WCAG formula. Level AA asks for 4.5 for small text"
links:
  - label: "Open the prototype"
    href: https://campecha.com/prototypes/rac1/
  - label: "Current RAC1 website"
    href: https://www.rac1.cat/
---

## At a glance

<dl class="glance">
<div><dt>Product</dt><dd>The responsive RAC1 website: home, live page, story and personal page. The native apps are outside this proposal.</dd></div>
<div><dt>Who it is for</dt><dd>Listeners who join a show late, readers with the radio on, and people who arrive from a link.</dd></div>
<div><dt>What stays</dt><dd>A player that already works, the advertising that pays for the site, and the stories that come from La Vanguardia.</dd></div>
</dl>

## The problem

RAC1 is the leading radio station in Catalonia, with 1,086,000 listeners a day. Its website is mainly built for two things: listening to the shows live and looking up information related to them.

When I analysed it in depth, I saw that it can be much more: a more accessible and relevant platform, where listeners sign up, become part of RAC1 and create their own version of the site with the shows and topics they care about.

There is room to grow and something to build on. In podcasts, RAC1 [comes third](https://www.cac.cat/sites/default/files/2026-09/BIAC34_CA.pdf). Its app already has a personal area, [“El meu RAC1”](https://apps.apple.com/us/app/id413261937), for downloads and saved podcasts. And 3Cat, the group behind Catalunya Ràdio, already [lets people register](https://www.3cat.cat/avis-legal/privacitat/registre/) for a personalised experience.

### The challenge

> Turn a website for listening to the radio into a RAC1 of your own.

- **More dynamic.** Content changes with what is on air, the time of day and what each person follows.
- **Clearer.** A structure with levels that says what matters, who tells it, and whether you read it or hear it.
- **More personal.** Signing up makes sense because it lets you resume, save and choose.

### The home I started from

I first looked at the site as a listener who joins late. The player is good: it keeps playing when you change page, lets you go back one hour and returns to live with one button. The barriers are in everything around it.

<figure class="annotated" aria-label="Current RAC1 home, with five problems marked"><div class="ann-img"><div class="ann-box"><img src="/projects/rac1/before.webp" alt="Schematic recreation of the current RAC1 home: a red header with the player, a black menu, a 970 by 250 ad, and a grid of stories with headlines of the same size." loading="lazy" /><span class="ann-n" style="left:52%;top:14.5%">1</span><span class="ann-n" style="left:62%;top:9.2%">2</span><span class="ann-n" style="left:86%;top:38%">3</span><span class="ann-n" style="left:33.5%;top:69.5%">4</span><span class="ann-n" style="left:64.5%;top:94%">5</span></div></div><ol class="ann-list"><li><strong>A bar with no marks</strong> You can go back one hour, but nothing says where the interview starts. You search blind.</li><li><strong>Text below the minimum contrast</strong> The next programme is set in black on red at 13 pixels. It reaches 4.0 to 1, and WCAG AA asks for 4.5.</li><li><strong>An ad before the news</strong> 250 pixels of advertising separate the live show from the first headline.</li><li><strong>Everything weighs the same</strong> 44 of 55 headlines measure 21 pixels. The story of the day and a curiosity look alike.</li><li><strong>La Vanguardia is missing</strong> 16 stories come from the newspaper. Nothing on the home says so, and in 11 of them the credit sits at the end of the text.</li></ol></figure>

*A scale recreation based on my own measurements, without the real photos or headlines.*

## What I measured before designing

I have no access to RAC1 analytics, so I started with what can be measured from outside. On 29 December 2026 I went through the whole home, classified its 55 stories and noted their size, their source and whether they carried audio.

<figure class="chart"><p class="chart-title">The current home, from top to bottom</p><div class="chart-scroll" tabindex="0"><svg class="chart-svg" viewBox="0 0 1000 232" role="img" aria-label="Scale map of the current home, top to bottom laid out from left to right: 16 dots mark stories from La Vanguardia, almost all in the second half, and 8 mark stories with audio or video." style="min-width:680px"><rect x="0.0" y="30" width="16.9" height="54" rx="2" fill="#DA0813"/><rect x="18.4" y="30" width="7.9" height="54" rx="2" fill="#5a6570"/><rect x="27.8" y="30" width="20.6" height="54" rx="2" fill="#8f9aa5"/><rect x="51.2" y="30" width="274.7" height="54" rx="2" fill="#3a4652"/><rect x="334.0" y="30" width="70.4" height="54" rx="2" fill="#2b353f"/><rect x="407.6" y="30" width="34.4" height="54" rx="2" fill="#2b353f"/><rect x="443.5" y="30" width="65.3" height="54" rx="2" fill="#3a4652"/><rect x="510.3" y="30" width="65.3" height="54" rx="2" fill="#3a4652"/><rect x="577.2" y="30" width="36.2" height="54" rx="2" fill="#3a4652"/><rect x="614.9" y="30" width="94.5" height="54" rx="2" fill="#3a4652"/><rect x="710.9" y="30" width="94.5" height="54" rx="2" fill="#3a4652"/><rect x="806.9" y="30" width="94.5" height="54" rx="2" fill="#3a4652"/><rect x="902.9" y="30" width="36.2" height="54" rx="2" fill="#3a4652"/><rect x="940.6" y="30" width="34.4" height="54" rx="2" fill="#3a4652"/><text x="0" y="20" class="ax" text-anchor="start">On air</text><path d="M38 90v8" stroke="#8f9aa5"/><text x="28" y="110" class="ax" text-anchor="start">250 px ad</text><path d="M51.2 26v-5H327.4v5" fill="none" stroke="#8f9aa5"/><text x="189.30150309460655" y="16" class="ax" text-anchor="middle">Main block: 20 stories, one size</text><path d="M614.9 26v-5H902.9v5" fill="none" stroke="#8f9aa5"/><text x="758.8859416445624" y="16" class="ax" text-anchor="middle">Lifestyle</text><line x1="0" x2="1000" y1="160" y2="160" class="grid"/><line x1="0" x2="1000" y1="222" y2="222" class="grid"/><text x="0" y="138" class="val">Stories from La Vanguardia: 16 of 55</text><circle cx="203.1" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="559.8" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="627.8" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="664.3" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="664.3" cy="142" r="4.200" fill="#7fb0ee"/><circle cx="693.5" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="695.7" cy="142" r="4.200" fill="#7fb0ee"/><circle cx="760.3" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="760.3" cy="142" r="4.200" fill="#7fb0ee"/><circle cx="789.5" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="789.5" cy="142" r="4.200" fill="#7fb0ee"/><circle cx="818.2" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="856.3" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="858.5" cy="142" r="4.200" fill="#7fb0ee"/><circle cx="887.7" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="887.7" cy="142" r="4.200" fill="#7fb0ee"/><text x="0" y="192" class="val">Stories with audio or video: 8 of 55</text><circle cx="51.2" cy="214" r="4.200" fill="var(--accent)"/><circle cx="66.4" cy="214" r="4.200" fill="var(--accent)"/><circle cx="530.6" cy="214" r="4.200" fill="var(--accent)"/><circle cx="858.5" cy="214" r="4.200" fill="var(--accent)"/><circle cx="885.5" cy="214" r="4.200" fill="var(--accent)"/><circle cx="912.7" cy="214" r="4.200" fill="var(--accent)"/><circle cx="912.7" cy="204" r="4.200" fill="var(--accent)"/><circle cx="950.4" cy="214" r="4.200" fill="var(--accent)"/></svg></div><figcaption>Each dot is a story, placed at the height where it appears. My own measurement on rac1.cat at 1024 × 768 px, 29 December 2026.</figcaption></figure>

- The home takes up **14.7 screens** on desktop and **29.6** on mobile.
- In the three lifestyle sections, **14 of 18** stories come from La Vanguardia.
- Only **8 of 55** stories carry an audio or video icon, on the website of a radio station.
- On mobile, the live player **disappears** as soon as you scroll down.

### Eleven radio stations and one gap

I compared how eleven stations treat live radio. I visited seven websites and documented four more through published sources. I kept four patterns, and none of the sites I visited has all of them.

| Pattern | Who does it | What I took |
| --- | --- | --- |
| Live radio always visible | COPE, LBC, NPR | A fixed bar, in the same place across the site |
| Moments inside the live show | Audacy | Chapters with a title instead of a bar with no marks |
| Audio next to the headline | NPR, WNYC | Listening without leaving the home |
| Source and format in view | WNYC with Gothamist | Who tells the story, and whether you read it or hear it |

WNYC and Gothamist are the closest reference: a radio station and a digital newspaper from the same group that share a home page, each under its own name.

## Who it is for and what has to be true

Without interviews yet, I worked with proto personas. They are reasoned assumptions that need checking, not research profiles.

<div class="patterns" role="group" aria-label="Three proto personas"><div><p class="pt-h">Marta, 43</p><ul><li>Starts in the car and carries on at the office with headphones.</li><li>Wants to pick up the interview where she left it.</li><li>Going back without knowing what she will find puts her off.</li></ul></div><div><p class="pt-h">Ramon, 61</p><ul><li>Reads on his tablet with the radio on.</li><li>Wants to know what matters and who wrote it.</li><li>Equal headlines and a very long page slow him down.</li></ul></div><div><p class="pt-h">Laia, 24</p><ul><li>Arrives from Google or social media, reads one story and leaves.</li><li>Wants to understand it quickly, by reading or listening.</li><li>Does not notice there is a radio station behind the story.</li></ul></div></div>

### The moment that decides it

<ol class="jd"><li><strong>8.15</strong><span>In the car, Marta hears there is an interview at nine.</span></li><li><strong>8.40</strong><span>She gets to work and opens the website.</span></li><li><strong>9.40</strong><span>She wants the interview. She goes back blind and gives up.</span></li><li class="opt"><strong>10.00</strong><span>She reads about it and cannot tell if it is RAC1 or the newspaper.</span></li><li class="opt"><strong>10.30</strong><span>She wants to send a clip to her sister.</span></li><li class="opt"><strong>Next day</strong><span>She comes back, and the site remembers nothing.</span></li></ol>

At 9.40 the interview exists, and so does the function to go back, yet Marta cannot find it. That is the failure the redesign has to solve first.

### Five hypotheses

- **Live radio has named moments.** I would measure time and success when looking for one interview.
- **The player never disappears.** I would measure pages viewed in sessions with audio playing.
- **The source shows before you enter.** I would measure correct answers in a five second test on who wrote it.
- **The home has three levels.** I would measure the first click and scroll depth.
- **Each listener picks topics and shows.** I would measure repeat visits and completed profiles.

## Two directions, one decision

Before going into detail I compared two bets built from the same pieces.

<div class="compare compare--wide">
  <figure>
    <span class="tag">Direction A: live first</span>
    <img src="/projects/rac1/wireframe-a.webp" alt="Wireframe of direction A: the live show fills the header with the list of its moments and, below, stories on the topic being discussed on air." loading="lazy" />
    <figcaption class="compare-note">The home starts with what is on now.</figcaption>
  </figure>
  <figure>
    <span class="tag">Direction B: a home you can listen to</span>
    <img src="/projects/rac1/wireframe-b.webp" alt="Wireframe of direction B: a red bar with live radio and a news home where each topic has audio from RAC1 and a read from La Vanguardia." loading="lazy" />
    <figcaption class="compare-note">The home starts with the news, and every story can be heard.</figcaption>
  </figure>
</div>

| Option | A: live first | B: a home you can listen to |
| --- | --- | --- |
| Bet | Live listeners stay longer | People who come to read start to listen |
| Who gains most | Marta | Laia and Ramon |
| Work for the newsroom | Naming the moments | Pairing audio and reading on each topic |
| Risk | News starts further down | Live radio loses its lead role |

I chose A. Live radio is what only RAC1 can offer, and the moments fix the worst point in Marta’s journey. I kept two ideas from B: audio right below the headline, and a read from La Vanguardia inside each story.

### Changing my mind

In the first version, the home listed the moments of the show on air. When I reviewed it, I replaced them with the day’s programmes and their length. On the home people decide **what** to listen to. **Where** to start is decided inside the live page.

<div class="compare compare--wide">
  <figure>
    <span class="tag">Wireframe, after the review</span>
    <img src="/projects/rac1/iteration-wireframe.webp" alt="Reviewed wireframe of the home: the live show with a list of the eight blocks in the schedule and their total length." loading="lazy" />
    <figcaption class="compare-note">Today’s programmes replace the moments.</figcaption>
  </figure>
  <figure>
    <span class="tag tag--new">Final design</span>
    <img src="/projects/rac1/iteration-final.webp" alt="Final design of the same area: the name of the show in large type, the list of programmes and an audio wave that runs through the day’s schedule." loading="lazy" />
    <figcaption class="compare-note">The bar becomes a wave that runs through the schedule.</figcaption>
  </figure>
</div>

## The redesign

<figure class="devices"><div class="dev-d"><p class="dev-l">Desktop</p><img src="/projects/rac1/home-desktop.webp" alt="Redesigned home on desktop: live show, a carousel of what is being discussed on air, a main story, two secondary ones, minute by minute and more news, with ad columns on both sides." loading="lazy" /></div><div class="dev-m"><p class="dev-l">Mobile</p><img src="/projects/rac1/home-mobile.webp" alt="The same home on mobile, with the live show, the list of programmes, the carousel and the news in one column." loading="lazy" /></div><figcaption>The same order in both sizes: what is on, what people are talking about and what has happened. On mobile, the player stays fixed at the bottom.</figcaption></figure>

Try it yourself in the [working prototype](https://campecha.com/prototypes/rac1/): the four pages in both sizes, with the player, the moments, the carousels and the profile working. It also marks which show is on air right now, from the real schedule.

### The home: first what is on, then what happened

- **A wave instead of a bar.** It runs through the day’s schedule. The white part has already been on air, and each section leads to its programme.
- **From air to page.** A carousel of twelve cards gathers what is being discussed on air, with the audio clip or the read for each topic.
- **Three levels of news.** One main story, two secondary ones and eighteen small headlines, six at a time. Size says what matters again.
- **Minut a minut, with its own identity.** Only a radio station has this content, so it carries its red header and antenna icon on every page.

### The live page: moments, transcript and voices

<figure class="annotated" aria-label="The live page, with five decisions marked"><div class="ann-img"><div class="ann-box"><img src="/projects/rac1/live.webp" alt="Live page with a debate on rent prices: audio controls, a wave split into seven moments with a time and a title, and the transcript open with the current sentence highlighted." loading="lazy" /><span class="ann-n" style="left:56.7%;top:51.5%">1</span><span class="ann-n" style="left:31.8%;top:37.6%">2</span><span class="ann-n" style="left:31.8%;top:46.2%">3</span><span class="ann-n" style="left:64.5%;top:46.2%">4</span><span class="ann-n" style="left:94%;top:94.5%">5</span></div></div><ol class="ann-list"><li><strong>Named moments</strong> The show is split into sections with a time and a title. Marta reaches the interview of the day in one click.</li><li><strong>Previous and next</strong> They jump from moment to moment. The 15 second buttons stay for fine tuning.</li><li><strong>You always know where you are</strong> The button says whether you are live or can return to live, and the fixed player repeats it.</li><li><strong>Transcript in plain sight</strong> With the subtitles icon, next to the controls and not hidden in a menu.</li><li><strong>The current sentence, marked</strong> The text follows the audio and says who is speaking. It helps people who cannot hear, and people who cannot turn the sound on.</li></ol></figure>

![Section with the day’s panellists: six people with their field and the debate they take part in, and on the right the profile of one of them with two contributions from today.](/projects/rac1/voices.webp "Who is speaking and what they said. Each panellist has a profile with their days on air and their contributions, ready to play. Invented names.")

### A card that answers four questions

<figure class="anatomy"><div class="anatomy-screen"><img src="/projects/rac1/cards.webp" alt="Three story cards: an interview from RAC1, a press review from RAC1 and a feature from La Vanguardia, with source, topic, headline and action." loading="lazy" /><span class="pin" style="left:14.5%;top:56.2%">1</span><span class="pin" style="left:25%;top:56.2%">2</span><span class="pin" style="left:52.6%;top:13.6%">3</span><span class="pin" style="left:58.5%;top:86.9%">4</span></div><ol class="anatomy-legend"><li><strong>Who tells it?</strong> Red for RAC1, blue for La Vanguardia, always with the name in writing.</li><li><strong>What is it about?</strong> One label per topic, with its colour, in the same place across the site.</li><li><strong>Do I save it?</strong> Favourites and more options sit on the image, translucent until you use them.</li><li><strong>Do I hear it or read it?</strong> Audio is a button that fills with red. A read shows its minutes and does not look like a button.</li></ol></figure>

### La Vanguardia, named and in its place

![Blue La Vanguardia block on the home: a lead feature and six headlines with their section and topic, and a button to the newspaper’s website.](/projects/rac1/vanguardia.webp "A block of its own on the home. Features that are spread over three sections today come together, are signed and link to the newspaper.")

![RAC1 story about a snowfall: headline, a player with the forecast clip, text and, halfway down, a recommended read from La Vanguardia in a blue box.](/projects/rac1/story.webp "Inside a story, audio sits right below the headline, and the read from La Vanguardia appears where the reader is already interested. Sample text.")

### A page that changes with each listener

The personal page remembers where each person stopped, the topics they follow and their shows. It also changes with the time of day: in the morning it puts listening first, and at night, reading.

<div class="compare compare--wide">
  <figure>
    <span class="tag">In the morning</span>
    <img src="/projects/rac1/profile-morning.webp" alt="Marta’s personal page in the morning: the first three cards are audio from RAC1." loading="lazy" />
    <figcaption class="compare-note">Audio first, for listening on the move.</figcaption>
  </figure>
  <figure>
    <span class="tag tag--new">At night</span>
    <img src="/projects/rac1/profile-night.webp" alt="The same page at night: the first three cards are reads from La Vanguardia." loading="lazy" />
    <figcaption class="compare-note">Reading first, on the same topics.</figcaption>
  </figure>
</div>

## Decisions and what they cost

**1. Programmes on the home, moments on the live page.** Each page answers one question.

*What I gave up:* Reaching an interview in one click from the home. *What I gained:* A home that also works for people who do not follow that show.

**2. Keep the ad columns.** The side ads stay on every page, and the large format moves below the first block of news.

*What I gave up:* 360 pixels of width on large screens. *What I gained:* The first story no longer has an ad above it, and no format is lost.

**3. La Vanguardia in its own block and inside the story.** It is not mixed into the top of the home.

*What I gave up:* Presence for the newspaper at the top. *What I gained:* Readers always know who wrote it, and RAC1 keeps its own voice.

**4. One colour for the source, another for the topic.** Red and blue are reserved. The seven topics use light tones with dark text.

*What I gave up:* A calmer home, and the rule needs care. *What I gained:* Two questions answered before opening the story.

**5. Only two required fields in the profile.** Name and email. A circle shows how much is missing, without blocking anything.

*What I gave up:* Data for recommendations from day one. *What I gained:* Less friction and less personal information to protect.

## A system behind the screens

Two typographic voices organise the site. **Archivo**, wide and heavy, is the voice of what you hear: programmes, sections and controls. **Source Serif 4** is the voice of what you read. Before reading a word, you know which side you are on.

| Colour | What it means | Contrast |
| --- | --- | --- |
| RAC1 red `#DA0813` | On air, with white text on top | 5.2 to 1 |
| Text red `#B0060F` | Source RAC1 and audio actions | 7.3 to 1 |
| Blue `#1B4F8C` | Source La Vanguardia | 8.3 to 1 |
| Seven topic tones | Housing, weather, mobility, health, sports, people and current affairs | 7.2 to 8.9 to 1 |

![Grid of eighteen flat illustrations grouped by topic: housing in violet, weather in teal, mobility in orange, health in green and sports in lime.](/projects/rac1/illustrations.webp "One illustration language per topic. In production the newsroom’s photos would go here, and the illustration would serve stories that arrive without a picture.")

![Five versions of the fixed player: live, delayed, paused, offline and playing a clip from a story.](/projects/rac1/player-states.webp "The five states of the player. If the connection drops, it saves the point and says so.")

Accessibility is part of the system: a transcript next to the controls, buttons of at least 44 pixels, source and status always in text and never by colour alone, and no animation for people who have turned it off.

## Where I would start

Much of the data already exists. There is no need to create new content, only to label and connect what RAC1 produces every day.

| Phase | What ships | What already exists | What is left to solve |
| --- | --- | --- | --- |
| 1. Source | A label on the home and below the headline | The address of each story already tells the newspaper’s ones apart | Agreeing the label and the link with La Vanguardia |
| 2. Moments | Named sections in the current player, only in El món a RAC1 | “Minut a minut” publishes clips with time and topic | Who names them during the broadcast |
| 3. Home | Three levels and ads in a new place | Stories already have a section | A test with part of the traffic |
| 4. Voices | Transcript and panellist profiles | The clips are already audio files | Quality in Catalan, review and each person’s permission |
| 5. Profile | A personal page on the website | The app already has “El meu RAC1” | One account and clear consent |

I start with the source because it costs little and affects trust. Moments come next because they test the main hypothesis inside the current player, without waiting for the full redesign. The profile comes last even though it is the goal: before each listener can have their own version, every piece of content needs a source, a topic and a moment.

The apps would come later. With what the website teaches, I would review which improvements make sense on iOS and Android, where the context of use is different.

**How I would know it works.** The main metric would be the visits in which something is played. I would add the time it takes to find a section and the clicks to the original, and watch two limits: ad revenue per visit and loading speed. I set no numeric targets, because without RAC1’s baseline they would be made up.

## What I still do not know

- **Whether people would sign up.** The challenge depends on it and I have no data. I would first test whether saving and resuming are reason enough.
- **Whether people look for moments.** Many listeners may be happy to just return to live. A simple task would show it: find the nine o’clock interview on the current site and in the prototype.
- **Whether the newsroom can name them live.** It is new work at the busiest hour. If it is not sustainable, the transcript would have to be the starting point.
- **Whether the day I measured was normal.** The audit covers a single day, between Christmas and New Year’s Eve.

Next time I would talk to five listeners before drawing anything. The proto personas helped me decide quickly, but the first home got wrong exactly what a conversation would have cleared up: what people go there for.

*Sources: EGM, third wave of 2026, [via comunicació21](https://comunicacio21.cat/noticies/rac1-es-mante-per-sobre-del-milio-doients-i-el-mon-a-rac1-bat-el-seu-record/), and Consell de l’Audiovisual de Catalunya, BIAC 34, for audience figures. Schedule from rac1.cat on 29 December 2026. All other figures are my own measurements from that day.*
