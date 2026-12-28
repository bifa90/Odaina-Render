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

## Additional non-GUI checks

For both original and roundtrip models, `gsketch cutlist ... --json` exited successfully and the parsed JSON was exactly equal. PDF export also exited successfully for both versions of each model; each PDF had a valid header/EOF and one page. The differing PDF page-content stream matched after normalizing the scratch `-roundtrip` filename suffix, and the streams also matched after removing text objects. The PDFs were not byte-identical because of that embedded scratch filename; this is not a pixel-level screenshot comparison.

| Asset | Cutlist JSON original vs roundtrip | PDF pages original / roundtrip | PDF content-stream comparison |
|---|---|---:|---|
| `personal-222` | Exact match | 1 / 1 | Matched after scratch-filename normalization |
| `personal-2222` | Exact match | 1 / 1 | Matched after scratch-filename normalization |

## Verification limits

- GSketch is an independent application, not SketchUp. Successful GSketch parsing, `.gsk` export, cutlist comparison, and PDF generation verify GSketch interoperability; they do **not** prove SketchUp import, lossless geometry, or pixel-perfect visual fidelity.
- The owner-confirmed Arabic block names **المستشفى** and **الفيلا الكلاسيك** were not found in the tested GSketch JSON or in UTF-8/UTF-16LE/UTF-16BE byte searches of the original SKP, roundtrip `.gsk`, and PDF files. Compression or encoding may explain this; it does not disprove the owner-confirmed metadata, but the names were not independently verified.
- Neither GSketch `info` JSON contained an SKP version field. File versions remain **unconfirmed**. The owner-reported SketchUp 2024 installation and absence of a previous-version prompt are observations, not verified file-version metadata.
- Owner-reported Windows check (2026-12-28): both SKP files opened in the owner's Windows GSketch 0.1.50, with slight visual distortion reported. This is an owner observation, not an independent geometry or visual-fidelity verification; it reinforces that lossless import remains unproven.
- **verification-deferred — GUI screenshot and name inspection:** the environment has no `DISPLAY` or Wayland display, and Xvfb/xauth could not be installed because the Debian repositories were unreachable. **Owner:** م. بلال فضل — Arch. Bilal Fadhl. **Next step:** run the GSketch GUI/screenshot check on a machine with a display and record only a non-sensitive result. If distortion investigation is needed, an owner-supplied GLB may be used as a separate derived private-test asset with source, conversion-tool/settings, and rights metadata. This deferred item does not pass visual verification or G0.
- Source/permission records remain in `docs/execution/corpus-intake.csv`; usage is restricted to private testing. Public distribution requires separate rights review.

## Next verification

Complete the deferred GUI name/visual check or obtain an approved alternative, and record actual file-version information if available. If the owner wants to investigate the reported distortion, a Blender/GLB conversion can provide a separate interoperability comparison, but it must include source, conversion-tool/settings, and usage-rights metadata and must not be treated as proof of losslessness. Continue with approved expectations, reference packs, and sample Manifests only after the required inputs are complete. AGT-0.04 and G0 remain incomplete.
