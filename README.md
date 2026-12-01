# PulaarAI — Mauritanian Pulaar Language Project

**Mission:** Build a carefully documented, community-governed digital language foundation for Mauritanian Pulaar, with a path to broader Fulani/Fulfulde varieties.

**Current phase:** Research, documentation, and corpus-building. This repository is a starter framework; it does not contain a complete Pulaar corpus or a trained AI model.

## Start here
1. Read `docs/PROJECT_CHARTER.md` and `docs/DATA_GOVERNANCE.md`.
2. Review `docs/RESOURCE_INVENTORY.md`; verify each source's availability, dialect, licence, and reuse conditions before importing anything.
3. Use the templates in `templates/` to record words, sentences, translations, and audio metadata.
4. Submit contributions through GitHub Issues and Pull Requests.
5. Run the CSV validator: `python scripts/validate_csv.py templates/lexicon_template.csv`.

## Repository map
- `.github/` — issue/PR templates and CI workflow
- `data/raw/` — local-only source material; do not commit restricted material
- `data/processed/` — approved, reviewed release candidates
- `data/metadata/` — source, licence, consent, and dataset manifests
- `docs/` — project, linguistic, and governance documentation
- `scripts/` — data validation utilities
- `src/pulaarai/` — future Python package
- `templates/` — blank CSV templates
- `tests/` — automated tests

## Important
A publicly downloadable file is not automatically free to redistribute or use for AI training. Check copyright, licence, consent, and source conditions first. Never commit private personal data or recordings without informed consent.

## Contributing
Please read `CONTRIBUTING.md` and open an issue before making major changes.
