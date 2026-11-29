# Work package: BWM Illustrated print production

Authority: JD Longmire, 2026-11-29. Status: specification committed; execution planned. Governing [specification](print-production-specification.md) and [style guide](plate-style-guide.md).

| Work unit | Deliverable | Gate |
|---|---|---|
| 1 | Verify current PrestoPhoto product, paper, bleed, safe zones, cover and PDF requirements from primary vendor documentation | Record dated sources and resolve discrepancies |
| 2 | Inventory 18 active images, excluding archive; dimensions, format, checksum, native effective PPI and editorial status | All sources accounted for |
| 3 | Produce representative text-heavy pilot with proportional resize, ivory extension, PNG/sRGB and trim-safe layout | Owner visual acceptance; no glyph or layout changes |
| 4 | Batch normalize remaining interior plates and stage in Print-Ready-14x11/Plates | Exact dimensions, format, profile, content preservation, visual QA, remote readback and manifest |
| 5 | Sequence book, front matter, dividers and pagination; establish final page count | Owner sequence acceptance |
| 6 | Prepare cover with James D. (JD) Longmire using product-specific template; compile PDF | Preflight page boxes, margins, fonts, image quality, cover and vendor preview |
| 7 | Physical proof and acceptance | Separate purchase authorization; inspect readability, color, binding and trim before release |

Scope: reversible derivative creation only. No source deletion, purchase, public release or merge authorization inferred. Retain original files and transformation manifest. Record source and output hashes, dimensions, color profile, resampling and padding parameters, QA and Drive readback. Reject unintended changes. Low effective resolution requires explicit disposition; interpolation is not new detail. Existing generated raster text requires editorial verification against approved content; new production plates follow separate text-layer rule.

Bootstrap: EBCC-001 v1.0 retrieved; BWM README, AGENTS, MXM, mission/mind/morals/methods and work register reviewed. Connector reads/writes available. Local session scripts, CI, vendor verification and print pilot not run. Registered as WP-BWM-0038 in 04-work-packages/WP-BWM-0038-print-production/ on 2026-11-29, after collision checks against main and the open work (WP-BWM-0036 stands in PR #45; WP-BWM-0037 in PR #75).

Human-Curated, AI-Enabled (HCAE)

## Reconciliation note: text layer (2026-11-29, thinx-muse)

Reviewed against the existing raster proofs, and recorded here rather than waived: the style guide and production specification carry a text-layer rule (editable text separate from artwork) for production plates. The 18 filed plates are single-layer rasters with generated lettering, filed as concept prototypes under JD's recorded dispositions, four of them with recorded lettering defects (BWM-IL-015, two; BWM-IL-019, one; BWM-IL-020, one). For the existing plates the operative print gates are the editorial verification in work units 2 and 3 and the recorded defect census; the text-layer rule governs new production plates. No waiver is recorded. Applying the text-layer rule retroactively to the existing plates would require typeset rebuilds JD has previously rejected, and is a JD decision if ever proposed.
