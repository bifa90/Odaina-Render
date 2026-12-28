# Corpus intake

Open assets may be added here after source and usage-rights review.

Private assets must remain in `corpus/private/`, which is ignored by Git. Do not commit private media; only fingerprints and non-sensitive metadata belong in the repository.

The intake CSV is `docs/execution/corpus-intake.csv`. Its required usage scopes are `private test`, `internal use`, and `public distribution`; privacy values are `private` and `open`. Optional `sha256` and `size_bytes` columns let local validation detect changed or truncated files; metadata-only CI checks their format without reading private media.

Validate metadata in CI or locally:

```sh
python scripts/validate_corpus_intake.py docs/execution/corpus-intake.csv --metadata-only
```

Validate local private files and calculate SHA-256 fingerprints:

```sh
python scripts/validate_corpus_intake.py docs/execution/corpus-intake.csv --assets-dir corpus/private
```

The two current private-test fingerprints and verification limits are recorded in `docs/execution/corpus-private-verification.md`. GSketch parse/export/PDF checks are not SketchUp import or pixel-level visual-fidelity tests.

The project logo is pending from Arch. Bilal Fadhl in SVG format. Public distribution requires a separate rights review.
