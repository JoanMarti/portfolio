---
title: Coches.net exploration hub
headline: From one visit to returning buyers
summary: A personal space that remembers what each buyer was looking at (saved searches, favourites and comparisons) and brings them back to it.
client: Coches.net (Adevinta)
sector: Automotive marketplace
year: "2017 to 2019"
role: "Senior UI/UX Designer, User Growth and Retention"
team: Product owner, engineering squad and analytics
duration: "2 years"
tools: [Adobe Analytics, Figma, Guerrilla testing, A/B testing]
cover: loop
shot:
  src: /projects/coches-net/home-v2-desktop.webp
  alt: "The Coches.net home on desktop with large entry points to each pre-filtered listing."
fold: [2, 3]
featured: true
order: 5
tldr:
  - Car buyers on Coches.net searched, looked at a listing and left. Buying a car takes weeks of comparing, but the platform made people start from zero on every visit.
  - I designed an exploration hub in the main navigation that keeps saved searches, favourites, comparisons and personal recommendations in one place, and validated it with guerrilla tests and a staged A/B test.
  - Unique users grew by 210%, average session time went from 50 to 90 seconds, and leads to dealers rose by 50%.
metrics:
  - value: "+210%"
    label: unique users
    method: A/B test against a control group in Adobe Analytics  # TODO: confirm whether this is section or platform level
  - value: "50s → 90s"
    label: average session time (+80%)
    method: A/B test, Adobe Analytics
  - value: "+50%"
    label: leads generated
    method: Lead events sent to dealers, A/B test
  - value: "+35%"
    label: use of favourites
    method: Event tracking in Adobe Analytics
---

## The problem

Coches.net had plenty of listings and a search engine people used. The problem wasn’t usability, it was **growth**. Buying a car takes many sessions, but every visit started from scratch: search, open a listing, leave. Discovery, comparison and coming back weren’t supported anywhere.

### The home I started from

This was the home when I joined. Before looking at any numbers, I listed what I thought was keeping people from finding a car and from coming back. Each point became a hypothesis to check in the data.

<figure class="annotated" aria-label="Home before the redesign, with five problems marked"><div class="ann-img"><div class="ann-box"><img src="/projects/coches-net/home-before.webp" alt="The previous Coches.net home: a large road photo with a search form for brand, model and maximum price, tabs for used, Km 0 and new cars, a my account link, and a row of suggested cheap cars below." loading="lazy" /><span class="ann-n" style="left:19.9%;top:33.6%">1</span><span class="ann-n" style="left:45.9%;top:25.3%">2</span><span class="ann-n" style="left:51.0%;top:48.6%">3</span><span class="ann-n" style="left:75.5%;top:65.8%">4</span><span class="ann-n" style="left:70.6%;top:5.8%">5</span></div></div><ol class="ann-list"><li><strong>One way in, and it needs a model</strong> The only entry was a search box asking for brand and model. Buyers who did not know the model yet had nowhere to start, which fits the data later: most people only looked at the best known brands.</li><li><strong>Buying intent hidden in small tabs</strong> Used, Km 0 and new cars sat in dark tabs above the form. The kind of car people wanted was the first decision, and it was the easiest to miss.</li><li><strong>A big photo, no content</strong> Half of the first screen was a road. Visitors coming from search engines with a clear intent landed on a generic page and had to start over.</li><li><strong>Suggestions that knew nothing about the visitor</strong> “You may be interested in” showed random cheap cars. Nothing reflected what the person had searched or opened before.</li><li><strong>No memory between visits</strong> Saved searches and favourites were hidden behind the account. Every visit started from zero, even though buying a car takes weeks.</li></ol></figure>

Two hypotheses came out of this. People struggle to find a car because the home asks for a model before it helps them choose. And people do not come back because nothing they did is waiting for them. The first one led to the new home, the second one to the hub.

## Data before design

I started with Adobe Analytics (session duration, feature usage, devices, page flows, favourites and drop-off points) to set a behavioural baseline:

- **65%** of users only looked at the most popular brands.
- **80%** engaged more with personalised content.
- **60%** regularly went back to cars they had saved.
- **85%** wanted to compare cars.

Coches.net was a data driven company: product, marketing and engineering decided with numbers, and design had to earn its place the same way. I worked in Adobe Analytics every week, building my own views of page flows, entry points and device segments to find the patterns worth designing for, and agreeing the success metric with product before any screen existed.

![Adobe Analytics workspace with top pages, visits and unique visitors](/projects/coches-net/adobe-analytics.webp "A typical Adobe Analytics workspace: top pages, visits and unique visitors, segmented by device. Illustrative view with sample data.")

Then I ran interviews, usability tests, surveys and benchmarking to understand why. The pattern was clear. Buyers wanted continuity between sessions. They needed to compare and revisit to feel confident, and they valued platforms that remembered them.

That reframed the challenge:

> Retention wasn’t a search problem. It was a memory problem.

## First step: a home that routes

Before the hub, the home page had to do a better job of getting people to the right place. Most visits arrived from search engines and landed on a generic page that sent everyone to the same search form.

Together with the SEO team I redesigned the first version of the home as a grid of large entry points, one for each way people buy: used cars, new cars, Km 0, extended warranty, motorbikes, vans and road tests. Each tile matched a search intent people already had, so search traffic reached the listings in fewer steps and users went straight into the section that fitted them, instead of starting from an empty search.

It also gave the analytics a clearer signal: which section each visitor chose became the first piece of context the hub could later build on.

![The first version of the new Coches.net home on a laptop, with large entry points by buying intent](/projects/coches-net/home-v1.webp "The first version of the new home: one large entry point per buying intent, designed with SEO so search traffic reached the listings and users went straight into the right section.")

The second version kept the entry points as the core of the navigation: each tile opens a listing that is already filtered, such as used cars, Km 0, nearly new or commercial vehicles, so the visitor lands on results instead of an empty search form. It added a clear way in for people selling their car. On mobile the same entry points sit in a compact grid at the top, before any other content.

<figure class="devices"><div class="dev-d"><p class="dev-l">Desktop</p><img src="/projects/coches-net/home-v2-desktop.webp" alt="Desktop home with entry points to used cars, Km 0, sell your car, best deals, nearly new, road tests, commercial vehicles and everything about Coches.net." loading="lazy" /></div><div class="dev-m"><p class="dev-l">Mobile</p><img src="/projects/coches-net/home-v2-mobile.webp" alt="Mobile home with the same entry points stacked in a compact grid." loading="lazy" /></div><figcaption>Version 2 of the home: navigation by buying intent, with one large entry point to each pre-filtered listing.</figcaption></figure>

## The solution

A new exploration hub, built into the main navigation, that brings together:

- saved searches,
- favourites,
- personal recommendations,
- comparison tools,
- relevant content and profile shortcuts.

Instead of making buyers restart their search on every visit, the platform picks up where they left off. The intended behaviour changed from **search and leave** to **search, explore, compare, return and contact a dealer**.

## Key decisions

**A hub, not another feature.** Favourites and saved searches already existed but were scattered. Bringing them together gave buyers one place to return to, and gave the product a surface for recommendations.

**Modular, inside the existing platform.** The hub had to live inside the existing architecture and UI system, mobile first, without hurting performance or SEO. I designed it as modules that could ship and be measured separately.

**Test small, then scale.** Guerrilla tests with five to eight users per round to validate the flows, then an A/B test designed with the product owner, covering goals, sample size, success metrics and rollout phases. A 5% sample wasn’t enough for statistical confidence, so we increased it gradually until it was.

## Results

- **+210%** unique users
- Average session time from **50 seconds to 1 minute 30** (+80%)
- **+50%** leads to dealers
- **+35%** use of favourites, with more return visits and more interaction with content

## Why it worked

People don’t come back to platforms. They come back to their progress. Storing intent, preferences and comparisons kept buyers’ momentum, and momentum is what turns browsing into a lead.
