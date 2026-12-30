# study-019 site

The public router bench is at [harsh23kashyap.github.io/bgp-noisy-peer-rule](https://harsh23kashyap.github.io/bgp-noisy-peer-rule/). The source and research records are in the [GitHub repository](https://github.com/Harsh23Kashyap/bgp-noisy-peer-rule).

Static site for the noisy-router check on RIPE RIS rrc25 (7 to 9 June 2024).

- `npm ci && npm run build` writes `dist/` (index.html, 404.html, data.json). `build/project_data.py` builds `public/data.json` from results/extension/summary.json and claims.json, and fails unless results/extension-validation.json passed with matching input hashes.
- `npm run check` compares every projected field in `dist/data.json` back to claims.json and results/.
- `python3 website/tools/check_export.py <file>` (run from the package folder) checks an exported router verdict: provenance, counts, rule and recomputed verdict.
- The checked-in QA record is `qa/qa-report.json`; the interactive browser setup is in `qa.config.json`. Design decisions are in `UI-SPEC.md`, `palette.json` and `design-entry.json`. Current visual findings are in `UI-REVIEW.md` and `UNSLOP_REVIEW.md`.
- `claims-allow.txt` lists structural numbers in the page (address fragments, years, DOI parts, license version).
