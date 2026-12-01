# Data governance, consent, and quality

## Required fields
Use `templates/language_records.csv`. At minimum, records should identify:
- stable record ID;
- language and variety;
- country/region where safe and appropriate;
- script;
- exact original text;
- translation and translation language, if any;
- source URL/title/type;
- licence and permitted uses;
- consent status;
- review status and reviewer count.

## Preserve source text
Never overwrite the original spelling or transcript. Store normalized text separately and explain the normalization rules.

## Review
- Aim for two independent fluent-speaker reviews.
- Record disagreements and adjudication.
- Label machine-generated translations clearly.
- Keep evaluation data separate from training data.
- Track duplicate and near-duplicate records.

## Consent and privacy
For newly recorded speech, obtain informed consent that explicitly covers recording, transcription, public release (if intended), and AI training (if intended). Explain commercial/non-commercial plans. Do not publish identifiable information without a clear lawful basis and permission.

## Third-party rights
Check the licence of every book, website, dataset, and audio collection. Respect attribution, non-commercial, share-alike, and other restrictions. Keep materials with unclear rights out of public releases and model training until permission is obtained.

## Release process
Every release must include:
- version and release date;
- dataset card;
- source/provenance list;
- licence and permitted-use statement;
- known limitations and dialect coverage;
- validation report;
- contact/takedown process.
