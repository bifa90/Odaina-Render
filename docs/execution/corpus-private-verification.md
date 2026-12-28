# Private Corpus verification — 2026-12-28

Scope: two owner-declared personal project/student-lesson assets for **private testing only**. This is not a public-distribution rights review.

| Asset | File | Size (bytes) | SHA-256 | Download integrity | Local signature smoke check | SketchUp import |
|---|---|---:|---|---|---|---|
| `personal-222` | `222.skp` | 13360710 | `1e8065ee71c97beacde643fc5864341d7e9825cffe3e8311ecdf8ae0c18d69e4` | Size and MD5 matched Drive metadata | UTF-16LE BOM and `SketchUp Model` marker found in the first 4 KiB | Not run |
| `personal-2222` | `2222.skp` | 1784035 | `b38049020c0ce7e034dcfe79cdaa9e868383eb6e7e90c9647781866bc7727645` | Size and MD5 matched Drive metadata | UTF-16LE BOM and `SketchUp Model` marker found in the first 4 KiB | Not run |

## Verification limits

- The private files were downloaded to the ignored `corpus/private/` directory for local checks; no private media was added to Git.
- SHA-256 was calculated independently with the intake validator and `sha256sum`; the results matched. Downloaded sizes and MD5 checksums also matched Drive metadata.
- The signature check is only a lightweight content smoke check. It does **not** establish SketchUp file-version metadata, parse the model, verify geometry, or prove successful import.
- Block names **المستشفى** and **الفيلا الكلاسيك** are owner-confirmed metadata, not results of the signature check.
- File versions remain **unconfirmed**. The owner-reported SketchUp 2024 installation and absence of a previous-version prompt are observations, not verified file-version metadata.
- Source/permission records remain in `docs/execution/corpus-intake.csv`; usage is restricted to private testing. Public distribution requires separate rights review.

## Next verification

Open or import both files in SketchUp, record the actual file-version information and block names, and save a non-sensitive import/result report. Then continue with approved expectations, reference packs, and sample Manifests. AGT-0.04 and G0 remain incomplete.
