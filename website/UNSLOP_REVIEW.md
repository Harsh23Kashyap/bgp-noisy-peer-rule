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

## Not verified

- The phone-text-250 screenshot is 31,220 px tall and was readable only at very low scale when opened; its layout was judged through the QA checks (no overflow, no text squeezed under 4 characters wide), not by eye.
