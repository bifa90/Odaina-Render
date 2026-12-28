# Private Corpus verification — 2026-12-28

Scope: two owner-declared personal project/student-lesson assets for **private testing only**. This is not a public-distribution rights review.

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

## Verification limits

- GSketch is an independent application, not SketchUp. Successful GSketch parsing and `.gsk` export verify that GSketch can read and re-export these files; they do **not** prove SketchUp import, visual fidelity, or lossless geometry.
- The owner-confirmed Arabic block names **المستشفى** and **الفيلا الكلاسيك** were not found as strings in the GSketch `info` JSON, including after Unicode normalization. This does not disprove the owner-confirmed metadata, but GSketch did not independently verify those names; GUI/name inspection remains if required.
- Neither GSketch `info` JSON contained an SKP version field. File versions remain **unconfirmed**. The owner-reported SketchUp 2024 installation and absence of a previous-version prompt are observations, not verified file-version metadata.
- Source/permission records remain in `docs/execution/corpus-intake.csv`; usage is restricted to private testing. Public distribution requires separate rights review.

## Next verification

If name or visual verification is required, inspect the models in the GSketch GUI and record only non-sensitive results, or perform a separate approved visual/geometry comparison. A Blender/GLB conversion is not needed for the successful GSketch parse check and would be a separate interoperability path. Continue with approved expectations, reference packs, and sample Manifests only after the required inputs are complete. AGT-0.04 and G0 remain incomplete.
