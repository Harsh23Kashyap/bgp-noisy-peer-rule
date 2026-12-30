# UI Review

**Audited:** 30 December 2026  
**Baseline:** `UI-SPEC.md`  
**Screenshots:** Fresh dark and light captures at desktop, tablet and phone sizes. A separate 250% text-size capture was checked for page width.

## Pillar scores

| Pillar | Score | Key finding |
| --- | ---: | --- |
| Copywriting | 3/4 | Claims are careful and sourced. The longer paper comparison is now available on demand. |
| Visuals | 4/4 | The router ledger, selector and rate plot keep the evidence tied to one visual language. |
| Color | 4/4 | Dark and light palettes use the accent for the same stuck-route meaning. |
| Typography | 4/4 | Sans text and monospaced addresses and values have distinct jobs. |
| Spacing | 4/4 | The phone layout has no horizontal overflow, and the paper comparison is tucked behind a disclosure. |
| Experience design | 3/4 | Selection, comparison, playback, disclosures and checked export work. Screen-reader testing remains open. |

**Overall: 22/24**

## Priority follow-up

1. **Complete a spoken-reader pass.** Verify the router selector group, chart description, changing comparison result, reduced-motion state and export action with VoiceOver.
2. **Check SVG and system high-contrast modes manually.** Automated axe checks do not establish the appearance of every chart mark or OS contrast setting.
3. **Retest the export after any future data change.** The current exported router verdict passed the bundled checker against the saved package data.

## Findings by pillar

### Copywriting, 3/4

`index.html` gives the result, denominator and cohort before the detailed method. The 30 December edit uses first-person wording for Harsh's individual reproduction, then places the longer paper comparison behind a native disclosure. Exact rates and limitations remain intact.

### Visuals, 4/4

`index.html` and `src/site.css` present one saved-router ledger, four selectable peers, a comparison sheet and a custom SVG rate plot. The first screen uses text rather than an illustration, which matches the router-console direction in `UI-SPEC.md`.

### Color, 4/4

`src/site.css` keeps the green accent for a flagged verdict, selected control, chart rule and focus state. Fresh dark and light captures rendered without horizontal overflow. Existing contrast and axe artifacts are retained in `qa/`.

### Typography, 4/4

`src/site.css` distinguishes prose from peer addresses and counts. Headings use two weights, and the responsive capture did not expose clipped labels. Text-size enlargement preserves the 390px document width.

### Spacing, 3/4

The 320px and 390px views stay inside the viewport. At 250% root text size on a 390px viewport the document is 19,025px tall. The paper detail is collapsed at first, while the result, bench, chart and methods remain in the page.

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
