# Reference structure

This document records the intended module boundaries for the foundation workspace. It does not authorize product implementation before G0.

```text
crates/
  odaina-core/
    src/
      lib.rs
```

Planned boundaries after G0:

- `core/domain/ids`: identities, units, axes, versions and schemas.
- `importers`: format adapters and loss reports.
- `metadata`: sidecar project metadata.
- `cook`: deterministic cooking, optimization, LOD and manifests.
- `scene/blocks`: scene tree and block library.
- `views/diagrams`: cameras and visual diagrams.
- `materials` and `lighting`: material and lighting data.
- `renderer`: wgpu backend behind an internal interface.
- `post/output`: profiles, output packs, manifests and preflight.
- `ui/commands/i18n`: commands, UI resources and RTL.
- `platform/diagnostics`: capabilities, budgets, tasks and logs.

External libraries must remain behind an adapter in their owning module, with source and license inventory.
