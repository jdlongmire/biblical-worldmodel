# WP-BWM-0043 - Homepage refactor: the flip book front and center, with an essay series

Status: built on branch, awaiting JD acceptance
Attribution: Human-Curated, AI-Enabled (HCAE)

## Intent

Refactor the public site's front page so the Illustrated flip book is the front-and-center feature, with a series of essays presented on the front page beneath the book. Directed by JD 2026-12-04, adopting the filer's recommendations: the live book embedded (not a cover link), a slim header only above it, and the essay series following the book's own movement with existing essays mapped in and planned essays stubbed.

## Inputs

- JD's direction in chat, 2026-12-04: "refactor the BWM site with the flip book as front and center - the goal then being a series of essays (which may or may not exist today and can be stubbed in an index) that would be on the front page and beneath the flip book section", followed by agreement with the filer's recommendations and the instruction to build a WP and execute.
- The existing homepage (a custom full-bleed design carrying a hero video, the key-distinction equation, a Story preview, and three examine-it cards; the Illustrated Atlas absent from it).
- The published essay stock: five articles and one response under Publications.
- The WP-BWM-0039 web reader: the flip book at /illustrated/book/, its generated viewer script, and its sequence manifest as the single source of truth for the book's contents.

## What was built

- The front page (docs/index.md) rebuilt in the site's existing full-bleed visual family: brand header and tagline, the headline question with a short purpose statement, then the flip book itself, then the essay series, then a closing line of routes (The Story, Start Here, Sources and Glossary). The hero video, transcript fold, key-distinction equation, Story preview, and three-paths cards no longer sit on the front page; their substance lives on the pages they linked to, which are unchanged.
- The book on the front page is the live book, not a picture of it: the same stage markup as /illustrated/book/, driven by the same generated viewer script (book-flip.js). To let one script serve both pages, the reader generator now emits absolute asset paths (/illustrated/book/assets/...) in that script; the book page's behaviour is unchanged. The stage markup itself is sequence-independent, and the image list comes from the generated script, so future plate insertions update the homepage book through the reader's own regeneration, with no hand editing of the front page.
- The essay series on the front page, grouped by the book's movement, each entry a card with a one-line description and a status (Read, or In preparation):
  - Foundations of the Model: Young Creation vs. Old Creation (published); Observation, Purpose, and the Unobserved Past (published); The Principle of Revealed Causal Priority (stub).
  - Creation and Humanity: The Sixth Day (published); The Naming of the Animals within the Sixth Day (published); Life Is More Than Its Parts (published).
  - Objections and Considerations: Do Fossil Footprints Falsify Flood Geology? (published response); The Deception Objection (stub); Time Is Not a Mechanism (stub).
- One stub page per planned essay under Publications / Articles, each carrying its title, an in-preparation notice, a short abstract, and a link to the plate that anchors it. Stubs are real pages so no link on the site dangles; each is registered in the site navigation and listed in the Articles index under In Preparation.
- This package registered in the work register.

## Verification

- Local strict MkDocs build passes and the repository verify-build gates pass on the rebuilt site.
- The front page was rendered in a real browser locally before filing: the book loads on the cover, turns, and expands; the essay cards and stub links resolve.
- CI on the exact PR head to be read before merge; live verification of the deployed front page after merge.

## Gates and follow-on

- Merge only on JD's word; this package does not change any existing route, plate, or essay text.
- The stub abstracts are the filer's drafts from the plates that anchor them; JD's edits govern when each essay is written.
- Observed gap, not fixed here: the Articles index and navigation omit the published Observation, Purpose, and the Unobserved Past article (a pre-existing INFO item in the build). The front-page series links it directly; listing it in the index and nav is JD's call.
- The standalone mockup page (mockup.md) is untouched and remains unlisted, as before.

## Registration note

Registered 2026-12-04 at JD's direction. Scope is the front page and the essay series presentation; the reader (WP-BWM-0039) and print production (WP-BWM-0038) are unaffected.

## Amendment 2026-12-04 - sidebar reconciliation and a home link (JD-directed)

JD's review of the deployed front page: "you need to reconcile the sidebars and make sure it has a link back to the home page." Two changes, both on the front page only:

- The site navigation sidebar and the front page's own header were two competing navigation systems, and at desktop widths the sidebar rendered in flow over the full-bleed page (a quirk carried from the previous homepage design). They are now reconciled into one mechanism at every width: the sidebar is an off-canvas drawer on the front page, opened and closed by the page's own menu button (previously mobile-only), exactly as the mobile pattern already worked. No other page's layout changes; the standard sidebar behaviour elsewhere is untouched.
- The front page's brand header (the BWM mark and name) is now a link to the home page. The drawer's navigation already leads with Home, and every other page reaches home through the standard site header, so the front page's brand was the one header on the site that did not link home.
