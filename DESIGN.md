# NexGen website design system

Read this before changing any page. Design values live in `css/site.css`. Page text lives in `_src/pages.py`. Header, footer and metadata live in `_src/build.py`. Run `_src/build.sh` to rebuild. Do not edit the built `.html` files by hand.

## Direction

Reviewed by the owner on 2 January 2027: a light, quiet version was rejected as too basic. Keep the brand look and the movement. Cut words, not identity.

- The NexGen emblem film opens the home page, large and blended into the navy. Do not remove it, box it or shrink it.
- The owner's line stays as the home headline: "From Concept to Construction, We Deliver Precision at Every Step."
- Services are on the home page, each with its technical definition and its own moving engineering drawing.
- The building model assembles as the page scrolls: structure, drainage, architecture, then all together.
- Dark navy throughout, in three depths. Drawings and models sit on white sheets.
- IBM Plex Sans, with a gold italic phrase in main headings.
- Few project images on the home page. Labels are short: "NexGen commission" or "Director's experience".

## Priorities

1. Technical accuracy, registrations and limits of scope
2. Less content, better understood
3. A clear route to a fee proposal
4. Hierarchy, type, spacing, grid
5. Art direction
6. Motion

Accessibility, security and working links are never traded for any of these.

## Tokens

| Group | Values |
|---|---|
| Navy | `#060e19` page, `#081423` films and header, `#0d1f34` raised, `#14304a` |
| Gold | `#d4a456` actions, `#e8c785` italic accents |
| Steel blue | `#4ba3d9` water, `#8cc9ef` links |
| Sheet | `#ffffff` behind drawings |
| Space | 4, 8, 12, 16, 24, 32, 48, 64, 96 px. Sections 64 to 120 px |
| Type | Display 41 to 76, H1 37 to 64, H2 32 to 54, H3 20 to 24, body 17, small 15, smallest 14 px |
| Shape | 8 px radius on controls, 14 px on cards |
| Motion | 160, 240, 800 ms. Ease-out `cubic-bezier(.16,1,.3,1)` |
| Grid | 12 columns, 1376 px maximum. Layout changes at 640, 704, 832, 960, 992 and 1088 px |

## Content rules

- One purpose and one main action per section.
- Say it once. Detail goes in an accordion, a service page or the capability statement.
- Plain words first, abbreviation second: "on-site detention, OSD".
- NexGen commissions and the Director's previous roles are always labelled separately.
- No project names, addresses, lot numbers, employers or clients, including text inside images. Crop before publishing.
- Say "aims to reply within one business day", "aligned with ISO 19650 principles" and "clash-aware".
- The public contact routes are the form, email and WhatsApp. No personal mobile number.

## Components

Header, button, emblem film, fact row, gold strip, service card, moving drawing, scroll-built model, project card, framed portrait, credentials, difference strip, definition rows, table, accordion, numbered steps, section drawing with checks, filter, statement viewer, form, closing call, footer. Reuse these before adding another.

## Motion

- Every loop runs only while it is on screen, and the "Pause motion" button stops all of them.
- Each moving drawing shows a real engineering action: sway under wind, detention filling, crack mapping, steel jacketing, module assembly, hold points. Do not add decoration that explains nothing.
- Films load after the page, muted, without sound tracks. Phones get a smaller film and still images of the model.
- Everything is static and fully readable under `prefers-reduced-motion` and without JavaScript.
- The original emblem clips end with a misspelt word. Use only the cropped loops in `assets/video/`.

## Do not use

Emoji, small tracked capitals above headings, more than one gold italic phrase per heading, unverified statistics, floating chat buttons, stock photos.

## Accessibility and speed

WCAG 2.2 AA. Text contrast at least 4.5:1, visible focus, 44 px targets for main controls, works at 320 px and without JavaScript. Targets: LCP under 2.5 s, CLS under 0.1, first load under 1 MB on phones and 2 MB on desktop.

## Lessons from testing

- Error messages clear while typing, not when a field loses focus. Clearing on blur moved the Send button under the pointer.
- Check text inside drawings at full size before publishing.

## Enquiry form

`data-endpoint` on the form in `_src/pages.py` decides how it sends. Empty: it opens the visitor's email app with the details filled in. Set to a form service address: it posts directly, and falls back to email or WhatsApp if the service fails.

## Methods applied, 2 January 2027

Read and applied as references. None of their scripts or hooks were run or installed.

| Source | Version | Licence | Used for |
|---|---|---|---|
| pbakaus/impeccable | 4.13.24, a4c4862 | Apache 2.0 | Hierarchy, density, type, craft checks |
| Leonxlnx/taste-skill | 2.6, 033b4aa | MIT | Art direction, plain copy |
| emilkowalski/skills | f5ea3bc | MIT | Motion rules, timing, layout shift |
| anthropics/skills, frontend-design | 719bc4d | See repository | Direction, avoiding template looks |
| jakubkrehel/skills, better-ui | e52d6b0 | MIT | Surfaces, radius, viewport checks |
| vercel-labs/web-interface-guidelines | 434b7f9 | MIT | Forms, focus, states |

Tools: Playwright, axe-core, Lighthouse, three.js 0.188 (MIT), esbuild (MIT), IBM Plex Sans (OFL).
