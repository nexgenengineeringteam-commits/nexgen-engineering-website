# NexGen Engineering Website — REV 21
## Service structure aligned to your real quotes · Civil Drainage detailed · LGS added

**Date:** 15 June 2026 · **Builds on:** REV 20 → REV 19 → REV 18
**Files changed:** services.html (major) + index.html (minor)
**Prepared for:** Hamed Jafaripour — NexGen Engineering Consultants Pty Ltd

---

## ★ WHY THIS REVISION ★

Driven by your gold-standard quotes (Brighton East NGE2601) and your Major Projects
(Staged Delivery) Agreement. The website now matches **how you actually quote**, uses the
correct two-axis model you described, and closes the LGS and Civil gaps.

**The two-axis model now reflected on the site:**
- **Depth (Level 1–4):** NEXGENSTART (L1) · NEXGENCOLLAB (L2–3) · PREMIUMBIM (L4)
- **Delivery mode:** Standard single engagement · Staged delivery (NEXGENSTAGED, Major Projects) · Inspection & rectification (NEXGENRETURN)

NEXGENSTAGED and NEXGENRETURN are kept (they are real offerings for staged major-project
and inspection work) — but repositioned so they no longer compete with the Levels.

---

## ★ WHAT CHANGED ★

### services.html

**1. Service Levels now carry their codes (Section 02).**
Each level card now shows its code badge — Level 1 · NEXGENSTART, Level 2 · NEXGENCOLLAB,
Level 3 · NEXGENCOLLAB, Level 4 · PREMIUMBIM — exactly like your fee proposal. A client can
now connect "Level 1" on the site to "NEXGENSTART" on their quote.

**2. "Packages" reframed as "Engagement Types & Codes" (Section 03).**
- New intro explains the two axes (Level = depth + code; mode = how it runs).
- **"Most Common" badge moved to NEXGENCOLLAB** (Level 2 Standard) — matches your quote's "most common — typical builds."
- **NEXGENSTAGED corrected** — was wrongly badged "Most Common" and "best for townhouse developments"
  (the exact framing that confused your Glen Waverley client). Now:
  - Title: **Staged Project Delivery**
  - Reflects your 5-stage Major Projects Agreement (Schematic → Design Development → Tender → Certification/IFC → Construction)
  - Best for: **government, commercial, industrial, institutional and D&C projects** — NOT small townhouses.

**3. Light Gauge Steel (LGS) added (Sections 01 + FAQ).** Previously zero mentions site-wide.
- Structural service card now notes LGS is a supplier-designed system with NexGen integration/review/certification.
- New FAQ states the liability boundary clearly:
  *"NexGen provides structural integration, review and coordination of a supplier-designed LGS system,
  plus Regulation 126 certification for the primary structure. The LGS members and shop drawings are
  designed and certified by the LGS manufacturer."*

**4. New detailed Civil Drainage section (Section 04 — NEW).** Civil was just one card; it now has
a dedicated block mirroring your civil quote depth:
- **Included:** pit & pipe network, OSD/PSD sizing & outlet control, LPOD connection, surface drainage, civil computations, Reg 126.
- **Optional council services:** LPOD/NPOD, SDO, lodgement, DBYD, crossover — managed at cost + small fee.
- **Not included unless quoted:** WSUD/MUSIC/STORM, treatment devices, flood/overland-flow, AS 2890.1, Civil 3D, construction inspections.
- Sections 04–09 renumbered to 05–10 to make room.

### index.html
**5. Service-card names aligned to services.html:**
- "Structural Design & Analysis" → "Structural Engineering Design"
- "BIM Documentation & Coordination" → "BIM & Digital Engineering"
- "Retrofit & Strengthening" → "Retrofit & Rectification Support"

---

## ★ VALIDATION ★

| Check | Result |
|---|---|
| services.html / index.html parse clean | ✓ |
| Div balance | ✓ 226/226 · 141/141 |
| `<section>` balance services.html | ✓ 14/14 |
| Service Levels show codes | ✓ NEXGENSTART / NEXGENCOLLAB / NEXGENCOLLAB / PREMIUMBIM |
| Section numbering | ✓ [01]–[10], Civil inserted at [04] |
| NEXGENSTAGED no longer "townhouse / Most Common" | ✓ |
| LGS present | ✓ |
| Civil detail section present + terms rich | ✓ OSD/PSD/LPOD/Reg126/DBYD all present |

**Result: ALL CHECKS PASS — PRODUCTION READY**

---

## ★ DEPLOYMENT — 2 files ★
Replace **`services.html`** and **`index.html`**. Leave projects/about/contact/sitemap/robots/assets unchanged. Ctrl + F5.

---

## ★ STILL PENDING (carried forward — your action) ★
1. Activate Formspree (replace `YOUR_FORMSPREE_ID` in contact.html)
2. Set up Google Business Profile (owner verification by Google)
3. Submit sitemap.xml to Google Search Console + Bing Webmaster Tools

## ★ OPTIONAL NEXT (your call) ★
- Add second phone number (+61 405 105 361) to the website for quote/website consistency.
- A short dedicated "Major Projects / Staged Delivery" capability section (only if you start pursuing government tenders).
- Plain-English summary box + glossary for residential fee proposals (helps inexperienced clients like Glen Waverley).

---

## ★ REVISION HISTORY ★
| Rev | Filename | Purpose |
|---|---|---|
| 18 | nexgen_rev18_packages_protection_2026-05-23.zip | Plain-English packages + protection |
| 19 | nexgen_rev19_index_launchpad_2026-06-14.zip | Homepage launchpad + router |
| 20 | nexgen_rev20_nexgenstart_budget2d_fix_2026-06-14.zip | NEXGENSTART = Budget 2D Design |
| **21** | **nexgen_rev21_services_align_civil_lgs_2026-06-15.zip** | **Quote-aligned services, Civil detail, LGS, staged-delivery fix** |

**Prepared by:** Claude (Anthropic) · **Status:** PRODUCTION READY
