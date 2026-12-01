# Contributing to PulaarAI

Thank you for helping document and support Mauritanian Pulaar.

## Before contributing
- Read `docs/DATA_GOVERNANCE.md`.
- Do not upload data unless you have confirmed the right to share it for the proposed purpose.
- Do not include private or identifying speaker information.
- Preserve the original text; put any normalized form in a separate field.
- Record the variety, locality (only as precise as safe and consented), script, source, licence, and review status.

## Good first contributions
- Add a resource to `docs/RESOURCE_INVENTORY.md` with source and licence information.
- Review 10–20 vocabulary or sentence records.
- Propose corrections to transcription or orthography guidelines.
- Add a topic vocabulary list using `templates/language_records.csv`.
- Help test the validation script.

## Language data review
Where possible, every translation or normalized sentence should receive two independent reviews. Record disagreements rather than silently choosing one answer. Unreviewed machine-generated text must be labelled and must not be used as gold-standard evaluation data.

## Pull requests
1. Keep changes focused.
2. Explain the source and reason for each data change.
3. Include licence and consent evidence where relevant.
4. Run `python scripts/validate_records.py templates/language_records.csv`.
5. Do not include large audio files or restricted source materials in a pull request.

## Code of conduct
Participation is governed by `CODE_OF_CONDUCT.md`.
