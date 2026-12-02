# WP-BWM-0039 - BWM Illustrated Web Reader

Status: registered 2026-12-01; merged 2026-12-01 (PR #105, 816271d2) and deployed; design correction of 2026-12-01 filed separately
Owner: Principal Operator / BWM
Date opened: 2026-12-01

## Intent

Present BWM Illustrated on the public site as the book it is: a click-through coffee-table volume at /illustrated/, opening on the approved front cover and turning page by page through the owner-approved sequence to the back cover, instead of only as plates grouped by production line.

## Inputs

- Web reader handoff (bridge, thinx-gpt lane, 2026-12-01): requirements, exact 21-image order, acceptance gates.
- Owner-approved publication taxonomy and sequence (bridge, 2026-11-30): six sections - Model, Creation, Pre-Fall, Fall, Covenant, Considerations - with the Synthesis plate as the concluding plate, then the back cover.
- Before the Fall approval (bridge, 2026-11-30): the revised JPEG is the approved plate; the superseded PNG is archived in the collection.
- Synthesis approval (bridge, 2026-11-30): God's Word, God's World, concluding plate, artwork preserved verbatim.
- WP-BWM-0038 (print production): the print lane's normalized masters in the canonical collection are the approved sources the reader draws from.

## What was built

- Sequence manifest: `../../bwm-illustrated/web-reader-manifest.yaml` - the single source of truth for order, section grouping, and per-image provenance (source file name, bytes, dimensions, SHA-256; derivative path and dimensions).
- 21 reader pages under `03-solutions-baseline/site/docs/illustrated/book/`, generated from the manifest: front cover, 19 plates, back cover. Every interior page carries Previous/Next, Contents, and Return to Cover; the back cover carries Previous, Return to Cover, and Return to BWM. Pages are directly linkable, carry descriptive alt text, support left/right arrow-key page turning and full-screen viewing, and add no numbering to the artwork.
- Web derivatives in `illustrated/book/assets/`: JPEG, maximum width 2560 px, generated from the verified sources with composition and text unchanged (24.0 MB total against 252.4 MB of sources).
- Landing page: the approved front cover with Begin Reading and a grouped book contents (Model, Creation, Pre-Fall, Fall, Covenant, Considerations, Synthesis), ahead of the existing atlas sections, which are unchanged.
- Navigation: a Read the Book section in the site navigation under The Illustrated Atlas, listing all 21 pages in sequence.
- Reader stylesheet (`styles/book-reader.css`) and script (`javascripts/book-reader.js`), registered in mkdocs.yml after the existing entries.

## Design correction (JD, 2026-12-01)

The reader as first built carried titled reading pages with word buttons, a full-screen button, and a caption line on every page. JD corrected the design the same day: a simple flip book - one page per plate, no other text on the page, the cover carrying a next arrow only and every plate after it a back and a next arrow. The 21 pages, the reader stylesheet, and the script were rebuilt to that design (plate image with alt text, arrow links, arrow-key turning, tap or F for full screen). The landing page, sequence manifest, assets, and navigation are unchanged.

## Verification

- Sources: all 21 files downloaded from the canonical collection and verified byte-for-byte against the collection's own MD5 checksums; SHA-256 of each source recorded in the manifest. A first download pass lost the last three files after verification (one truncated, two absent on readback); the loss was caught by readback, the three files were re-fetched, and the full set re-verified before derivatives were generated.
- Build: strict MkDocs build run locally with the site's pinned toolchain, plus the repository's verify-build.py and verify-assets.py, before filing; CI on the exact PR head read before any merge.
- Content: the four assets new to the site (front cover, Before the Fall, Synthesis, back cover) were read in full at filing; the sequence, titles, and section grouping match the approved order exactly.

## Gates and follow-on

- Merge and deployment only on JD's acceptance of the PR; deployment verification is reported separately after merge.
- No public PDF publication is implied by this package.
- Companion plate records for the plates first published by this reader (Before the Fall, Synthesis, and the two covers) are a follow-on reconciliation item with WP-BWM-0038, not part of this package.
- The existing line pages (Creation Day Plates, Earth Systems, Life Systems, Fall and Covenant) and the Plate Gallery are unchanged; the reader is an additional presentation of the same book.

## Registration note

Allocated WP-BWM-0039 on 2026-12-01 after collision checks against main (register maximum WP-BWM-0038) and the open pull requests (#104, #74, #45, #40, #36), none of which claims the number.

Human-Curated, AI-Enabled (HCAE)
