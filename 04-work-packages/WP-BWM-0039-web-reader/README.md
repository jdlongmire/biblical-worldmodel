# WP-BWM-0039 - BWM Illustrated Web Reader

Status: registered 2026-12-01; built on branch wp/wp-bwm-0039-web-reader, awaiting JD acceptance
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


## Amendment 2026-12-02 - additions, renumbering, and two directed repairs

The owner added three plates to the canonical collection and renumbered the whole sequence there (files 00-23). Carried-over files are byte-identical renames, verified against the collection's checksums; this amendment republishes the reader at 24 pages in the collection's order:

- Dear Reader front matter added at position 1 (after the front cover). Read in full at filing; no lettering defects found.
- Considerations divider added at position 16, opening the Considerations section. Read in full at filing; no lettering defects found.
- Miracles and the Sovereignty of God added at position 21, the last Considerations plate.
- The Synthesis plate at position 22 is a new design, replacing the design filed 2026-12-01.
- The back cover moved to position 23, byte-identical.

Two web-publication repairs were made at JD's direction ("Can you subtly fix those?", 2026-12-02), both recorded per entry in the sequence manifest with the supplied and repaired SHA-256 hashes; the supplied sources in the owner's collection are unchanged, and the derivatives are generated from the repaired files:

- Miracles, Takeaway: "regalarity" corrected to "regularity" - the letter erased with matched paper and replaced with a native italic "u" transplanted from the Synthesis plate's Takeaway ("purposeful"), same book family, native size. Pixel diff confined to the one-letter zone.
- Synthesis (new design), Key Insights: a stray apostrophe after "God" removed by matched-paper erasure. Pixel diff confined to the apostrophe.

Filed as PR #108 and merged 2026-12-02 (squash commit 04f5d8da); Pages deployment live-verified.

## Amendment 2026-12-02 - realistic page-flip viewer

At JD's direction the book gains a realistic page turn. A flip viewer now stands at /illustrated/book/ (illustrated/book/index.md): all 24 pages in sequence, one landscape page at a time, with a curling page turn, side arrows, arrow keys, swipe on touch devices, and full screen on the F key. Begin Reading on the landing page and the Flip Book entry in the Read the Book navigation open the viewer. The per-plate pages are unchanged and remain the directly linkable form of the book.

The viewer uses the StPageFlip library (page-flip 2.0.7, MIT License, Copyright (c) 2020 Nodlik), vendored into the repository at docs/javascripts/page-flip.browser.min.js (SHA-256 69c3e285e220e0a80083b43643df03fd9fdfd8e7cac80916870569f3b3773f57) with its license at docs/javascripts/page-flip.LICENSE.txt, so the site carries no third-party runtime dependency. The viewer's script (docs/javascripts/book-flip.js) is generated from the sequence manifest, so its page list cannot drift from the book's order.

Human-Curated, AI-Enabled (HCAE)

## Correction 2026-12-02 - flip viewer blank as first shipped

PR #109's viewer rendered blank (arrows visible, no book) on desktop and mobile, confirmed from JD's screenshot and an independent browser check. Cause: the vendored page-flip 2.0.7 browser bundle exposes its constructor as window.St.PageFlip, and the viewer script looked for a bare PageFlip global, found none, and exited silently. The filing checks verified the built HTML and the script's contents but never executed the viewer, so the defect shipped. Correction: the script resolves window.St.PageFlip (falling back to a bare PageFlip), initialises on DOMContentLoaded, on Material's document$ observable (instant navigation), or immediately when the document is already loaded, and shows the cover linked to the first plate page if the library is unavailable, so the page can never again fail blank and silent. A headless smoke test now exercises the viewer's own initialisation logic (constructor resolution and the 24-image load) before filing.

## Amendment 2026-12-02 - one page at a time, and a pan/zoom plate viewer

Two viewer changes at JD's direction. First, the book now shows one page at a time on every screen: as first shipped, the flip library chose two-page spreads on wide viewports (its stretch mode selects portrait only when the stage is narrower than twice the configured minWidth). The viewer now sets minWidth beyond any real viewport, which puts the library's own test permanently in portrait; the mechanism was proven headlessly against the vendored library at a 1400 px stage (previous settings: landscape; new settings: portrait). Second, the plates can be opened and examined: an expand button at the stage's top right, or a tap on the middle of a page, opens the current plate in a full-screen lightbox with pan (drag) and zoom (scroll wheel, pinch, double-click toggle; arrow keys move between plates and closing returns the book to the plate being viewed). The library itself has no zoom facility; the lightbox is the viewer's own code. Both changes were exercised in a headless integration test against the real vendored library before filing.

## Correction 2026-12-02 - portrait sizing overflow, and an expand hint

The single-page change as merged in PR #111 overflowed on desktop: the page rendered about 2,520 px wide in a 1,919 px window (measured in a live browser). Cause: the flip library copies its minWidth setting onto the book element as an inline minimum width (UI constructor: element min-width = minWidth x 1 in portrait), so the high minWidth that holds the orientation test in portrait also stretched the book container itself. The headless orientation proof could not see this because the stubbed layout had no real box sizes. Correction: the reader stylesheet now neutralises the inline minimum (min-width: 0 !important on the book element); the setting still governs the library's orientation test, which reads the settings object, not the element style. Verified in a real Chromium at 1919x998 and 390x844 before filing: the book canvas equals the column width (757 px and 358 px), the wrapper reports portrait, no document overflow, page turns land correctly, and the lightbox opens on the current page. At JD's direction the viewer also gains a hint line above the book: "Click or tap the page to expand it".

## Amendment 2026-12-04 - Principle of Revealed Causal Priority inserted; book now 25 pages

The owner inserted a new plate, The Principle of Revealed Causal Priority, at position 02 in the canonical collection (between Dear Reader and the Model plate) and renumbered the whole sequence there (files 00-24). Carried-over files are byte-identical renames, verified by checksum against the 2026-12-02 snapshot; the cover and Dear Reader are unchanged. The new plate (1448x1086, SHA-256 ea05bee05a653dc9c2c8fa270c5527666f5640278013b14ed3bf2f25dad37192) was audited in full-width bands on arrival; no lettering defects were found at that scale. The reader, the sequence manifest, the site navigation, and the landing contents now carry 25 pages: front cover, 23 plates, back cover. A companion plate record for the new plate joins the follow-on reconciliation list in the Gates section.
