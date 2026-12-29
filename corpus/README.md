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

The 29 registered private-test model-file records (21 SKP, three RVT, two derived GLB, and three standalone IFC candidates) and 14 private supporting/identity images, verification limits, and GLB structural comparison are recorded in `docs/execution/corpus-private-verification.md`. The owner reports that the upload is complete, but project classification, direct native-SKP/GLB visual equivalence, and owner approval of expectations remain pending. [`docs/execution/AGT-0.04-draft-samples.md`](../docs/execution/AGT-0.04-draft-samples.md) records two private draft candidates and the selection register; [`docs/execution/private-drafts/README.md`](../docs/execution/private-drafts/README.md) contains their metadata-only expectations, reference packs, historical limited STL-proxy/GLB review record (previews unavailable), and draft Manifest/Output Pack records. Neither passes AGT-0.04 or G0. GSketch parse/export/PDF checks are not SketchUp import or pixel-level visual-fidelity tests; RVT signature checks are not Revit import verification.

Follow `docs/execution/corpus-format-intake.md` for new uploads: preserve the native original, add an application screenshot, and register GLB/IFC derivatives separately with conversion and rights metadata. The two-sample results in `docs/execution/corpus-format-study.md` keep DAE/FBX/OBJ/BLEND optional rather than mandatory intermediates; Blender is not a required intake format. Use one intake row per physical file and link derived/reference files in `notes`.

The project logo is pending from Arch. Bilal Fadhl in SVG format. Public distribution requires a separate rights review.
