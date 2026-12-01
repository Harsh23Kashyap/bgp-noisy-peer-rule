# validate

validate_extension.py recomputes results/extension/summary.json from the raw JSONL files without importing src/ or scripts/, then runs 9 planted-corruption tests. Usage: `python3 -B validate/validate_extension.py results/extension/summary.json <out.json>`. With no arguments it writes results/extension-validation.json.
