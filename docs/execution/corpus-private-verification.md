# Private Corpus verification — 2026-12-28

Scope: owner-declared assets, including two initial personal project/student-lesson samples, nine newly received SKP files, derived GLB test assets, and a two-sample six-format scratch study, for **private testing only**. The owner asserts full ownership of approximately 20 projects, mostly SKP, including personal/student-teaching work, rejected client concepts for which the owner says the client has a different version and no rights, and unfinished projects. This aggregate statement is not independent legal verification or public-distribution clearance; per-file categories and completeness require metadata. Uploads were still ongoing at the latest inventory. This is not an AGT-0.04/G0 completion claim.

## Source fingerprints

| Asset | File | Size (bytes) | SHA-256 | Download integrity |
|---|---|---:|---|---|
| `personal-222` | `222.skp` | 13360710 | `1e8065ee71c97beacde643fc5864341d7e9825cffe3e8311ecdf8ae0c18d69e4` | Size and MD5 matched Drive metadata |
| `personal-2222` | `2222.skp` | 1784035 | `b38049020c0ce7e034dcfe79cdaa9e868383eb6e7e90c9647781866bc7727645` | Size and MD5 matched Drive metadata |

SHA-256 was calculated independently with the intake validator and `sha256sum`; the results matched. The private files remain in the ignored `corpus/private/` directory; no private media or scratch `.gsk` files were added to Git.

Lightweight signature smoke checks also found a UTF-16LE BOM and `SketchUp Model` marker in the first 4 KiB of each file. This is only a signature check, not a model parse or import test.

## GSketch 0.1.50 local verification

The official Linux x86_64 archive `GSketch-0.1.50-Linux-x86_64.tar.gz` was downloaded through the private Drive folder and verified against the official SHA-256 `f3fffc54d925d0de38dde952c498cac1bee1e0b3e056f578003767d5bc903b84`. The extracted binary reports `gsketch 0.1.50`.

For each original SKP, `gsketch info <file> --json` exited successfully. `gsketch export <file> <scratch>.gsk` also exited successfully, and `gsketch info` succeeded again on the exported scratch model. The following are aggregate, non-sensitive results only:

| Asset | Faces | Groups | Cut-list rows | Scenes | Tags | Roundtrip aggregate metrics |
|---|---:|---:|---:|---:|---:|---|
| `personal-222` | 51354 | 2 | 17 | 1 | 1 | Matched |
| `personal-2222` | 226422 | 1 | 30 | 0 | 1 | Matched |

Raw JSON, exported `.gsk` files, dimensions, names, and other project details were kept in temporary storage outside Git. Rechecking the original files after export produced the same SHA-256 fingerprints.

## New owner-declared SKP batch — 2026-12-28

At the latest Drive inventory, folder `11tvb3WALwVZvrjeNJy6WKbSh9CIS1LRr` contained 29 files: 11 SKP files in total (the two initial files plus nine new arrivals), two GLBs, 12 screenshots, three intake documents, and the GSketch archive. Only the nine new SKP files in this current batch were downloaded and checked. The files were moved from the temporary connector destination to the ignored `corpus/private/` directory; no private media was added to Git.

Each local file matched the Drive-reported byte size and MD5 checksum. SHA-256 was calculated independently after download. Every file had a UTF-16LE BOM and `SketchUp Model` marker in its first 4 KiB; these are signature smoke checks, not model-version or import-fidelity proof.

| Asset | File | Size (bytes) | Drive MD5 matched | Local SHA-256 |
|---|---|---:|---|---|
| `personal-1111111` | `1111111.skp` | 6263458 | Yes | `46f96fa160ade5de0fb2f1af02b1e58ee20ef2695afe598fa67fb8a6df8ccc5b` |
| `personal-12321` | `12321.skp` | 4290100 | Yes | `461457789774806f2f20f4d4633429094d14c802e50c2d233275ba8ed085f665` |
| `personal-200` | `200.skp` | 12757954 | Yes | `64611720f87170d24a80301b05927742c8676b65f4c4147dc2b8991768007b3f` |
| `personal-222-copy-1` | `222 (1).skp` | 117708 | Yes | `8cfcc8d0bbb25f87784ab30cbc3c2bd3d67229be6b63386cfb9f193e0895c7ba` |
| `personal-44` | `44.skp` | 4619484 | Yes | `e5d1abd7f1fd22022e8b605528239840eb6e9425281ec620459b1581a46bf5a7` |
| `personal-untitled-2` | `Untitled (2).skp` | 2009857 | Yes | `1fc9fb32ab6ac4eee33eca833afebacafe0ad862bef5c99c503444ef0cad6d44` |
| `personal-untitled-3` | `Untitled (3).skp` | 1792362 | Yes | `be712782fc0e134e51f4dd06b27b7f7302e38807eabfdfcf7f9b193be080d0b9` |
| `personal-untitled-4` | `Untitled (4).skp` | 1732091 | Yes | `f1425a3489d9194483bf95b564242b7d75571f9b393aa79e0abb340ae2ca5b79` |
| `personal-mosque-test` | `اختبار مسجد.skp` | 226987 | Yes | `7b6d6d693f66fa55d42283fc87916e5586ec0b40ccef3d7b3f92084d137227fc` |

The aggregate source/permission value is the owner's full-ownership declaration, recorded for private testing only. `222 (1).skp` is **not byte-identical** to `personal-222`; its possible relationship to that project is unconfirmed and it must not be counted as an independent project without owner confirmation. Filenames such as `Untitled` and `اختبار مسجد` do not establish project category or completeness.

### Aggregate GSketch smoke-check results

GSketch 0.1.50 successfully parsed all nine files with `info --json` and `cutlist --json`, and each produced a one-page PDF using the scaled-drawing export. Raw JSON, dimensions, PDF files, raster previews, and temporary exports were kept in `/tmp/odaina-new-intake/`, outside Git. These results establish that the files can be read by this application; they do not establish SketchUp import, visual completeness, or approved expected output.

| Asset | Faces reported by GSketch | Groups | Cut-list rows | Scenes | PDF drawing |
|---|---:|---:|---:|---:|---|
| `personal-1111111` | 226253 | 2 | 111 | 0 | 1 page |
| `personal-12321` | 101955 | 5 | 21 | 0 | 1 page |
| `personal-200` | 841100 | 25 | 32 | 0 | 1 page |
| `personal-222-copy-1` | 346 | 4 | 1 | 0 | 1 page |
| `personal-44` | 5697 | 15 | 8 | 1 | 1 page |
| `personal-untitled-2` | 43767 | 13 | 104 | 0 | 1 page |
| `personal-untitled-3` | 10154 | 44 | 11 | 0 | 1 page |
| `personal-untitled-4` | 51784 | 90 | 32 | 0 | 1 page |
| `personal-mosque-test` | 91840 | 10 | 4 | 0 | 1 page |

GSketch `info.faces` must not be equated with Assimp triangle counts. The preview drawings show several layouts whose geometry is distant, sparse, or visually incomplete; no file was rejected solely on this preliminary rendering. Instead, all nine remain **pending project-owner review of visual completeness and approved expectations**. They are not automatically accepted reference packs or expected-output references.

## Additional non-GUI checks

For both original and roundtrip models, `gsketch cutlist ... --json` exited successfully and the parsed JSON was exactly equal. PDF export also exited successfully for both versions of each model; each PDF had a valid header/EOF and one page. The differing PDF page-content stream matched after normalizing the scratch `-roundtrip` filename suffix, and the streams also matched after removing text objects. The PDFs were not byte-identical because of that embedded scratch filename; this is not a pixel-level screenshot comparison.

| Asset | Cutlist JSON original vs roundtrip | PDF pages original / roundtrip | PDF content-stream comparison |
|---|---|---:|---|
| `personal-222` | Exact match | 1 / 1 | Matched after scratch-filename normalization |
| `personal-2222` | Exact match | 1 / 1 | Matched after scratch-filename normalization |

## Owner-supplied GLB verification (2026-12-28)

Two additional owner-supplied private Drive files, `222.glb` and `2222.glb`, were present when the Drive folder was checked. They were downloaded and moved to the ignored `corpus/private/` directory; no GLB media was added to Git. Twelve owner-supplied screenshots are now also registered in the ignored `corpus/private/screenshots/` directory: eight viewport references and four UI captures showing SketchUp application versions `24.0.553` and `22.0.354`. They do not establish SKP creation versions or independent GLB visual equivalence.

| Asset | Size (bytes) | SHA-256 | Download integrity | glTF generator metadata |
|---|---:|---|---|---|
| `222.glb` | 10054924 | `9f586066d4f1fba339b7a19e122a33bf2f29931821b681739657b027ca2d41bd` | Size and MD5 matched Drive metadata | `SimLab GLTF` |
| `2222.glb` | 3046376 | `cf71407a1276260cfceb53b47b5c8c2bb7b1896ebd7cab9ef447bf5e153f7fd7` | Size and MD5 matched Drive metadata | `SimLab GLTF` |

The generator field identifies metadata only. The converter version, detailed export settings, and exact derivation from each SKP remain unconfirmed owner metadata. The npm `gltf-validator` 2.0.0-dev.3.10 reported **0 errors and 0 warnings** for both files. Informational findings were 9 for `222.glb` (empty nodes, non-power-of-two images, and degenerate-triangle notice) and 60 for `2222.glb` (the same categories); these are not visual-fidelity results.

A direct glTF scene traversal applied node matrix/TRS transforms and compared the complete GLB scene bounds with GSketch's SKP-to-STL export after millimetre conversion and the axis normalization `(x, -z, y)`. This avoids relying on GSketch's own GLB importer for the comparison:

| Asset | GLB scene triangles | SKP-derived STL facets | Triangle difference | Maximum absolute normalized bound difference |
|---|---:|---:|---:|---:|
| `222` | 73,841 | 73,184 | +657 (+0.90%) | 0.0156 mm |
| `2222` | 731,510 | 726,022 | +5,488 (+0.76%) | 0.0037 mm |

The bounds are close, but the triangle counts are not exact and the two exports are different representations. This is supportive structural evidence, **not** proof of lossless geometry, identical names/materials/scenes, or pixel-perfect visual fidelity. GSketch's own GLB info/export is not a reliable ground truth for these files: its GLB-to-STL outputs contained 66,645 and 29,589 facets respectively, so those outputs must not be used as visual-fidelity proof.

## Two-sample six-format scratch study

The complete method, converter versions, normalization, tables, and limitations are in [`corpus-format-study.md`](corpus-format-study.md). The non-sensitive aggregate findings are:

- Raw GSketch DAE triangles were 73,171 and 726,060, close to the SKP-derived STL facet counts of 73,184 and 726,022. Sampled raw-DAE/SKP-STL surface distances were below 0.01 mm in both directions for these two samples.
- The GSketch DAE import/export/roundtrip path was lossy: direct DAE-to-STL produced 64,154 and 4,571 facets, and DAE-roundtrip-SKP-to-STL produced 64,241 and 4,571 facets. These checks do not isolate the DAE importer from the STL exporter, but they do not support attributing the loss to Assimp.
- Normalized FBX surface checks remained close to raw DAE, but the tested FBX2glTF output contained zero images and wrote glass as `OPAQUE` with alpha `1.0`. OBJ2glTF retained glass `BLEND` alpha `0.501961`/`0.811765` and embedded 11/15 images, but that does not prove texture, color-space, hierarchy, or visual equivalence.
- The owner GLBs passed `gltf-validator`, but sampled native-SKP surface points were up to approximately 150 mm and 190 mm from the owner GLBs, with 6/5,000 and 140/5,000 samples over 1 mm. This is a geometry completeness/visibility/export difference requiring owner converter settings and independent visual review; it is not a losslessness pass.
- Cut-list/scene semantics changed on derived re-imports: SKP had 17/30 cut-list rows and 1/0 scenes, owner GLB re-import had 18/198 rows and 0/0 scenes, and DAE/roundtrip had 20/3 rows and 0/0 scenes. SKP remains the semantic source for the current samples.

## Verification limits

- GSketch is an independent application, not SketchUp. Successful GSketch parsing, `.gsk` export, cutlist comparison, and PDF generation verify GSketch interoperability; they do **not** prove SketchUp import, lossless geometry, or pixel-perfect visual fidelity. The GLB findings above also do not pass visual verification.
- The owner-confirmed Arabic block names **المستشفى** and **الفيلا الكلاسيك** were not found in the tested GSketch JSON or in UTF-8/UTF-16LE/UTF-16BE byte searches of the original SKP, roundtrip `.gsk`, and PDF files. Compression or encoding may explain this; it does not disprove the owner-confirmed metadata, but the names were not independently verified. The confirmed names were also not found in the tested GLB node/mesh/material name fields.
- Neither GSketch `info` JSON contained an SKP version field. File versions remain **unconfirmed**. The owner reports opening and saving both SKPs in SketchUp 2024 and SketchUp 2022 without reported visible changes. This is an owner-reported compatibility observation, not verified file-version metadata or independent losslessness evidence; the agent has not independently run SketchUp. SketchUp's versionless SKP behavior means that opening in both versions and the absence of a previous-version prompt do not identify the creation version.
- Owner-reported Windows check (2026-12-28): both SKP files opened in the owner's Windows GSketch 0.1.50, with slight visual distortion reported. This is an owner observation, not an independent geometry or visual-fidelity verification; it reinforces that lossless import remains unproven.
- **verification-deferred — independent visual/name inspection:** 12 owner-supplied screenshots have been received and inspected, but they are source-application references and UI-version evidence, not independent GLB-viewer proof. The environment has no `DISPLAY`/Wayland route, and Xvfb/xauth could not be installed because the Debian repositories were unreachable. **Owner:** م. بلال فضل — Arch. Bilal Fadhl. For a meaningful comparison, provide any additional close-ups and use the same camera view in SketchUp and an independent GLB viewer, recording only a non-sensitive result. This deferred item does not pass visual verification or G0.
- Source/permission records remain in `docs/execution/corpus-intake.csv`; usage is restricted to private testing. Public distribution requires separate rights review. The GLB files are derived private-test assets and need source, conversion-tool/settings, and rights metadata before any broader use.

## Next verification

Continue with the remaining uploads as they arrive; the latest Drive inventory still contained 29 files and had not shown the remaining projects. For each new file, download privately, verify Drive size/MD5 and local SHA-256, run lightweight GSketch/info checks, and add screenshot, source/rights, conversion, and completion metadata as available. Confirm per-project name/category and incomplete/rejected-client-concept status; do not infer these from filenames. `222 (1).skp` needs owner confirmation if it is a version of `personal-222`; no additional old/new SKP request is needed now.

For Revit, provide the RVT original and an IFC export with its version/setup; for other applications, provide the native file, screenshot, and conversion metadata. Obtain the owner GLB converter/version/settings and any additional close-ups, then compare the same camera view in SketchUp and an independent GLB viewer and record a non-sensitive result. Follow `docs/execution/corpus-format-intake.md` and `docs/execution/corpus-format-study.md` for the preliminary route under owner review: native originals first, GLB/IFC as documented derived inputs, and no mandatory DAE/FBX/OBJ/BLEND conversion on these probes. Continue with approved expectations, reference packs, and sample Manifests only after the required inputs are complete. Incomplete files and rejected client concepts must not automatically become approved expected-output references. AGT-0.04 and G0 remain incomplete.
