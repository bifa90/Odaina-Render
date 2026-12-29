# Corpus intake reconciliation — 2026-12-28

**Status:** `PRIVATE_TEST_INTAKE_RECONCILED; OWNER_APPROVAL_AND_VISUAL_GATES_REMAIN_OPEN` — the downloaded Drive register is the binding classification source. No owner approval, AGT-0.04 closure, public distribution, Cook result, Output Pack, or G0 pass is inferred from this reconciliation.

## Binding sources and integrity

Google Drive records were downloaded raw and retained only in ignored `corpus/private/drive/` storage. No Drive document or model bytes are added to Git.

| Source | Size | SHA-256 | Reconciliation |
|---|---:|---|---|
| Drive `asset-intake.csv` | 21,642 bytes | `3bc8535f6207064adecd1d7faf162a2175501fd1965b1e82800b5dcd678b55b4` | Byte-identical to `docs/execution/corpus-intake.csv`; 29 model-file records |
| Drive `CORPUS-INTAKE.md` | 4,909 bytes | `e34dae0f253147253865f399ca0c41f8cef3d75be76b7cd30946f939a627569a` | Identifies the repository intake, verification, draft-sample, and selection documents |
| Drive `VALIDATION.md` | 3,510 bytes | `4e11d0a103cdab887417650fe898a49c15bbd070bb0467c9671ae2897fad8b50` | Historical validation/status record; it does not independently grant rights or public approval |

The local attachment `/tmp/arena-coding-uploads/assets.csv` (24 rows, 3,005 bytes, SHA-256 `8f8c00341371665371e046e7f0588b3a0d046a8f73eb1f48b742162c7bc5a3d8`) has a different hash and is **not** the binding register. It did not overwrite canonical rights fields.

## Classification for the two selected samples

| Asset IDs | Drive/repository classification | Rights and use | Review state |
|---|---|---|---|
| `personal-222` (`222.skp`) | Owner-declared personal project/student lesson; native SKP source; `private test` | Owner declaration, not independent legal verification; public distribution not approved | Private draft candidate only; direct native/GLB/material/color equivalence and owner review remain open |
| `personal-222-glb` (`222.glb`) | Derived comparison input linked to `personal-222`; not an independent project | Same private-test scope; converter version/settings remain incomplete | Derived diagnostic input only; not an approved final format or expected output |
| `personal-2222` (`2222.skp`) | Owner-declared personal project/student lesson; native SKP source; `private test` | Same private-test scope and limitations | Private draft candidate only; direct native/GLB/material/color equivalence and owner review remain open |
| `personal-2222-glb` (`2222.glb`) | Derived comparison input linked to `personal-2222`; not an independent project | Same private-test scope; converter version/settings remain incomplete | Derived diagnostic input only; not an approved final format or expected output |

The detailed selection fields are in [`corpus-sample-selection.csv`](corpus-sample-selection.csv); canonical source/usage/fingerprint fields remain in [`corpus-intake.csv`](corpus-intake.csv). All other intake rows and their classifications/exclusions are unchanged.

## Approval and evidence boundary

The ten per-sample JSON drafts remain private, unapproved metadata. The ten JSON files were restored byte-for-byte from `/tmp/odaina-private-drafts-before-owner-approval`; their statuses still say `NOT_OWNER_APPROVED`/`NOT_APPROVED`. A previously assistant-written `owner-approval.json` and later closure wording were not supported by a visible user directive and have been removed from the workspace; they are not used as evidence.

The four native/owner GLB files were restored and matched their intake SHA-256/size records. The current workspace does not contain `corpus/private/screenshots/` or `corpus/private/review/`; those historical image/preview references were not restored or rechecked in this session.

See [`openskp-loss-report.md`](openskp-loss-report.md) for the transform-aware OpenSKP geometry/material/color comparison and its remaining G1 checks.
