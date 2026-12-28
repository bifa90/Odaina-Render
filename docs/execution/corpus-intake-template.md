# Corpus intake — private test folder

Drive folder: **Odaina Render - Corpus Test (Private)**

Purpose: private testing only. The owner will add project assets to this folder.

For every asset, record:

| Field | Required information |
|---|---|
| Asset/file name | Exact file name |
| Source or owner | Project, author, owner, or source URL |
| License or permission | License name or written permission |
| Usage scope | Private test, internal use, or public distribution |
| Attribution | Required credit text, if any |
| Privacy | Open or private |
| Notes | Limitations, modifications, or related files |
| Fingerprint and size | Optional CSV columns `sha256` and `size_bytes`; checked when local files are available |

Rules:

- Do not copy private media into the repository; use fingerprints/results only.
- Metadata-only validation does not read or import the asset; record import/content verification separately.
- Public distribution requires a separate rights review.
- The project logo is pending from Arch. Bilal Fadhl in SVG format; do not substitute another logo.

## Format and screenshot route

See `docs/execution/corpus-format-intake.md` and the two-sample results in `docs/execution/corpus-format-study.md` for the preliminary private-test route under owner review. Keep the native original (`.skp`, `.rvt`, or another application's native file) unchanged and add a screenshot from inside that application. Use `.glb` only as a validated derived comparison input, and use `.ifc` alongside `.rvt` for Revit. DAE/FBX/OBJ/BLEND are not recommended as mandatory intermediates on these probes; Blender/`.blend` is not a required intake format. This does not approve a final format decision or change ADR-F-08.

Use one CSV row per physical file. For a derived model or screenshot, include `derived_from=<original asset_id>` or `reference_for=<asset_id>` in `notes`. Record converter/version/settings and rights for every derived file. Screenshots are private supporting evidence, not proof of geometry, version, or visual fidelity. Do not convert every block to every format during initial intake.
