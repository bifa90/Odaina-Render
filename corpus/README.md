# Corpus intake

Open assets may be added here after source and usage-rights review.

Private assets must remain in `corpus/private/`, which is ignored by Git. Do not commit private media; only fingerprints and non-sensitive metadata belong in the repository.

The intake CSV is `docs/execution/corpus-intake.csv`. Its required usage scopes are `private test`, `internal use`, and `public distribution`; privacy values are `private` and `open`.

Validate metadata in CI or locally:

```sh
python scripts/validate_corpus_intake.py docs/execution/corpus-intake.csv --metadata-only
```

Validate local private files and calculate SHA-256 fingerprints:

```sh
python scripts/validate_corpus_intake.py docs/execution/corpus-intake.csv --assets-dir corpus/private
```

The project logo is pending from Arch. Bilal Fadhl in SVG format. Public distribution requires a separate rights review.
