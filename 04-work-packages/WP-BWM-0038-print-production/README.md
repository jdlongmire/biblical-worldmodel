# WP-BWM-0038 - BWM Illustrated Print Production

Status: registered 2026-11-29; specification approved, execution planned
Owner: Principal Operator / BWM
Date opened: 2026-11-29

## Intent

Carry the 18 filed BWM Illustrated plates to a print-ready 14 x 11 inch landscape layflat hardcover: trim masters at 4200 x 3300 px (300 ppi target), vendor-verified bleed and cover templates, a compiled PDF, and a physical proof, without ever overwriting the canonical artwork.

## Inputs

- Print production specification: `../../bwm-illustrated/print-production-specification.md`
- Print production work package (work units and gates): `../../bwm-illustrated/print-production-work-package.md`
- Background remediation work package and its 2026-11-29 reconciliation: `../../bwm-illustrated/background-remediation-work-package.md`
- Plate style guide, sections 7 and 8 (color acceptance; print production): `../../bwm-illustrated/plate-style-guide.md`
- The plate register and companion records: `../../bwm-illustrated/illustrated-plates/`

## Lane assignments

Vendor verification, the pilot, batch normalization, and publication preparation sit with the thinx-gpt lane under JD's 2026-11-29 assignment. Repository filings, register upkeep, and reconciliation sit with the thinx-muse lane. Purchase of the physical proof requires separate JD authorization.

## Recorded limitations and gates

- Effective resolution: the filed day plates are 1448 x 1086 composition masters; the 4200 x 3300 trim target is a 2.9x upscale. Effective source PPI is recorded per plate in the work unit 2 inventory; interpolation is not new detail.
- Text layer: the existing plates are single-layer rasters with generated lettering under recorded dispositions, four with recorded lettering defects (BWM-IL-015 x2, BWM-IL-019, BWM-IL-020). The text-layer rule governs new production plates and is not waived for the existing set; see the reconciliation note in the print production work package.
- Bleed and cover templates are provisional until the exact PrestoPhoto product template is verified in work unit 1.
- Cover: the published cover stands (cosmic frontispiece, 1536 x 1147). Adoption of any new cover file for print is JD's explicit call.

## Registration note

Allocated WP-BWM-0038 on 2026-11-29 after collision checks against main and the open work: WP-BWM-0036 stands in PR #45 and WP-BWM-0037 in PR #75; no print production package existed. This package integrates the programme-local print production documents filed under `bwm-illustrated/` rather than duplicating them.

Human-Curated, AI-Enabled (HCAE)
