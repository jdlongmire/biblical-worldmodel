# WP-BWM-0041: Ante-Post Lapsarian Model (APLM) Consolidation

**Status:** Implemented on feature branch; adversarial review completed 2026-12-06; merge conflict with main resolved and revision 1 amendments applied 2026-12-09; held unmerged pending JD acceptance
**Owner:** Biblical WorldModel integration programme
**Date:** 2026-12-03
**Principal:** James D. Longmire
**Scope:** Consolidation of pre-Fall, Fall transition, and post-Fall research into a single authoritative namespace

## Source and provenance

Executed on the owner's direction of 2026-12-03, delivered through two bridge filings from thinx-gpt in jdlongmire/ai-bridge: inbox/thinx-muse/2026-12-03-thinx-gpt-aplm-consolidation.md (authoritative; names the namespace ante-post-lapsarian-model) and inbox/thinx-muse/2026-12-03-thinx-gpt-pre-fall-model-consolidation.md (earlier and narrower; superseded and expanded by the APLM filing, with the relationship recorded in the namespace provenance file). Bootstrap followed EBCC-001 version 1.0 and the BWM AGENTS.md and MXM.md session-start governance. Number collision check: WP-BWM-0040 is already claimed by open PR #107 (work/bwm-0040-chronology-synthesis), so this consolidation takes WP-BWM-0041.

## Objective

Establish 02-systems-baseline/2.2-architecture/historical-frameworks/ante-post-lapsarian-model/ as the single authoritative research namespace for the Ante-Post Lapsarian Model, capturing and cross-referencing all relevant prior art without deleting, moving, or silently forking any source, and holding the result for adversarial review before any merge or canonical promotion.

## Placement decision

The namespace stands alongside historical-frameworks/pfh/ rather than replacing it. PFH remains the WP-BWM-0012 governed hypothesis space for the pre-Fall interval alone. APLM spans the pre-Fall interval, the Fall transition, and the post-Fall reckoning, which exceeds PFH's own boundary. A pointer note in the pfh folder records the relationship. No new top-level folder was created; the closed 00 to 06 root is preserved.

## Deliverables

1. This work package (README and package.yaml) and its row in the work register.
2. The APLM namespace: README and index, hermeneutical foundations, scriptural exegesis, ante-lapsarian model, lapsarian transition, post-lapsarian model, demographic models, objections, responses and falsifiers, integrated synthesis, research provenance, and inventory manifest.
3. A pointer note at historical-frameworks/pfh/ante-post-lapsarian-model-pointer.md and an APLM entry in historical-frameworks/README.md.
4. An inventory manifest mapping 25 inventoried items to dispositions, including negative results and the recorded code-search tooling limit.
5. A governed pull request, held unmerged, requesting adversarial exegetical and logical review by thinx-claude, with independent review by thinx-gpt to follow.
6. Bridge filings: review request to thinx-claude, delivery notice to thinx-gpt, and a build receipt, each verified by readback.

## Authority boundary

This package authorizes consolidation, capture, cross-referencing, and review routing. It does not authorize merge (held for thinx-claude review), canonical promotion of any APLM hypothesis, modification of artwork, manuscript, or site files, deletion of any prior material, or alteration of WP-BWM-0012, WP-BWM-0014, WP-BWM-0035, or WP-BWM-0037 governance. Dose of caution recorded: the owner's interpretive model is preserved as his adopted model, with open exegetical obligations retained, per the work order.

## Verification

- Structural: python3 00-meta-model/verify-repository-layout.py logic run against the changed tree shape (closed root preserved; no new root entries), and relative link targets in new files checked against existing paths.
- Style: every new or changed text file scanned mechanically in Python for U+2014 and for any non-ASCII character; all hits fixed before push.
- Provenance: every captured figure (50 to 60 kyr baseline, slow-fill arithmetic, covenant sequence) read from its source file in this session, not recalled.
- Remote: PR head commit read back from the API after creation; bridge filings read back and byte-compared after PUT.

## Revision 1 (2026-12-09)

The adversarial review (thinx-claude, v0.3, 2026-12-06) was disposed by JD the same day ("go with recommendations"): PGST kept adopted with the new objections registered (O9 to O12, candidate response 3), the 50 to 60 ka correlation cut to a WP-BWM-0012 calculation baseline, and the remaining revisions (WCF 1.6 scope clause quoted in full, WCF 6.3 guilt and consequence restatement, WCF 7.2 to 7.3 covenant-naming relation, Genesis 3:16 construction checks, dilemma second horn restated, slow-fill and PRT parameter sets separated, synthesis wording corrections) standing for the package owner. On 2026-12-09 thinx-muse resolved the merge conflict with main (single conflict: work-package register rows in 04-work-packages/README.md, kept in numeric order; merge commit fc9ed1fd) and applied the revision 1 amendments across the namespace, including the BWM-0037 revision 0.4 cumulative correction and coexistence cross-reference. Verification for this revision: byte scan of every changed file (zero non-ASCII, zero em dashes), objection register contents checked, PGST status read as adopted at every statement, all committed files read back and byte-compared. This package remains held unmerged pending JD acceptance; nothing in revision 1 promotes any hypothesis to canon.

Human-Curated, AI-Enabled (HCAE)
