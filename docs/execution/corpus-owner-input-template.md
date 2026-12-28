# Corpus owner input template — private Phase 0

**Status:** fillable draft, not an approval. Fill one block per project and one asset-rights block per physical file. Unknown values must remain `PENDING`; do not infer them from filenames.

## Who does what?

| Owner (you) | Agent (me) |
|---|---|
| Confirm project names, categories, completeness, and version relationships. | Calculate SHA-256/size, verify Drive integrity, and run available GSketch checks. |
| Declare authorship/ownership and provide exact source/license/permission records. | Record the declaration without certifying legal ownership independently. |
| Approve expectations, reference packs, expected outputs, and sample selection. | Draft and validate records, Manifests, reference packs, and CI checks after approval. |
| Perform or document the same-camera visual review in SketchUp and an independent viewer. | Compare supplied results and record only non-sensitive outcomes; do not claim an independent visual pass from GSketch PDFs. |
| Provide Revit/IFC inputs if you choose the Revit route and approve the final phase gate. | Run Revit/IFC checks only when a suitable route exists; otherwise record `deferred`. |

## How to use this template

1. Fill it in the private Drive intake folder or send only non-sensitive fields in chat. **Do not attach private models or images in chat.**
2. You do not need to calculate SHA-256 or file sizes; I will calculate and verify them.
3. `APPROVED_FOR_PRIVATE_TEST` and `APPROVED_AS_CORPUS_SAMPLE` are separate decisions. Public distribution requires a separate approval.
4. A downloaded open-source sample still needs its exact source, author, license, and usage permission. A self-drawn project still needs an owner/authorship declaration.
5. For the smallest next step, fill Sections 1 and 4 for one project only; leave the other fields `PENDING`.

## 1. Project name, category, completeness, and version relationships

**Owner fills:**

```text
PROJECT_ID=PENDING
PROJECT_NAME_AR=PENDING
PROJECT_NAME_EN=PENDING
CATEGORY=architectural | interior | other | PENDING
COMPLETENESS=complete | incomplete | rejected_client_concept | PENDING
NATIVE_FILE_NAMES=PENDING
DERIVED_FILE_NAMES=PENDING
RELATED_PROJECT_IDS=PENDING
VERSION_RELATIONSHIP=original | old_version | new_version | duplicate | different_project | PENDING
RELATIONSHIP_NOTES=PENDING
APPROVED_FOR_PRIVATE_TEST=yes | no | PENDING
APPROVED_AS_CORPUS_SAMPLE=yes | no | PENDING
OWNER_DECLARATION_DATE=PENDING
OWNER_NOTES=PENDING
```

**Agent does:** verifies fingerprints and available parser checks, records the confirmed relationships, and does not count variants as independent samples until you confirm them.

## 2. Independent visual review and same-camera comparison

**Owner fills or performs in SketchUp and an independent GLB viewer:**

```text
PROJECT_ID=PENDING
SKETCHUP_VERSION=PENDING
CAMERA_OR_VIEW_NAME=PENDING
SKETCHUP_PRIVATE_REFERENCE=PENDING
GLB_VIEWER_NAME_AND_VERSION=PENDING
GLB_PRIVATE_REFERENCE=PENDING
GEOMETRY_COMPLETENESS=match | mismatch | unknown
MATERIALS_AND_ALPHA=match | mismatch | unknown
HIERARCHY_TAGS_SCENES=match | mismatch | unknown
VISUAL_RESULT=pass | fail | deferred
OWNER_NOTES=PENDING
```

If you do not want to share images, record the result and camera name without attachments. **Agent does:** records the non-sensitive result and keeps the review `deferred` until independent evidence exists. A GSketch PDF is not a substitute.

## 3. Approved expectations, reference packs, expected outputs, and Manifests

**Owner approves these expectations before outputs are accepted:**

```text
SAMPLE_ID=PENDING
PROJECT_ID=PENDING
EXPECTED_GEOMETRY=PENDING
EXPECTED_MATERIALS_AND_ALPHA=PENDING
EXPECTED_HIERARCHY_TAGS_SCENES=PENDING
EXPECTED_CUTLIST_AND_NAMES=PENDING
EXPECTED_UNITS_AXES=PENDING
REQUIRED_VIEWS=PENDING
ACCEPTANCE_THRESHOLDS=PENDING
REFERENCE_PACK_CONTENTS=PENDING
EXPECTED_OUTPUT_FORMAT=GLB | IFC | other | PENDING
EXPECTED_OUTPUT_REQUIREMENTS=PENDING
OWNER_APPROVAL_AND_DATE=PENDING
```

Expected outputs must come from your requirements, not merely from reusing the same converter and calling its output ground truth.

**Manifest JSON skeleton** — required fields follow `docs/schemas/manifest.schema.json`; replace every `PENDING` and populate `files` before approval:

```json
{
  "project_fingerprint": "PENDING",
  "cook_fingerprint": "PENDING",
  "settings_fingerprint": "PENDING",
  "files": [],
  "warnings": ["PENDING_OWNER_REVIEW"],
  "build_version": "PENDING",
  "dimensions": {},
  "color_profile": "PENDING"
}
```

**Output-pack JSON skeleton** — required fields follow `docs/schemas/output-pack.schema.json`:

```json
{
  "pack_id": "PENDING",
  "views": [],
  "variant_matrix": {},
  "profiles": [],
  "naming_pattern": "PENDING",
  "board_template": "PENDING",
  "include_schedules": false,
  "include_manifest": true
}
```

**Agent does:** drafts the pack and Manifest, calculates fingerprints, validates the JSON schemas, and keeps private media in `corpus/private/` or private Drive. Repository records contain only non-sensitive fingerprints/results.

## 4. Source, ownership, license, and usage-rights record

**Owner fills one block per physical asset:**

```text
ASSET_ID=PENDING
FILE_NAME=PENDING
PROJECT_ID=PENDING
SOURCE_TYPE=self_drawn | owner_supplied | open_source | downloaded_sample | other | PENDING
SOURCE_URL_OR_ORIGIN=PENDING
AUTHOR_OR_OWNER=PENDING
LICENSE_OR_PERMISSION=PENDING
LICENSE_URL_OR_TEXT_LOCATION=PENDING
ATTRIBUTION_REQUIRED=PENDING
USAGE_SCOPE=private test | internal use | public distribution
PRIVACY=private | open
DERIVED_FROM_ASSET_ID=PENDING
CONVERTER_VERSION_AND_SETTINGS=PENDING
OWNER_DECLARATION_DATE=PENDING
RIGHTS_REVIEW_STATUS=pending | approved_private | approved_public
PUBLIC_DISTRIBUTION_APPROVAL=pending | approved | denied
RIGHTS_NOTES=PENDING
```

**Agent does:** records the declaration and metadata, checks intake consistency, and does not independently certify legal ownership or grant public-distribution permission. Rejected client concepts and unresolved rights remain excluded from approved expected outputs.

## 5. Revit and IFC verification

**If you choose the Revit route, owner provides:**

```text
PROJECT_ID=PENDING
RVT_FILE_NAME=PENDING
REVIT_VERSION=PENDING
IFC_FILE_NAME=PENDING
IFC_VERSION=PENDING
IFC_EXPORT_SETTINGS=PENDING
REVIT_PRIVATE_REFERENCE=PENDING
IFC_VIEWER_NAME_AND_VERSION=PENDING
IMPORT_RESULT=pass | fail | deferred
GEOMETRY_MATERIALS_HIERARCHY_NOTES=PENDING
OWNER_APPROVAL_AND_DATE=PENDING
```

**Agent does:** runs import/validation only when a suitable Revit/IFC route is available; otherwise records `deferred`. An RVT signature check is not a Revit import test.

## 6. AGT-0.04 and G0 phase gate

**Owner confirms the sample set and any phase-end approval:**

```text
APPROVED_SAMPLE_COUNT=PENDING (required: 20–50 approved architectural/interior samples)
APPROVED_EXPECTATIONS_COMPLETE=yes | no | PENDING
REFERENCE_PACKS_COMPLETE=yes | no | PENDING
EXPECTED_OUTPUTS_COMPLETE=yes | no | PENDING
MANIFESTS_VALID=yes | no | PENDING
SOURCE_AND_RIGHTS_RECORDS_COMPLETE=yes | no | PENDING
PUBLIC_DISTRIBUTION_APPROVAL=pending | approved | denied
OPEN_BLOCKERS=PENDING
OWNER_PHASE_END_APPROVAL=pending | approved
```

**Agent does:** validates the evidence and CI, checks the remaining Phase 0 gates, and reports whether the gate is passed. G0 includes more than AGT-0.04. The owner/agents do not merge the phase PR automatically; merging requires the approved phase-end gate.

## Current relationship questions — metadata only

You can answer these without sending any files:

```text
RELATIONSHIP_222_1_TO_222=original | old_version | new_version | duplicate | different_project | PENDING
RELATIONSHIP_222_2_TO_222=original | old_version | new_version | duplicate | different_project | PENDING
AL_GHASEEL_IMAGE_REFERENCE_TO_AL_GHASEEL_RVT=yes | no | PENDING
RVT_TO_PROJECT_MAPPING=PENDING
```
