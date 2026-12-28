# Corpus format and screenshot intake

Status: Phase 0 private-test guidance. This is not an AGT-0.04 completion claim, a G0 pass, or public-distribution rights clearance.

## Format decision

Preserve each original native file as the source of truth. Do not replace it with a converted model.

| Format | Role in the private corpus | Required handling |
|---|---|---|
| `.skp` | Native SketchUp source and the preferred input for the current SketchUp samples | Keep the original unchanged; record the application version used for testing separately from the SKP file version. |
| `.glb` / `.gltf` | Derived real-time/interoperability input and an independent geometry/visual comparison candidate | Record the source asset, converter, converter version/settings, and rights. GLB does not prove lossless import: triangulation, materials, hierarchy, tags, scenes, and instancing can change. |
| `.ifc` | Interoperable BIM/source-exchange input, especially for Revit projects | Keep the Revit `.rvt` original when available and export IFC from Revit; record the IFC version, export setup, and export log. |
| `.rvt` | Native Revit source | Useful as a source record, but it is not a substitute for IFC in the current Linux test environment. Do not claim a Revit import was run if it was not. |
| `.fbx` / `.obj` | Additional geometry-exchange samples required later by ADR-F-08 | Register them as separate derived assets with source and conversion metadata. OBJ/MTL and FBX can lose hierarchy, materials, instances, or metadata. |
| `.blend` | Optional Blender working file | Not a required intake format and not a replacement for the original SKP/RVT. Blender is useful only when it is already part of a documented conversion route. |
| `.png` / `.jpg` | Private visual reference | Keep screenshots private; repository records contain only non-sensitive fingerprints/results. PNG is preferred for lossless screenshots. |

The v1 plan still includes SKP, IFC, glTF, FBX, and OBJ under ADR-F-08. It does **not** require converting every block to every format during initial intake. Start with the native original and its screenshots; add GLB, IFC, FBX, or OBJ when available or when a specific comparison needs them.

## Upload set for each block

For a SketchUp block, upload:

1. The original `.skp` file, without overwriting it.
2. A full-model screenshot from inside SketchUp, using a repeatable camera view.
3. A close-up screenshot of the reported distortion, if present.
4. Optionally, the same full-model screenshot in the other SketchUp version being tested.
5. A screenshot of **Help > About SketchUp** when the installed application version needs confirmation. This verifies the application version, not the SKP creation version.
6. A derived `.glb` when available, with converter and settings recorded. The current Drive copies identify their generator as `SimLab GLTF`; their detailed conversion settings are not yet recorded.

For a Revit block, upload the native `.rvt` when available, an `.ifc` export, and screenshots from Revit and the IFC viewer. Record the Revit version, IFC version, and export setup. If only an RVT is available, register it and defer the import check rather than claiming that it was converted.

For another modeling application, upload its native file plus a screenshot and any derived GLB/FBX/OBJ that is available. Record the application, version, converter, settings, and source rights for every derived file.

Suggested names for **new** uploads are `<sample-id>__original.skp`, `<sample-id>__derived.glb`, `<sample-id>__sketchup-2024.png`, and `<sample-id>__sketchup-2022.png`. Existing names such as `222.skp` and `222.glb` do not need to be renamed.

## Intake records and privacy

- Use one intake CSV row per physical file. For derived files and screenshots, include `derived_from=<original asset_id>` or `reference_for=<asset_id>` in `notes` so the relationship is explicit.
- Keep private media in `corpus/private/` or the private Drive folder; never commit it. Repository records may contain only fingerprints, sizes, and non-sensitive verification results.
- A screenshot is supporting visual evidence, not a substitute for geometry, name, version, or rights verification.
- Personal ownership authorizes private testing only. Public distribution requires a separate rights review.
- Preserve a local original as well as the private test copy; do not use the only copy of a model as a cloud-synced working file.

## Official references

- SketchUp GLTF import/export: https://help.sketchup.com/en/sketchup/working-gltf-files
- SketchUp saving/versionless SKP: https://help.sketchup.com/en/sketchup/saving-model
- Blender glTF 2.0 limitations: https://docs.blender.org/manual/en/latest/addons/scene_gltf2.html
- Blender import/export formats: https://docs.blender.org/manual/en/latest/files/import_export/index.html
- Revit and IFC: https://help.autodesk.com/view/RVT/2024/ENU/?guid=GUID-6708CFD6-0AD7-461F-ADE8-6527423EC895

See `docs/execution/corpus-private-verification.md` for the current owner-supplied GLB fingerprints and comparison limits.
