---
title: Smartstamp
headline: Redesigning art authentication
summary: "I took over Smartstamp’s iOS and Android app with an unfinished information architecture, redefined its structure and flows, and redesigned the experience around four core actions: register, verify, transfer and certify."
client: Smartstamp
sector: Art tech and authentication
year: "2025"
role: "Senior Product Designer"
team: "PM, 2 founders, 2 developers, an art world specialist and the marketing director"
duration: "6 months"
tools: [Figma, User flows, Information architecture, UI library, Design specs, TestFlight]
cover: ia
shot:
  src: /projects/smartstamp/home-v3.webp
  alt: "The Smartstamp home on a phone: register artwork as the main action, quick actions to verify and transfer, and the collection below."
fold: [2, 3, 4, 5, 6, 8, 9]
featured: true
order: 2
discipline: [product, visual]
tldr:
  - Smartstamp creates a unique digital fingerprint of an artwork with AI and computer vision. When I joined, the app’s structure was a sitemap still in progress, with one homepage, six branches, key actions buried several levels deep and many areas marked as work in progress.
  - I redefined the information architecture and every core flow, then took the app through three versions. The first went to TestFlight, the second introduced a lighter home and a central Actions hub, and the third improved visibility, accessibility and navigation.
  - Transferring an artwork went from five levels deep to one tap from the navigation bar, every flow was defined end to end, and engineering received each change as a short, testable spec.
metrics:
  - value: "5 → 1"
    label: levels to reach Transfer artwork
    method: Received sitemap (Home › Spaces › Space › Artwork list › Artwork › Transfer) compared with the Actions tab in the new navigation
  - value: "90%"
    label: "completion of the identity verification journey"
    method: "Registered users who completed the KYC identity check, introduced so that investors and users on the platform are real, certified people"
  - value: "7"
    label: core features in one Actions hub
    method: Register, Verify, Transfer, Resume drafts, Certificate, Exhibition label and Price list
  - value: "4"
    label: user types served by one app
    method: Registered artist, collector, enterprise and visitor
links:
  - label: "Smartstamp ArtID on the App Store"
    href: https://apps.apple.com/us/app/smartstamp-artid/id1670131767
  - label: "Smartstamp ArtID on Google Play"
    href: https://play.google.com/store/apps/details?id=com.smartstamp.app
---

## Context

Certificates of authenticity are usually a signature on paper or a label on the back of a canvas. Both are easy to copy. Smartstamp, a Swiss company, built a patented technology that uses AI and computer vision to create a unique fingerprint of the artwork itself, recorded with blockchain timestamping. Anyone can then check a piece with a smartphone.

The technology worked. The app around it didn’t yet. It had to let four kinds of users (**registered artists, collectors, businesses and visitors**) register an artwork by photographing it correctly, verify any artwork, transfer ownership when a work is sold, and manage a collection.

## What I received

I inherited a sitemap that described the product as one homepage with six branches: profile, notifications, search, spaces, register and verify.

![The information architecture I received: a colour-coded sitemap with one homepage and six branches, deep nesting under Spaces and many sticky notes marked work in progress.](/projects/smartstamp/ia-received.svg "The sitemap I received. Each colour is a branch from the homepage, and the orange notes say “work in progress”.")

It was a useful starting point, but it had three structural problems:

- **Key actions were buried.** Transferring an artwork, one of the product’s three core actions, lived five levels down: Home › Spaces › Space › Artwork list › Artwork › Transfer.
- **The structure followed the system, not the user.** Branches matched backend objects such as spaces, archives and documents rather than what people come to do.
- **Large areas were undefined.** Search, notifications, transfers, support and several profile pages were marked as work in progress or not defined at all.

## Redefining the information architecture

I rebuilt the structure around the jobs people come to do. The result is a four-tab navigation in which every core action is reachable from the first screen.

<div class="ia">
  <section>
    <h3>Before</h3>
    <p class="ia-sub">One homepage and six branches, organised by system objects</p>
    <ul>
      <li><span class="node">Homepage</span>
        <ul>
          <li>User profile
            <ul><li>Upgrade account, Invite a friend, About us, Customer support, Settings, Personal information, Log out</li></ul>
          </li>
          <li>Notifications <span class="wip">(partly defined)</span></li>
          <li>Search bar <span class="wip">(not defined)</span></li>
          <li>Spaces
            <ul>
              <li>Single space
                <ul>
                  <li>Artwork list
                    <ul>
                      <li>Artwork details</li>
                      <li>Smart archive › certificates and documents</li>
                      <li><span class="deep">Transfer artwork</span> <span class="wip">(work in progress)</span></li>
                    </ul>
                  </li>
                </ul>
              </li>
            </ul>
          </li>
          <li>Register new art</li>
          <li>Verify</li>
        </ul>
      </li>
    </ul>
  </section>
  <section>
    <h3>After</h3>
    <p class="ia-sub">Four tabs in version 3, organised by what people come to do</p>
    <ul>
      <li><span class="node">Home</span>
        <ul><li>Register artwork button, identity verification, quick actions (Verify, Transfer, More options), Artworks and Transferred</li></ul>
      </li>
      <li><span class="node">Actions</span>
        <ul>
          <li>Register artwork</li>
          <li>Verify artwork</li>
          <li><span class="key">Transfer artwork</span></li>
          <li>Resume drafts</li>
          <li>Generate certificate <span class="premium">Premium</span></li>
          <li>Exhibition label <span class="premium">Premium</span></li>
          <li>Price list <span class="premium">Premium</span></li>
        </ul>
      </li>
      <li><span class="node">Feedback</span>
        <ul><li>A direct channel from users to the team</li></ul>
      </li>
      <li><span class="node">Profile</span>
        <ul><li>Personal information, security, preferences (language, currency and units), plan and payments, support, invite a friend</li></ul>
      </li>
    </ul>
  </section>
</div>

Three principles guided the new structure:

- **Actions before objects.** Register, verify and transfer are what people come to do, so they sit at the top level. Spaces and records support them from the home screen.
- **One place that can grow.** The Actions hub gives every feature the same card and the same step by step pattern. New premium features such as certificates, exhibition labels and price lists slot in without changing the navigation.
- **Shortcuts outside the app.** Register, verify and transfer are also available as home screen quick actions on iPhone and iPad.

## From gaps to defined flows

With the structure settled, I mapped every flow end to end. The first version deliberately exposed what was missing, with undefined areas in blue and questions for marketing in pink.

![First version of the Smartstamp user flow. Blue blocks mark parts of the product that were not yet defined, and a pink block marks onboarding content that needed clarification with marketing.](/projects/smartstamp/userflow-v1.svg "Flow v1.0: undefined areas in blue and open questions with marketing in pink, so the gaps were visible to everyone.")

That map became the agenda for decisions with the founders, marketing and engineering. In version 1.2 every branch had an answer.

![Version 1.2 of the user flow with onboarding for collectors, all branches defined and fingerprint sequences of three, six, seven and nine captures.](/projects/smartstamp/userflow-v2.svg "Flow v1.2: onboarding written for collectors, user types and payment defined, and a choice of 3, 6, 7 or 9 fingerprint captures.")

The main changes between the two versions:

- **Onboarding written for collectors**, with four messages about protecting a collection, recording every change of hands and keeping provenance.
- **User types defined** (Art Intro, Art Lover, Art Pro and Enterprise), with plan selection and payment through Apple Pay or Google Pay.
- **Registration made explicit:** overview photo, detail photo, then a choice of how many fingerprints to capture (three by default, with options for six, seven or nine), a read-only summary, and a loading step that tells the user their data is being encrypted.
- **Exit points designed.** Leaving registration halfway returns to the dashboard with a warning that the process is incomplete, and the draft can be resumed later.

## Redesigning the interface

### Version 1

The first interface was dark, with the orange brand colour in the header and a home screen organised as a grid of spaces. It shipped to TestFlight in September 2025.

<div class="compare">
  <figure>
    <span class="tag">Version 1 design</span>
    <img src="/projects/smartstamp/home-v1-dark.webp" alt="Version 1 home screen in a dark theme: orange header with greeting and search, a toggle between Spaces and Transferred artwork, and a grid of eight spaces." />
    <p class="compare-note">Home as a grid of spaces. Transfers sit behind a toggle.</p>
  </figure>
  <figure>
    <span class="tag">Version 1 in TestFlight</span>
    <img src="/projects/smartstamp/home-v1-build.webp" alt="Screenshot of the first build running in TestFlight in September 2025: Smartstamp logo, a Spaces and Transferred Artworks toggle, one test space and a Register artwork button." />
    <p class="compare-note">The first build in TestFlight. Testing it showed how empty the home felt for new users.</p>
  </figure>
  <figure>
    <span class="tag">Version 2 redesign</span>
    <img src="/projects/smartstamp/home-v2.webp" alt="Version 2 home screen in a light theme: greeting, a premium banner, and horizontal sections for spaces, latest artwork records, QR records, verifications and transfers, with a Register artwork button." />
    <p class="compare-note">A light home made of sections for spaces, records, verifications and transfers, each one tap away from its full list.</p>
  </figure>
  <figure>
    <span class="tag tag--new">Version 3, latest</span>
    <img src="/projects/smartstamp/home-v3.webp" alt="Version 3 home screen on a phone: Smartstamp logo and search, a Register Artwork button at the top, a banner asking Pro users to verify their identity, quick actions for Verify Artwork, Transfer Artwork and More Options, an Artworks section, and a navigation bar with Home, Actions, Feedback and Profile." />
    <p class="compare-note">The latest version: the main action first, quick actions within reach and a clearer navigation.</p>
  </figure>
</div>
<!-- TODO: confirm which parts of version 1 you received and which you designed. -->

### Version 2

Version 2 kept the structure and changed how it feels and how it scales:

- **A home that shows activity.** Instead of a grid of folders, the home shows what is happening across the collection (latest records, verifications and transfers) with a persistent Register artwork button.
- **A lighter visual language.** A light theme with warmer neutrals lets the artworks carry the colour. Icons, labels and spacing in the bottom navigation were simplified so it competes less with the content.
- **The Actions hub.** Every core feature sits in one list, each with a short description, a usage counter (for example, two pending transfers or five certificates) and a premium badge where relevant. Each feature then follows the same structure: the steps explained up front and one primary button at the bottom.

![The Actions page specification next to eight screens: the Actions hub and the Register, Verify, Transfer, Resume drafts, Generate certificate, Exhibition label and Price list flows.](/projects/smartstamp/actions-hub.webp "The Actions hub and the seven flows it opens. All of them follow the same structure: steps first, one primary action at the bottom.")

![Specification for the visual redesign of the bottom navigation, with the Home, Verify and Profile screens using the new navigation bar.](/projects/smartstamp/nav-redesign.webp "Bottom navigation redesign: lighter icons, clearer labels and more room for content.")

![Smartstamp app icon on an iPad home screen with quick actions for Register artwork, Verify artwork and Transfer artwork.](/projects/smartstamp/ipad-quick-actions.webp "Home screen quick actions on iPad. The three core actions are available before the app opens.")

### Version 3

The latest version, shown on the right in the comparison above, refined version 2 in three areas:

- **Visibility.** Register artwork moved to the top of the home screen as the main action. A banner tells Pro users when their identity still needs to be verified, with a direct link to finish it. Verify and Transfer sit right below as quick actions, so the three core actions are visible without scrolling.
- **Accessibility.** Larger touch targets for quick actions, a text label under every icon, and an active tab marked by colour, an indicator line and its label rather than by colour alone. Warnings combine an icon, a title and a sentence of explanation, so they don’t rely on colour either.
- **Information architecture.** The navigation became Home, Actions, Feedback and Profile. Verify moved from its own tab into the home quick actions, where people look for it first, and a Feedback tab gives users a direct channel to the team. The home now groups content into Artworks and Transferred, each with a See all link.

## One flow in depth: adding a provenance document

Provenance is what gives a certified artwork its value, and a document that is added badly is a document that gets lost. In the latest version I designed several flows for adding documents and additional information to an artwork. This one, adding an ownership document by scanning it, shows how a use case becomes screens.

<dl class="usecase"><dt>User</dt><dd>Registered user: artist, collector or enterprise</dd><dt>Goal</dt><dd>Upload an ownership document for a specific artwork, to keep its provenance record complete</dd><dt>Platform</dt><dd>iOS and Android</dd><dt>Entry point</dt><dd>Artwork details, Documents tab, Add document</dd><dt>Outcome</dt><dd>The document is classified, attached to the artwork and easy to find for provenance tracking later</dd></dl>

### 1. Find the place for it

<ol class="flow-steps" style="--start:0"><li><img src="/projects/smartstamp/doc-flow/01-artwork.webp" alt="Artwork details with the Artwork and Documents tabs and quick actions" loading="lazy" /><p><strong>Artwork details.</strong> Documents get their own tab next to the artwork data, one tap away.</p></li><li><img src="/projects/smartstamp/doc-flow/02-documents-empty.webp" alt="Empty Documents tab explaining why documents matter, with an Add document button" loading="lazy" /><p><strong>An empty state that teaches.</strong> It explains why documents matter and offers a single primary action.</p></li></ol>

### 2. Classify and describe

<ol class="flow-steps" style="--start:2"><li><img src="/projects/smartstamp/doc-flow/04-title.webp" alt="Add document form with the title prefilled with the owner name" loading="lazy" /><p><strong>Sensible defaults.</strong> The title starts with the owner’s name, editable if needed.</p></li><li><img src="/projects/smartstamp/doc-flow/05-type.webp" alt="Document type grid with Ownership selected" loading="lazy" /><p><strong>Type before file.</strong> Eight types with icon and label. The selected one is filled, so it never relies on colour alone.</p></li><li><img src="/projects/smartstamp/doc-flow/06-description.webp" alt="Form with an optional description filled in" loading="lazy" /><p><strong>Optional context.</strong> A description with a character counter, never blocking.</p></li></ol>

### 3. Attach it the way that fits

<ol class="flow-steps" style="--start:5"><li><img src="/projects/smartstamp/doc-flow/07-attach-options.webp" alt="Upload options: scan document, take photo, choose image or attach file" loading="lazy" /><p><strong>Four ways in.</strong> Scan is the recommended first option, with photo, image and file as alternatives.</p></li><li><img src="/projects/smartstamp/doc-flow/08-scan.webp" alt="In-app scanner framing a certificate with a guide message" loading="lazy" /><p><strong>Guided scanning.</strong> The camera frames the page, with colour and automatic modes.</p></li><li><img src="/projects/smartstamp/doc-flow/09-scan-capture.webp" alt="Scanner with the document detected and a save button" loading="lazy" /><p><strong>Capture and confirm.</strong> The user checks the result before it is attached, or retakes it.</p></li></ol>

### 4. Review and save

<ol class="flow-steps" style="--start:8"><li><img src="/projects/smartstamp/doc-flow/10-attached.webp" alt="Form with the document attached and the option to remove it" loading="lazy" /><p><strong>Everything in one view.</strong> Title, type, description and file together, with a clear way to remove the file before saving.</p></li></ol>

The decisions behind it:

- **Classify at the source.** Asking for the type before the file means every document is filed correctly from the start, so the provenance record can later be filtered and grouped by type instead of being a pile of attachments.
- **Scan instead of photograph.** An in-app scanner with framing guides gives straight, legible documents that stay readable as evidence years later.
- **Keep the effort low.** A prefilled title, an optional description and one primary action per screen keep a task that people tend to postpone short enough to finish.
- **Accessible selection.** Every type tile combines an icon and a label, and the selected state changes fill and icon colour, not only the border.

## Decisions and trade-offs

**1. Actions before objects.** Navigation is organised around register, verify and transfer, not around the database.

*Trade off:* Spaces are no longer the way in; they support the actions from the home screen. *Gain:* Transferring an artwork went from five levels to one tap.

**2. Make the gaps visible before drawing screens.** The first flow showed what was undefined in blue and the open questions in pink.

*Trade off:* The first deliverable had no polished interface. *Gain:* An agenda for decisions with the founders, marketing and engineering, and every branch answered by version 1.2.

**3. At least three fingerprints, more as an option.** Each fingerprint feeds the artwork’s digital ID and its blockchain certificate, the base of a digital portfolio for transport, sale and identification.

*Trade off:* Registering takes longer than a single photo. *Gain:* An ID secure enough to certify the work, with three, six, seven or nine captures depending on the piece.

**4. Verify every user with KYC.** Investors and everyone registering on the platform had to be real, certified people, and the funnel had to stay easy so registrations reached the end.

*Trade off:* One more step in onboarding. *Gain:* Certified users, and 90% of them completed the identity verification journey.

## A system behind the screens

I organised the work so it could grow with the product: one Figma file per feature (Home, Register, Verify, Transfer, Space, Search, Profile, Event log, Archive, emails and in-app promotions), all built on a shared UI library with documented components. Every file follows the same three rules.

### One cover, one label

I normalised the covers so every file looks the same in the workspace: brand colour, logo and a label with what the file contains, plus a version chip. Nobody has to open a file to know what is inside, and the version shows which one is current.

![The Smartstamp Figma workspace: more than 20 files with identical covers, each labelled with its content, such as Home, UI Library, Userflow, Verify Artwork, Register Artwork and Archive, and a version chip.](/projects/smartstamp/figma-files.webp "Same cover everywhere. Only the label changes: Home, UI Library, Verify Artwork, Archive.")

### The same pages in every file

Inside, every file has the same page structure, separated into groups, so anyone on the team can find their way around a file they have never opened.

<div class="pages" role="group" aria-label="Page structure of a feature file">
  <div class="pg"><ul><li>Cover</li><li>Changelog</li></ul><p><strong>Context.</strong> The cover and a changelog of what changed, when and why.</p></div>
  <div class="pg"><ul><li><span>Dashboard</span><span>Home</span><span>Iteration 1</span></li><li><span>Dashboard</span><span>Home</span><span>Iteration 2</span></li><li><span>Home</span><span>Home</span><span>Iteration 1</span></li></ul><p><strong>Work in progress.</strong> One page per iteration, named by area, screen and iteration number. Earlier iterations stay next to the current one, so the evolution is easy to follow.</p></div>
  <div class="pg"><ul><li><span>Home</span><span>Tablet</span></li></ul><p><strong>Devices.</strong> Adaptations to other screen sizes, kept apart from the phone work.</p></div>
  <div class="pg"><ul><li>Archive</li></ul><p><strong>Archive.</strong> Discarded explorations. Out of the way but never deleted, so every decision can be traced back.</p></div>
</div>

### Every flow starts with a spec

Each flow is a frame with the same parts: a spec on the left and the screens in order on the right. The spec answers why before the screens show what.

<dl class="spec-fields"><div><dt>Who and where</dt><dd>User type, platform and entry point</dd></div><div><dt>Why</dt><dd>User case and expected outcome</dd></div><div><dt>What happens</dt><dd>Trigger logic and primary action</dd></div><div><dt>How it looks</dt><dd>Design reference: the patterns and components the flow relies on</dd></div></dl>

![Spec for the artwork transfer flow from the home screen quick actions: a table with title, user case, user type, platform, entry point, trigger logic, primary action, expected outcome and design reference, next to the home screen and the Choose artwork screen.](/projects/smartstamp/flow-spec-transfer.webp "Example: transferring an artwork from the quick actions on the home screen. Spec first, then the screens in order.")

### One library underneath

Every file links to one UI library. It starts with a few base components, and the patterns on screen are built from them, so a change to a button reaches every quick action, card and form that uses it.

<figure class="ss-lib" aria-label="Smartstamp button states and components, redrawn">
  <div class="ss-panel">
    <p class="ss-t">Button hierarchy</p>
    <div class="ss-grid"><div class="ss-row ss-head"><span></span><span>Default</span><span>Hover</span><span>Press</span></div><div class="ss-row"><span class="ss-k">Primary</span><span class="ss-b ss-pri ss-d" aria-hidden="true">Continue</span><span class="ss-b ss-pri ss-h" aria-hidden="true">Continue</span><span class="ss-b ss-pri ss-p" aria-hidden="true">Continue</span></div><div class="ss-row"><span class="ss-k">Secondary</span><span class="ss-b ss-sec ss-d" aria-hidden="true">Continue</span><span class="ss-b ss-sec ss-h" aria-hidden="true">Continue</span><span class="ss-b ss-sec ss-p" aria-hidden="true">Continue</span></div><div class="ss-row"><span class="ss-k">Tertiary</span><span class="ss-b ss-ter ss-d" aria-hidden="true">Continue</span><span class="ss-b ss-ter ss-h" aria-hidden="true">Continue</span><span class="ss-b ss-ter ss-p" aria-hidden="true">Continue</span></div></div>
  </div>
  <ul class="ss-rules"><li><strong>One primary action per screen</strong>The filled button marks the most important step, so the next move is never in doubt.</li><li><strong>Tap targets of 44 to 48 px</strong>The iOS and Android minimums, kept on every button and icon.</li><li><strong>Feedback on every tap</strong>Hover, press and disabled states respond at once.</li></ul>
  <div class="ss-panel ss-parts">
    <p class="ss-t">Built from the same pieces</p>
    <div class="ss-cols">
      <div><p class="ss-s">Quick actions</p><div class="ss-qa"><span><i><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z"/><path d="M9 12l2 2 4-4"/></svg></i>Verify Artwork</span><span><i><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4" width="16" height="16" rx="3"/><path d="M12 8v8M8 12h8"/></svg></i>New Space</span><span><i><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="7" y="4" width="13" height="13" rx="2"/><path d="M4 8v11h11"/><path d="M11 11h5m-2-2 2 2-2 2"/></svg></i>Transfer Artwork</span><span><i><svg viewBox="0 0 24 24" aria-hidden="true"><g class="fill"><circle cx="6" cy="6" r="1.6"/><circle cx="12" cy="6" r="1.6"/><circle cx="18" cy="6" r="1.6"/><circle cx="6" cy="12" r="1.6"/><circle cx="12" cy="12" r="1.6"/><circle cx="18" cy="12" r="1.6"/><circle cx="6" cy="18" r="1.6"/><circle cx="12" cy="18" r="1.6"/><circle cx="18" cy="18" r="1.6"/></g></svg></i>More Options</span></div></div>
      <div><p class="ss-s">Spaces</p><div class="ss-sp"><span class="ss-new"><i><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4" width="16" height="16" rx="3"/><path d="M12 8v8M8 12h8"/></svg></i>New space</span><span class="ss-ph"></span><span class="ss-ph"></span></div></div>
      <div><p class="ss-s">Verify options</p><div class="ss-vo"><span><i><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 8h3l2-2h6l2 2h3v11H4z"/><circle cx="12" cy="13" r="3.5"/></svg></i><b>Scan QR code</b><small>Point your camera at the Smartstamp QR on a certificate, label or price list</small></span><span><i><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="3" width="14" height="18" rx="2"/><circle cx="12" cy="10" r="2.5"/><path d="M8.5 16.5c1-2 6-2 7 0"/></svg></i><b>Enter Smartstamp ID</b><small>Type the Smartstamp ID manually</small></span></div></div>
    </div>
  </div>
</figure>

**Documented the same way.** Every component page answers the same questions, so designers and developers use it without asking. The button page, for example:

<dl class="spec-fields ss-docs"><div><dt>Purpose</dt><dd>Buttons trigger actions or lead to the next step in a flow.</dd></div><div><dt>Behaviour</dt><dd>One action per tap, with immediate state feedback.</dd></div><div><dt>Variants</dt><dd>Primary, secondary and tertiary, each with a role in the hierarchy.</dd></div><div><dt>States and actions</dt><dd>Default, hover, press and disabled, plus the actions in each header.</dd></div><div><dt>Interaction and usability</dt><dd>Tap targets, fixed headers and a back arrow that always returns one level.</dd></div><div><dt>Visual hierarchy and notes</dt><dd>Alignment, icon style and how the component behaves in modals.</dd></div></dl>

![Documentation page for the button component: behaviour, variants, header actions, interaction and usability rules, visual hierarchy and behaviour notes.](/projects/smartstamp/ui-button-docs.webp "The button page in the library, with every section filled in.")

## Working with engineering after launch

Once the app was in testing, I delivered improvements as short specs engineering could ship in the next version, using the same template as the flows: the problem, which users and platforms it affects, the entry point, what triggers it and the expected outcome.

![A design spec for reducing the bottom navigation height from 83 to 56 pixels, next to the updated Smartstamp home screen.](/projects/smartstamp/spec-bottom-nav.webp "Example spec: reducing the bottom navigation from 83 px to 56 px, in line with Material Design and Apple’s guidelines.")

One example: the bottom navigation took 83 pixels of height, which crowded artwork previews on smaller phones. Reducing it to 56 pixels gave every screen about 27 pixels back for content and brought the Register artwork button closer to the thumb.

## What I learned

- When you inherit a product, the first deliverable is a shared picture of what is missing. Making gaps visible speeds up decisions more than polished screens do.
- Organise navigation around what people come to do, not around the objects in the database. It also makes the product easier to extend.
- A first build in real hands, even in TestFlight, is the fastest way to see what the design got wrong. Version 2 came from using version 1.

## Try the app

Smartstamp ArtID is live on iOS and Android. Download it to register or verify an artwork yourself.

<p class="store-links" aria-label="Download links"><a class="btn btn--primary" href="https://apps.apple.com/us/app/smartstamp-artid/id1670131767" rel="noopener" target="_blank">Download on the App Store</a><a class="btn" href="https://play.google.com/store/apps/details?id=com.smartstamp.app" rel="noopener" target="_blank">Get it on Google Play</a></p>
