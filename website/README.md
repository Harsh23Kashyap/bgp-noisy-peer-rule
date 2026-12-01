# study-019 site

Static site for the noisy-router check on RIPE RIS rrc25 (7 to 9 June 2024).

- `npm ci && npm run build` writes `dist/` (index.html, 404.html, data.json). `build/project_data.py` builds `public/data.json` from results/extension/summary.json and claims.json, and fails unless results/extension-validation.json passed with matching input hashes.
- `npm run check` compares every projected field in `dist/data.json` back to claims.json and results/.
- `python3 website/tools/check_export.py <file>` (run from the package folder) checks an exported router verdict: provenance, counts, rule and recomputed verdict.
- QA: `node <toolkit>/qa/qa.mjs <package folder>`; config in `qa.config.json`. Design: UI-SPEC.md, palette.json, design-entry.json, UNSLOP_REVIEW.md.
- `claims-allow.txt` lists structural numbers in the page (address fragments, years, DOI parts, license version).
