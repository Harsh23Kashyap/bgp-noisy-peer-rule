# Unslop review: study-019 site

Checklist: Unslop references/signs.md by Damir Sokolovsky (CC BY 4.0, commit 620163e). Screens looked at as images: qa/screenshots/desktop-home.png (first QA pass that passed), tablet-text-200.png and phone-text-250.png (after the fixes below). 3 of 3 allowed screenshots used.

## Direction

- Product: an independent check of how the BGP zombies paper picks the rrc25 routers it leaves out.
- Character: exact, nocturnal, plain.
- World: a router console on a night shift; green-tinted dark ink, phosphor green #6cc417 only where a route is still stuck or the rule line sits.

## Signs found and fixed

- Type: the saved-router ledger set every value in mono in a narrow column, so "at least 4.5% and at least 3 stuck" and the verdict broke into four short lines (desktop-home). Fixed: only counts are mono, and the ledger stacks label over value.
- Copy: automatic hyphenation split words such as "re-ceived" and "an-nouncements" in body text (desktop-home). Fixed: hyphens set to manual for p, li and dd.
- Layout: the chart sat at 40rem in a 76rem column with dead space to its right. Fixed: chart widened to 48rem.
- Layout at 200% text: the bench evidence list kept two columns, so "286 beacon announcements" wrapped mid-word (tablet-text-200). Fixed: the evidence list stacks like the ledger. QA reran after the fix: 40 of 40 checks pass.

## Signs checked and not present

- Surfaces and color: no gradients, glows, blobs or glass; one accent, used for stuck marks, the rule line, the primary action and focus.
- Type: headings at weight 600, sentence case, no tracked uppercase labels, tabular figures for counts.
- Icons: none; no emoji.
- Copy: no greeting, no exclamation marks, no hype words; every figure carries its denominator.
- Components: one chart with one highlight color and a neutral grid; no badges, no pills.
- Motion: one user-started, four-step walk-through that pauses on hidden tabs and is replaced by a static list under reduced motion; no load animation, no hover scale.

## Refreshed review, 30 December 2026

- Copy: changed collective phrasing to first person where the page describes Harsh's reproduction and extension. Kept the same counts, cohort, comparison and limitations. The same-cohort control heading now says what was compared without a generic label.
- Responsive review: fresh captures at 1440, 1024, 768, 390 and 320 CSS pixels showed no sideways page scroll. The 390px page is 6,684px tall at default text size. At 250% root text size it reaches 31,118px while retaining a 390px document width. This is a long read at that enlargement, but paragraphs, evidence and controls stay in one column and remain scrollable.
- Theme and motion: dark and light captures completed. Under reduced motion, all four rule steps are visible and Play is hidden.
- Interactions: selected the highest unflagged router, compared it with a flagged router, started and paused the rule walk-through, opened methods and exported a verdict. The exported file passed `website/tools/check_export.py`.
- Browser capture: no console errors or uncaught exceptions in the exercised states. The 30 December evidence is kept outside the repository under the session evidence folder.

## Not verified

- VoiceOver and another screen reader were not run. The older 250% screenshot remains hard to inspect as a single image because it is over 31,000px tall. The fresh check confirms the page stays within the viewport width, but it does not establish comfortable navigation with assistive technology.
