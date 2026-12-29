# campecha.com design system

The portfolio of Joan Martí Díez, Principal Product Designer. Readers are hiring managers and design leads at Swiss and European product companies who decide in a few seconds whether to read a case. The site should feel calm, precise and technical: night colours, one cobalt signal, and each case in its own colour. Values live in `src/styles/global.css` and `src/data/accents.ts`; pages use the names, never raw values.

This direction was set from the project itself and the person's choices (dark redesign, December 2026), not from a comparison of other websites.

## Colour

| Token | Value | Role |
| --- | --- | --- |
| `--paper` | `#0c1117` | Page background |
| `--paper-2` | `#131a22` | Raised surfaces: covers, panels, case cards |
| `--ink` | `#f2f3ef` | Text, outline buttons, icons |
| `--muted` | `#8f9aa5` | Secondary text, labels, captions (6.6:1 on paper) |
| `--line` | `#26303a` | Hairlines and borders |
| `--accent` | `#5b7cff` | Links and focus rings outside case pages (5.2:1) |
| `--accent-strong` | `#2f57ff` | Primary button fill, white text on top |
| `--ok` | `#5fd39a` | Availability dot only |
| Footer | `#070a0e` | Footer band |

Case accents (`accentFor(slug)`), used for the cover glow, the client label on the home card, and inside the case page for metrics, index numbers, links and the fold toggle. Text on an accent fill is `#0c1117`.

| Case | Accent |
| --- | --- |
| Smartstamp | `#f2b84b` |
| SUI design system | `#ff5a4f` |
| Crealogix Design Hub | `#9b8cff` |
| Julius Baer onboarding | `#46c8d8` |
| Finora | `#5b7cff` |
| Coches.net exploration hub | `#ff8a3d` |
| AthleteOS | `#2fd6a1` |
| Audi A6 HMI | `#c9d1d9` |
| Instamusic | `#ff6fb1` |
| RAC1 | `#ffb0b5` |

There is no light mode. Screens and documents from projects sit on a light panel (`#eceef1`) so they keep their own colours.

## Typography

One family: Schibsted Grotesk (variable), self hosted. Headings 640 to 700 weight with tight tracking (−0.03em); body 400 at line height 1.6.

| Step | Size | Use |
| --- | --- | --- |
| `--step--1` | 0.875rem | Labels, captions, metadata |
| `--step-0` | 1.0625rem | Body |
| `--step-1` | 1.333rem | Lead paragraphs, quotes |
| `--step-2` | 1.777rem | Card titles, metric values |
| `--step-3` | 2.369rem | Section headings |
| `--step-4` | clamp(2.6rem to 5.4rem) | Page titles |

Reading width `--measure` 66ch. Sentence case everywhere; no all-caps labels.

## Spacing and layout

Content width `--wrap` 1180px, gutter `--gutter` 16 to 40px. Sections are separated by 80 to 160px (`clamp`). Layouts alternate: text and picture swap sides between case cards; not every section is centred.

## Shape and depth

`--radius` 6px for small elements and images, `--radius-lg` 14px for panels and cards, 999px for buttons and pills. No drop shadows on content; depth comes from `--paper-2` surfaces and the accent glow on covers.

## Components

- **Buttons:** primary (cobalt fill), secondary (ink outline), both pill shaped, 44px tall. Hover inverts to ink. Focus: 2px accent outline, 3px offset.
- **Links:** underlined in running text; quiet links in section heads.
- **Case card:** client in accent, year, title, one paragraph, two metrics, a link in accent, and a cover diagram on the other side.
- **Case page:** title, lede, cover, "In short" with the final product shot, facts, impact metrics with their method, an index, process sections folded.
- **Cookie notice:** compact card bottom right, never over the hero text.

## Imagery

Covers are diagrams drawn in SVG that show the idea of each case, not stock pictures. Inside cases: real screens, Figma pages and diagrams, with real data blurred where needed. Recreations say so in a caption. No emoji, no icon sets in cards.

## Content rules

No dashes as punctuation. Swiss spelling (ss). Numbers only with a source and a measuring method; nothing invented. Titles must match the CV.
