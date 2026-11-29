# BWM Illustrated print-production specification

Status: owner-approved direction, 2026-11-29; vendor technical gates pending.
Author credit: James D. (JD) Longmire.

## Baseline
- Reference provider: PrestoPhoto; 14 x 11 inch landscape layflat hardcover, preferred Hinged Velvet 180 paper, subject to current product availability and template confirmation.
- Trim master: 4200 x 3300 pixels, 14:11, target 300 PPI, opaque lossless PNG, embedded sRGB profile.
- Proposed bleed: 0.125 inch each edge; provisional production canvas 4275 x 3375 pixels (14.25 x 11.25 inches). Confirm against exact selected product before PDF export. Binding safe zones, cover/spine/wrap, PDF page boxes, page count and upload limits are vendor-specific gates.
- Canonical artwork remains vendor-independent; print derivatives never overwrite it. Preserve original text, illustrations, geometry and borders. Use proportional high-quality resampling and matching parchment canvas extension; no stretching, destructive crop or generative text reconstruction. Upsampling does not increase native detail; record effective source PPI and inspect text at print scale.
- Neutral ivory reference: approved dinosaur v2, sampled target #F7E9D6; retain restrained sepia and watercolor. Correct residual color only where needed; protect ink and illustration. Existing raster proofs remain subject to style guide text-layer and editorial acceptance requirements.
- Cover is separate from interior pages; author credit as above. Use exact vendor cover template after page count and binding are fixed.
- Future plates compose to 14:11 with adequate safe margins; retain editable text and art masters per style guide.

## Storage and pipeline
Owner's canonical Drive collection -> Print-Ready-14x11/Plates, Cover, Publication-PDF. Archive untouched. Private Drive identifiers remain outside public Git. Inventory 18 active images (11 PNG, 7 JPEG) as of 2026-11-29, including cover; re-inventory at execution.
Compile approved sequence, front matter, dividers and pagination into PDF with embedded fonts where applicable, correct page boxes and no unintended compression. Vendor preview and physical proof precede production approval. No purchase authorized.

Reference: https://www.prestophoto.com/help/14x11%2BSeamless%2BLayflat%2BPhoto%2BBook (current product details to be verified in WP).

Human-Curated, AI-Enabled (HCAE)
