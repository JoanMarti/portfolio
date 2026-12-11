---
title: Strata Terminal
headline: "A trading terminal that stops expensive mistakes"
summary: "A concept for a pro crypto trading terminal for Switzerland: a dense, real-time workspace where every order says in words what will happen, and checks for the costly mistakes before they reach the market."
client: Strata (own concept)
sector: "Crypto trading, capital markets"
year: "2026"
role: "Product designer and prototype builder"
team: "Solo concept, designed and built with Claude Code"
duration: "December 2026"
tools: [Figma, HTML, CSS, JavaScript, Claude Code]
cover: terminal
shot:
  src: /projects/strata/strata-overview.webp
  alt: "The Strata terminal on desktop: price chart with an open order line, order book with depth bars, and the order ticket with a plain sentence of what the order will do."
  note: "Concept prototype with simulated market data. Strata is a fictional exchange."
fold: [3, 6, 7, 8, 9]
featured: true
order: 5.5
kind: side-project
discipline: [product, visual]
tldr:
  - "Pro trading screens are built for speed, and the costly mistakes are built in too: an extra zero in the amount, a limit price that crosses the spread and trades at once, a direction shown only in red and green."
  - "I designed a terminal concept for BTC/CHF where safety sits inside the order ticket instead of in a dialog: plain language, graded checks with one-click fixes, and a component system for dense, real-time data."
  - "A working prototype with seven pre-trade checks, two densities and a colour-blind safe palette, plus a test plan with the measures I would use to prove it. It has not been tested with traders yet."
metrics:
  - value: "7"
    label: "pre-trade checks inside the ticket"
    method: "Counted in the prototype: balance, distance from the market, crossing the spread, post only conflicts, book depth, order size and cash reserve"
  - value: "0"
    label: "confirmation dialogs on the way to an order"
    method: "Warnings appear in the ticket as you type; only a price 10% or more from the market needs one extra tick"
  - value: "2 × 2"
    label: "densities and colour palettes"
    method: "Compact and comfortable rows; green and red or blue and orange, always with arrows and signs"
links:
  - label: "Open the prototype"
    href: https://campecha.com/prototypes/strata/
---

## At a glance

<dl class="glance">
<div><dt>Product</dt><dd>A concept for a pro spot trading terminal on a fictional Swiss exchange, BTC/CHF, with a coded prototype on simulated data. Not yet tested with traders.</dd></div>
<div><dt>Who it is for</dt><dd>Active traders who place several orders a day and know the vocabulary: limit, spread, maker and taker.</dd></div>
<div><dt>My role</dt><dd>Problem framing, research, interaction and visual design, the component system and a working prototype.</dd></div>
</dl>

## The problem

On a trading screen the fastest path is also the most dangerous one. A fat-finger error is an order placed far larger than intended, for the wrong instrument or at the wrong price, and it can cost a firm millions in seconds. Exchanges and brokers already protect against it at the back end: Cboe, for example, rejects limit orders priced too aggressively through the best bid and offer, with percentage and amount limits the customer sets.

The interface rarely carries that protection to the person typing. Three patterns keep coming back in pro terminals:

- **Mechanics that stay invisible.** A limit buy placed above the current price, without post only, crosses the spread and executes at once as a market order, at the taker fee. The rule is documented in help centres; the ticket does not say it while you type.
- **Safety bolted on after the fact.** Useful protections exist, such as blocking a second click for a few seconds or resetting the amount after an order, but they often live in settings that are off by default.
- **Direction told by colour alone.** Red and green carry buy and sell, up and down, and profit and loss. Among people of Northern European ancestry, about one in twelve men has a red and green colour vision deficiency, and they read the same screen.

## Design principles

1. **Speed stays the default.** No dialog between a trader and a normal order. Protection appears only when the order is unusual.
2. **Say what will happen, in words.** Every order is restated as a sentence before it is placed: "Buy 0.15 BTC at up to 60,125 CHF. It waits in the book until matched."
3. **Grade the risk.** Information, warning and stop look different and ask for different effort. Only a stop blocks the button.
4. **Fix, not just flag.** Each warning offers the fix next to it: make it post only, use the maximum, move the price.
5. **Never colour alone.** Every direction carries an arrow and a sign, and the palette can switch to blue and orange.

## Decisions and trade-offs

**1. Checks inside the ticket, not a confirmation dialog.**
*Trade off:* The ticket grows taller when something is wrong, and the layout moves. *Gain:* The trader sees the problem while still typing, at the place where it can be fixed, and a normal order needs zero extra clicks.

**2. A hard stop only at 10% from the market.**
*Trade off:* An order between 3% and 10% away can still go through with only a warning. *Gain:* Warnings stay rare enough to be read. Between 3% and 10% the ticket explains the cost in francs; from 10% the trader ticks "I understand" before the button unlocks.

**3. Clicking the order book fills the price, it never places an order.**
*Trade off:* One more step than the one-click ladders some desks prefer. *Gain:* The book stays safe to explore. The trader's own orders are marked in the book and drawn on the chart, so they are never lost among other levels.

**4. One component system with two densities.**
*Trade off:* Every component is designed and tested twice, at 22 and 28 pixel rows. *Gain:* The same terminal works for a trader with four screens and for someone on a laptop who needs larger targets, without a separate product.

## The order ticket

<div class="compare">
  <figure>
    <img src="/projects/strata/strata-risk.webp" alt="The order ticket with a limit buy 12% above the best ask: a red stop check, a yellow warning that the order crosses the spread, and an acknowledgement box before the button." loading="lazy" decoding="async" />
    <figcaption class="compare-note">A price 12% above the market. The ticket says what it would cost in francs and asks for an explicit acknowledgement.</figcaption>
  </figure>
  <figure>
    <img src="/projects/strata/strata-cross.webp" alt="The order ticket with a limit buy just above the best ask: a yellow warning that it fills immediately at the taker fee, with a button to make it post only." loading="lazy" decoding="async" />
    <figcaption class="compare-note">A limit price that crosses the spread. One click turns it into post only, so it waits in the book at the maker fee.</figcaption>
  </figure>
</div>

The ticket keeps the standard order: side, type, price, amount, options. Three things are added below the fields.

- **A sentence.** The order in plain words, with the total and the estimated fee. Maker and taker fees change with the situation, so the sentence says which one applies.
- **Checks.** Balance, distance from the best price, crossing the spread, post only conflicts, depth of the book for market orders, unusual size and an optional cash reserve. Each check is a single line with a fix when there is one.
- **After the click.** The button locks for 1.5 seconds and the amount resets, so the same order cannot be sent twice by accident. A toast confirms the order with a cancel action next to it.

## The book and the chart

The order book shows depth as bars behind each level, groups prices from 1 to 50 francs, and states the spread in francs and percent. Clicking a level fills the limit price and moves focus to the amount, the next thing to decide. Open orders appear as a dot in the book and as a labelled dashed line on the chart.

## A system for dense data

![The terminal in comfortable density with the blue and orange palette and an open buy order on the chart.](/projects/strata/strata-safe.webp "The same terminal in comfortable density and the colour-blind safe palette. Direction is still readable from arrows and signs.")

- **Tabular numbers** in every price and amount, so columns align and changes do not shift the layout.
- **Direction tokens** for up and down, with backgrounds for depth bars. Swapping the palette changes four tokens, not every component.
- **Row tokens** at 22 and 28 pixels drive the book, tables and paddings together.
- **Status tokens** for information, warning and stop, separate from direction, so a warning is never confused with a sell.

## On a phone

<div class="compare">
  <figure>
    <img src="/projects/strata/strata-mobile.webp" alt="The terminal on a phone: tabs for chart, trade and orders, with the order ticket first." loading="lazy" decoding="async" />
    <figcaption class="compare-note">On a phone the ticket comes first, then the book. The chart moves to its own tab, because on a small screen it is context, not the task.</figcaption>
  </figure>
</div>

## How I would test it

The concept has not been tested with traders. This is the plan I would run before calling it a result:

- **Moderated sessions** with six to eight active crypto traders, each placing a set of orders that includes a planted extra zero and a limit price across the spread.
- **What to measure:** errors that reach the market, time to place a normal order compared with a baseline terminal, and how often each warning is overridden.
- **In production:** orders cancelled within ten seconds of placement, as a signal of mistakes, and the override rate per check, to remove checks that only add noise.

## What I learned

The hardest part was not the warnings but their volume. A terminal that warns about everything teaches traders to ignore it, so most of the work went into deciding what stays silent. Writing the order as a sentence also turned out to be a design tool: when the sentence was awkward, the order logic behind it usually was too.
