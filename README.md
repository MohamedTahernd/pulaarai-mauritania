# PulaarAI — Mauritanian Pulaar Language Project

**Mission:** Build a carefully documented, community-governed digital language foundation for Mauritanian Pulaar, with a path to broader Fulani/Fulfulde varieties.

**Status:** Project bootstrap / research and corpus-building phase  
**Initial scope:** Mauritanian Pulaar; regional varieties and uncertainty must be labelled, not flattened.

## What this project is
PulaarAI is an open collaboration to collect, document, validate, and responsibly publish language resources that can support dictionaries, educational tools, translation research, speech technology, and AI assistants.

It is **not** initially a new foundation model. The first priority is a reliable corpus with provenance, permissions, dialect metadata, and independent human review.

## Start here
1. Read [Project charter](docs/PROJECT_CHARTER.md).
2. Read [Data governance](docs/DATA_GOVERNANCE.md) before adding any material.
3. Read [Contributor guide](CONTRIBUTING.md).
4. Review [Resource inventory](docs/RESOURCE_INVENTORY.md).
5. Create a GitHub Issue for the work you want to contribute.
6. Use the templates in `templates/` and keep source material and licence metadata together.

## First milestone
Create a reviewed, traceable seed corpus:
- word and phrase records;
- original Pulaar sentences;
- translations with source and translator metadata;
- dialect and script labels;
- consent and licence status;
- independent reviewer status.

## Repository map
```text
.
├── .github/                 # issue templates and CI
├── data/
│   ├── raw/                 # original downloads; do not commit restricted data
│   ├── processed/           # reviewed, approved release candidates
│   └── metadata/            # provenance, licences, manifests
├── docs/                    # project governance and roadmap
├── scripts/                 # data validation utilities
├── src/pulaarai/            # future Python package
├── templates/               # CSV and dataset-card templates
└── tests/                   # automated tests
```

## Important data rule
A file being publicly downloadable does not mean it is free to redistribute or use for AI training. Check the source licence and rights. Do not commit copyrighted books, private recordings, personal data, or materials without suitable permission.

## How to join
Open an issue describing your skills and proposed contribution, or contact the project maintainers through the GitHub repository's Discussions/Issues once enabled. Maintainers can invite collaborators with the minimum permissions needed.

## Roadmap
See [FIRST_90_DAYS.md](docs/FIRST_90_DAYS.md).

## Citation and acknowledgement
This is a community project. Contributors should be credited according to their stated preference. Dataset releases will include their own dataset cards, licences, and citations.
