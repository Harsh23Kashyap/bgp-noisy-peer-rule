# UI Review

**Audited:** 30 December 2026  
**Baseline:** `UI-SPEC.md`  
**Screenshots:** Fresh dark and light captures at desktop, tablet and phone sizes. A separate 250% text-size capture was checked for page width.

## Pillar scores

| Pillar | Score | Key finding |
| --- | ---: | --- |
| Copywriting | 3/4 | Claims are careful and sourced, though the paper-reproduction section remains dense on a phone. |
| Visuals | 4/4 | The router ledger, selector and rate plot keep the evidence tied to one visual language. |
| Color | 4/4 | Dark and light palettes use the accent for the same stuck-route meaning. |
| Typography | 4/4 | Sans text and monospaced addresses and values have distinct jobs. |
| Spacing | 3/4 | The phone layout has no horizontal overflow, but becomes a very long document at 250% text size. |
| Experience design | 3/4 | Selection, comparison, playback, disclosures and checked export work. Screen-reader testing remains open. |

**Overall: 21/24**

## Priority follow-up

1. **Shorten the mobile reading path.** The 250% text-size page is 31,118px tall. Keep the finding and result visible first, and consider placing the detailed paper-method comparison behind a native disclosure on narrow screens.
2. **Complete a spoken-reader pass.** Verify the router selector group, chart description, changing comparison result, reduced-motion state and export confirmation with VoiceOver.
3. **Retest the export after any future data change.** The current exported router verdict passed the bundled checker against the saved package data.

## Findings by pillar

### Copywriting, 3/4

`index.html` gives the result, denominator and cohort before the detailed method. The 30 December edit uses first-person wording for Harsh's individual reproduction. Exact rates and limitations remain intact. The paper comparison is still a long paragraph on phones.

### Visuals, 4/4

`index.html` and `src/site.css` present one saved-router ledger, four selectable peers, a comparison sheet and a custom SVG rate plot. The first screen uses text rather than an illustration, which matches the router-console direction in `UI-SPEC.md`.

### Color, 4/4

`src/site.css` keeps the green accent for a flagged verdict, selected control, chart rule and focus state. Fresh dark and light captures rendered without horizontal overflow. Existing contrast and axe artifacts are retained in `qa/`.

### Typography, 4/4

`src/site.css` distinguishes prose from peer addresses and counts. Headings use two weights, and the responsive capture did not expose clipped labels. Text-size enlargement preserves the 390px document width.

### Spacing, 3/4

The 320px and 390px views stay inside the viewport. At 250% root text size on a 390px viewport the document is 31,118px tall. Content stays readable and sequential, though reaching the chart and methods takes a long scroll.

### Experience design, 3/4

The saved-data status, retry control, router selection, comparison, four-step motion, disclosures and export are present. Local interaction checks passed, including a generated verdict checked with `website/tools/check_export.py`. VoiceOver was not run, so spoken-reader behavior is not claimed as verified.

## Files reviewed

- `index.html`
- `src/main.ts`
- `src/base.css`
- `src/site.css`
- `src/data.ts`
- `src/export.ts`
- `src/playback.ts`
- `README.md`
- `UI-SPEC.md`
- `UNSLOP_REVIEW.md`
- `qa.config.json`
- `qa/qa-report.json`
