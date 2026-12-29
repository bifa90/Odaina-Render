# Private Corpus verification — 2026-12-28

Scope: owner-declared assets for **private testing/development**: 21 SKP files, three RVT files, two derived GLB test assets, three standalone IFC candidates registered as owner-documented private-test samples with owner-confirmed self-conversion and private testing/development authorization; independent Revit/visual/public-rights review pending; 14 private supporting/identity images (13 screenshots plus the `images.jpg` identity reference), and a two-sample six-format scratch study. The owner asserts full ownership of approximately 20 projects, mostly SKP, including personal/student-teaching work, rejected client concepts for which the owner says the client has a different version and no rights, and unfinished projects. This aggregate statement is not independent legal verification or public-distribution clearance; per-file categories and completeness require metadata. The owner reports that the upload is complete; the later Drive inventory contained 46 files including the three IFC entries, and the subsequent private upload of the owner-clarified `images.jpg` identity reference brought the current inventory to 47 files. This is not an AGT-0.04/G0 completion claim.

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

## Earlier owner-declared SKP batch — 2026-12-28

At the earlier Drive inventory, folder `11tvb3WALwVZvrjeNJy6WKbSh9CIS1LRr` contained 29 files: 11 SKP files in total (the two initial files plus nine new arrivals), two GLBs, 12 screenshots, three intake documents, and the GSketch archive. Only the nine new SKP files in that earlier batch were downloaded and checked. The files were moved from the temporary connector destination to the ignored `corpus/private/` directory; no private media was added to Git.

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

## Final owner-declared batch — completed upload, 2026-12-28

The completed-upload Drive inventory contained **43 files**: 21 SKP, three RVT, two GLB, 13 images, three intake documents, and the GSketch archive. Fourteen files were newly received in this final batch: ten SKP, three RVT, and `الغسيل.jpg`. They were downloaded privately and moved to `corpus/private/` (the image to `corpus/private/screenshots/`). No private media was added to Git.

Each new file matched the Drive-reported byte size and MD5 checksum. SHA-256 was calculated independently after download. All 26 model files now have distinct SHA-256 fingerprints; this does not establish that they represent distinct projects, because filename variants and relationships still require owner confirmation.

| Asset | File | Size (bytes) | Local SHA-256 | Verification scope |
|---|---|---:|---|---|
| `personal-222-copy-2` | `222 (2).skp` | 1730079 | `403a2f2629abd9a9808f2fc35d7ecae3dd38330a155fdd0915e0099f68a40fa7` | Drive size/MD5 matched; SKP signature, GSketch info/cutlist, and PDF passed |
| `personal-eee` | `eee.skp` | 5168532 | `2a32410eba1a2d8f11b9eae3750a59851bb42650a1cc464b4911bf3ed85c5e17` | Drive size/MD5 matched; SKP signature, GSketch info/cutlist, and PDF passed |
| `personal-lumion7` | `lumion7.skp` | 7953540 | `f1fca63d1097fa417898e3e43f8636ed48f7d0882c6b45440ac7bd672687ac6c` | Drive size/MD5 matched; SKP signature, GSketch info/cutlist, and PDF passed |
| `personal-render` | `render.skp` | 16851480 | `347b549689a8cd3cd2b4c21ceb2991e5ea76b0fa23295eba9b6023f1c3817bd4` | Drive size/MD5 matched; SKP signature, GSketch info/cutlist, and PDF passed |
| `personal-untitled` | `Untitled.skp` | 12446048 | `ec4e4667ab298b80257bfbd0bbfad64c95ec6f4a996cf33c0ec56e4eb773f98e` | Drive size/MD5 matched; SKP signature, GSketch info/cutlist, and PDF passed |
| `personal-osama-al-turki-rvt` | `اسامة التركي.rvt` | 6823936 | `51bccd495f714d157fa4338037b05d048d1b0df9045dc35163bf63fdd8854f2b` | Drive size/MD5 matched; OLE compound-file signature only; Revit not run |
| `personal-al-jadid` | `الجديد.skp` | 1961629 | `4ee0e1d5e268f59db405f16893f31f49b02621b1fd4d8edcb4dc56af7acd8970` | Drive size/MD5 matched; SKP signature, GSketch info/cutlist, and PDF passed |
| `personal-al-shaibani` | `الشيباني.skp` | 808294 | `bbf2346248ed60767b9d89a56d32a7d57ed35dcb7d45eb11e64972393633f8aa` | Drive size/MD5 matched; SKP signature, GSketch info/cutlist, and PDF passed |
| `personal-al-ghaseel-rvt` | `الغسيل.rvt` | 15585280 | `e8be9ad70bc45da430062e6a02fa0bf2da9b3276d7380a605780582fa3a86e01` | Drive size/MD5 matched; OLE compound-file signature only; Revit not run |
| `personal-al-wajhat-kharijiya` | `الواجهات الخارحية.skp` | 557784 | `27ebb246fb1c14657e3a13a29dcb071d621e758503cca03f201b81fc2bcf4127` | Drive size/MD5 matched; SKP signature, GSketch info/cutlist, and PDF passed |
| `personal-al-wajha` | `الواجهة.skp` | 5675930 | `4eeeee4ae8a0a9ebc572364c9378b15b0a17395d93b2d31d749f0b31c55e66c9` | Drive size/MD5 matched; SKP signature, GSketch info/cutlist, and PDF passed |
| `personal-malayzia-station` | `محطة ماليزيا.skp` | 3052474 | `afa45c36870c773642c7880976e56857d4f78a5199439a56c73ae46b4475cc3c` | Drive size/MD5 matched; SKP signature, GSketch info/cutlist, and PDF passed |
| `personal-al-mustashfa-ahsani-rvt` | `مشرروع المستشفى الاحساني.rvt` | 19992576 | `38e7758169885bf0c3f8d0b80523946ebac277b529f4b08fbb8ff1768ab9fa75` | Drive size/MD5 matched; OLE compound-file signature only; Revit not run |
| private image | `screenshots/الغسيل.jpg` | 1860201 | `c0b639cbdd00043d9f6777b55a6b44b5165e58bfa24581bc386ca22b30661916` | Drive size/MD5 matched; owner-confirmed isometric block reference for `الغسيل.rvt`; not independent visual verification |

`222 (2).skp` is not byte-identical to `personal-222` or `personal-222-copy-1`; its possible relationship to either is unconfirmed. The owner subsequently confirmed that `الغسيل.jpg` is an isometric block reference for `الغسيل.rvt`; this establishes the owner-declared reference relationship only, not Revit import, IFC correspondence, completeness, or visual fidelity. The owner also clarified that `images.jpg` is an identity-only reference for the Al-Ashrafiya mosque minaret/program identity and is not a Corpus sample. No per-file project category or completeness status was inferred from filenames.

### Final-batch GSketch smoke checks

GSketch 0.1.50 successfully parsed all ten new SKP files with `info --json` and `cutlist --json`, and each produced a one-page scaled PDF drawing. Raw JSON, PDFs, raster previews, and temporary exports remain in `/tmp/odaina-final-intake/`, outside Git. These checks do not establish SketchUp import, visual completeness, or approved expected output.

| Asset | Faces reported by GSketch | Groups | Cut-list rows | Scenes | PDF drawing |
|---|---:|---:|---:|---:|---|
| `personal-222-copy-2` | 8194 | 38 | 19 | 0 | 1 page |
| `personal-eee` | 295644 | 27 | 17 | 0 | 1 page |
| `personal-lumion7` | 82086 | 2 | 8 | 0 | 1 page |
| `personal-render` | 201267 | 142 | 130 | 0 | 1 page |
| `personal-untitled` | 19530 | 30 | 12 | 0 | 1 page |
| `personal-al-jadid` | 29028 | 7 | 9 | 0 | 1 page |
| `personal-al-shaibani` | 12241 | 1 | 16 | 0 | 1 page |
| `personal-al-wajhat-kharijiya` | 13942 | 7 | 12 | 0 | 1 page |
| `personal-al-wajha` | 27526 | 66 | 34 | 6 | 1 page |
| `personal-malayzia-station` | 6198 | 55 | 28 | 0 | 1 page |

GSketch `info.faces` must not be equated with Assimp triangle counts. The preview drawings show some distant, sparse, or visually incomplete layouts; no file was rejected solely on this preliminary rendering. All final-batch files remain **pending project-owner review of visual completeness and approved expectations**. The three RVT files were not imported in Revit, and no IFC export or Revit version verification was run.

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

## Metadata reconciliation — user-confirmed 2026-12-28

The attached semicolon-delimited `assets.csv` was reconciled without overwriting the canonical CSV with blank fields. All 24 attachment rows matched existing canonical records by `file_name` and SHA-256. The reconciliation filled 144 blank optional fields from existing canonical suggestions, normalized 15 differing asset IDs, and added the two existing canonical GLB records (`222.glb` and `2222.glb`). The resulting 26-row proposal matched the existing canonical records semantically and passed local validation. This was metadata-only reconciliation, not owner rights certification, project approval, or public-distribution permission. The three subsequent IFC candidate records also have distinct SHA-256 values; all 29 intake records have unique asset IDs, filenames, and fingerprints.

## Additional standalone IFC candidates — 2026-12-28

The later Drive inventory first contained **46 files**, adding three IFC entries to the earlier 43-file inventory; the subsequent private upload of `images.jpg` brought the current inventory to **47 files**. These files were downloaded privately and restored to ignored `corpus/private/` storage. Each local file matched the current Drive-reported byte size and MD5 checksum; SHA-256 was calculated independently. Following the owner’s delegation and subsequent declaration of ownership, they were added to `docs/execution/corpus-intake.csv` as three owner-documented private-test sample records, bringing the intake to **29 records**. The owner confirmed that each IFC was self-converted from its corresponding RVT using program version 2026. Their presence in Drive, registration, and the owner declaration do not make them approved expected outputs or public-distribution assets.

All three files have a STEP `ISO-10303-21` header and footer and were opened successfully with **IfcOpenShell 0.9.0.post1**. The geometry probe triangulated products with representations and recorded aggregate counts only; it did not create repository artifacts or disclose project content.

| File | Size (bytes) | Local SHA-256 | IFC schema reported by IfcOpenShell | Products | Products with representations | Geometry elements / triangles |
|---|---:|---|---|---:|---:|---:|
| `اسامة التركي.ifc` | 1202104 | `c4177722ab6e0989105229666ecdc1a4589aa4024a7a65a8162ce4159add9233` | `IFC4X3` (header declares `IFC4X3_ADD2`) | 66 | 53 | 53 / 27,666 |
| `الغسيل.ifc` | 14240998 | `50f811e8edef0d6630612e74d8f353ec284cf8b59ae1b95e0aeae2116dbabb77` | `IFC4` | 1,794 | 1,771 | 1,763 / 592,482 |
| `مشرروع المستشفى الاحساني.ifc` | 10235781 | `b2cdca1aa1ff4db7935a1601af8da3792d93ab245e3d2e52b5f212da9ca074b8` | `IFC2X3` | 4,610 | 4,472 | 4,471 / 422,106 |

The geometry probe completed without a reported exception for all three files. It did not produce a visual-completeness or fidelity pass, and the agent did not import the RVT originals in Revit. The owner has now confirmed the native/derived relationships and self-conversion using program version 2026, and authorized private testing/development use. Independent Revit/visual review and public rights review remain pending. Registration and the owner declaration are not approval for public distribution or approved expected outputs.

## Verification limits

- GSketch is an independent application, not SketchUp. Successful GSketch parsing, `.gsk` export, cutlist comparison, and PDF generation verify GSketch interoperability; they do **not** prove SketchUp import, lossless geometry, or pixel-perfect visual fidelity. The GLB findings above also do not pass visual verification.
- The owner-confirmed Arabic block names **المستشفى** and **الفيلا الكلاسيك** were not found in the tested GSketch JSON or in UTF-8/UTF-16LE/UTF-16BE byte searches of the original SKP, roundtrip `.gsk`, and PDF files. Compression or encoding may explain this; it does not disprove the owner-confirmed metadata, but the names were not independently verified. The confirmed names were also not found in the tested GLB node/mesh/material name fields.
- Neither GSketch `info` JSON contained an SKP version field. File versions remain **unconfirmed**. The owner reports opening and saving both SKPs in SketchUp 2024 and SketchUp 2022 without reported visible changes. This is an owner-reported compatibility observation, not verified file-version metadata or independent losslessness evidence; the agent has not independently run SketchUp. SketchUp's versionless SKP behavior means that opening in both versions and the absence of a previous-version prompt do not identify the creation version.
- Owner-reported Windows check (2026-12-28): both SKP files opened in the owner's Windows GSketch 0.1.50, with slight visual distortion reported. This is an owner observation, not an independent geometry or visual-fidelity verification; it reinforces that lossless import remains unproven.
- **visual review — historical limited proxy record; direct native gate deferred:** Historical reference packs record owner-provided multi-angle SketchUp 2022/2024 screenshots for `222.skp` and `2222.skp`, not SKP creation-version proof or independent GLB-viewer proof. `images.jpg` is identity-only for the Al-Ashrafiya mosque minaret/program identity and is excluded from Corpus samples. `الغسيل.jpg` is an owner-confirmed isometric block reference for `الغسيل.rvt`, not independent Revit/IFC/visual verification. The earlier same-camera neutral STL-proxy/GLB review and diagnostic pixel differences are recorded in `docs/execution/private-drafts/visual-review.md`, but the current workspace has no `corpus/private/review/` or `corpus/private/screenshots/`; those previews and screenshots were not restored or rechecked. GSketch's GUI screenshot attempt could not open without `DISPLAY`; direct native-SKP visual equivalence remains `verification-deferred`. No additional full screenshot set is requested at this step. This review does not pass visual verification or G0.
- The three final-batch RVT files received only OLE signature and integrity checks. The agent did not run Revit import, file-version verification, or IFC export. The owner has confirmed the corresponding IFC relationships and self-conversion using program version 2026; the three standalone IFC files received STEP, IfcOpenShell, and geometry smoke checks, but independent Revit/visual validation and public-rights approval remain unestablished.
- Source/permission records remain in `docs/execution/corpus-intake.csv`; usage is restricted to private testing, with private testing/development additionally authorized for the three declared RVT/IFC pairs. Public distribution requires separate rights review. The GLB files are derived private-test assets and need source, conversion-tool/settings, and rights metadata before any broader use.

## Private draft reference and output metadata — 2026-12-28

- Restored the four existing models (`222.skp`, `222.glb`, `2222.skp`, `2222.glb`) from private Drive storage. The four model SHA-256/size values matched `docs/execution/corpus-intake.csv`. No private media was added to Git.
- Historical reference packs record twelve screenshot references and their fingerprints. The current workspace does not contain `corpus/private/screenshots/`; those screenshots were not restored or rechecked in this session. The historical UI captures identify SketchUp 2024 `24.0.553` and SketchUp Pro 2022 `22.0.354` for the two samples, but are application-version evidence only, not SKP creation versions or GLB visual-equivalence proof.
- Created private-draft expectations and metadata reference packs for `personal-222` and `personal-2222` under `docs/execution/private-drafts/`, with schema-valid `manifest.draft.json` and `output-pack.draft.json` planning records. The manifests have `files: []`, no Cook was performed, and no rendered Output Pack was produced. ADR-F-12 remains unchanged.
- **historical limited proxy/GLB review record:** the earlier record says GSketch 0.1.50 exported STL proxies and Three.js r188/headless Chromium rendered each proxy and GLB with neutral materials and the same orthographic camera per pair. The current workspace does not contain the six preview PNGs, exact camera parameters, or `corpus/private/review/`; they were not restored or rechecked. The non-sensitive historical method and observations are in `docs/execution/private-drafts/visual-review.md`. The neutral proxy review does not compare materials, textures, scene semantics, or the exact owner camera.
- **verification-deferred — direct native-SKP/GLB visual equivalence:** the GSketch GUI screenshot command was attempted but could not open without `DISPLAY`; direct native-SKP rendering was not available. The historical STL-proxy record does not close this gate. Owner review and direct native-SKP rendering remain pending if required for the final visual gate. No new full screenshot set is requested. This deferred item does not pass visual verification or G0.

## Next verification

The owner reports that the upload is complete; proceed with per-project review rather than requesting more uploads now. Confirm each project's name/category, native/derived relationships, and incomplete/rejected-client-concept status; do not infer these from filenames. `222 (1).skp` and `222 (2).skp` need owner confirmation if they are versions of `personal-222`; their distinct hashes do not by themselves prove independent projects.

For the three standalone IFC candidates, the owner has confirmed ownership, native/derived relationships, self-conversion using program version 2026, and private testing/development authorization; do not request another full form for those declarations. Independent Revit/visual verification and public rights review remain separate gates, and their IfcOpenShell checks do not establish visual fidelity. For other applications, use the existing native file, screenshot, and conversion metadata rather than requesting another full form or upload unless a specific missing input is needed. Obtain the owner GLB converter/version/settings; review the historical agent-generated STL-proxy/GLB review record (the referenced previews are absent and were not rechecked) and record owner review without requesting a full new screenshot set. Direct native-SKP visual review remains a separate deferred gate. Future candidate sources may be self-drawn or open-source projects, preferably globally famous projects or historical buildings from Taiz for project naming; these are candidate sources only and require the same source, license, and rights review. Follow `docs/execution/corpus-format-intake.md` and `docs/execution/corpus-format-study.md` for the preliminary route under owner review: native originals first, GLB/IFC as documented derived inputs, and no mandatory DAE/FBX/OBJ/BLEND conversion on these probes. Continue with approved expectations, reference packs, and sample Manifests only after the required inputs are complete. Incomplete files and rejected client concepts must not automatically become approved expected-output references. AGT-0.04 and G0 remain incomplete.
