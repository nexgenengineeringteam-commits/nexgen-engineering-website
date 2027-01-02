# NexGen website design system

Read this before changing any page. Design values live in `css/site.css`. Page text lives in `_src/pages.py`. Header, footer and metadata live in `_src/build.py`. Run `_src/build.sh` to rebuild. Do not edit the built `.html` files by hand.

## Direction

One idea carries the site: structure and drainage, engineered together, shown as one coordinated model. The home page model is the only showpiece. Everything around it stays quiet.

- Real models and drawings are the imagery. No stock photos, no icon sets, no emoji.
- Navy for the opening, the coordination drawing and the close. White and pale blue-grey for reading.
- Gold marks the main action and structure. Steel blue marks water and links. Neither is decoration.
- Vazirmatn throughout, matching Capability Statement REV E.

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
| Navy | `#06101b` `#0a1828` (brand) `#0e2238` `#14304a` |
| Gold | `#d4a456` on navy, `#7d5817` on light |
| Steel blue | `#4ba3d9` on navy, `#175f90` on light |
| Ground | `#f2f5f9`, `#ffffff` |
| Space | 4, 8, 12, 16, 24, 32, 48, 64, 96 px. Sections 64 to 120 px |
| Type | Display 40 to 74, H1 36 to 60, H2 28 to 44, H3 20 to 24, body 17, small 15, smallest 14 px |
| Shape | 4 px radius on controls, square images |
| Motion | 160, 240, 640 ms. Ease-out `cubic-bezier(.23,1,.32,1)` |
| Grid | 12 columns, 1344 px maximum. Layout changes at 640, 704, 832, 960, 992 and 1088 px |

## Content rules

- One purpose and one main action per section.
- Say it once. Detail goes in an accordion, a service page or the capability statement.
- Plain words first, abbreviation second: "on-site detention, OSD".
- NexGen commissions and the Director's previous roles are always labelled separately.
- No project names, addresses, lot numbers, employers or clients, including text inside images. Crop before publishing.
- Say "aims to reply within one business day", "aligned with ISO 19650 principles" and "clash-aware".
- The public contact routes are the form, email and WhatsApp. No personal mobile number.

## Components

Header, button, text link, client-need list, commission card, plate (image and caption), definition rows, table, accordion, numbered steps, filter, statement viewer, form, closing call, footer. Reuse these before adding another.

## Motion

- The model assembles once on load. Model views wipe in once. Controls answer a click or a hover.
- No parallax, no scroll hijacking, no fade-up on every section.
- Everything is static under `prefers-reduced-motion`. Phones use still images, not 3D.

## Do not use

Small labels above headings, tracked capitals, monospace labels, 01/02/03 on things that are not a sequence, one coloured or italic word in a heading, gradient text, glow, glass, icon-and-text card grids, big-number statistics, arrows after every link, floating chat buttons.

## Accessibility and speed

WCAG 2.2 AA. Text contrast at least 4.5:1, visible focus, 44 px targets for main controls, works at 320 px and without JavaScript. Targets: LCP under 2.5 s, CLS under 0.1, first load under 1 MB.

## Lessons from testing

- Error messages clear while typing, not when a field loses focus. Clearing on blur moved the Send button under the pointer.
- A clipped image does not preload. `site.js` switches it to eager loading shortly before it is seen.
- Between 992 and 1280 px the hero text needs a narrower measure or it meets the model.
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

Tools: Playwright, axe-core, Lighthouse, three.js 0.188 (MIT), esbuild (MIT), Vazirmatn (OFL).
