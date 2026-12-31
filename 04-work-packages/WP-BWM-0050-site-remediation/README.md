# WP-BWM-0050: Public site remediation (programmes index and Earth History overview)

Status: closed 2026-12-31. Registered 2026-12-30; doctrine and public wording approved by JD 2026-12-30; publishing route decided (route C interim, then route A end state) and HTTPS enforcement executed 2026-12-30. Merged 2026-12-31 as PR #133, merge commit f40e3586eb2622699d0979cb5176afc714f78d95, under JD's Pages approval ruling of 2026-12-31 (JD single approval suffices for Pages publishing; required approving review count set to 0 by Thinx ITOps, other branch blocks retained). Publish workflow run 52980634148 succeeded on the merge commit. Both updated pages verified live with the approved content, HTTPS enforced and http redirecting: https://worldmodel.thinxai.net/research-programmes/ and https://worldmodel.thinxai.net/earth-history/. Register sequencing: this package merged before PR #132 (WP-BWM-0049); that branch resolves its register row against this row when its seat-comparison gate clears, keeping 0049, 0050, and future 0051 rows.

## Origin

JD decision, main chat, 2026-12-30: "Own BWM site remediation through live verification, doctrine and public wording return JD". Source claims: thinx-gpt Legate bwm-dfm request, 2026-12-30, naming three claimed public site gaps. The claims were treated as claims and verified live before drafting.

## Verified gaps (2026-12-30)

1. Research programmes page omits the Pre-Fall Hypothesis: CONFIRMED. The live page and its source (03-solutions-baseline/site/docs/research-programmes.md) list LRT, TRT, DFM, CHFM, CAC, and FCD only. PFH material exists elsewhere on the site (the Post-Fall Genealogical Scope Thesis record, the calculation-baseline record, the Sixth Day naming article, Illustrated pages) but the programmes index does not name PFH, APLM, or PGST. The page frontmatter description is also stale: it names only DFM, CHFM, TRT, and LRT, omitting CAC and FCD as well.
2. Earth history page promises an overview: CONFIRMED. The live page and its source (03-solutions-baseline/site/docs/earth-history.md) are a ten-line placeholder ending "A full public overview is in preparation."
3. Canonical publishing route unresolved, GitHub versus ThinxGit: CONFIRMED as unresolved governance, not as a broken route. The current route is factual and working: GitHub Pages, workflow build type, custom domain worldmodel.thinxai.net, certificate approved, HTTPS not enforced in Pages settings. No ThinxGit repository exists for biblical-worldmodel. Canon direction (ThinxGit on thinx-ai-002, GitHub backup and public face) and the Charter Gate B canon-write freeze leave the end-state route a Principal Operator decision under WP-ITOPS-0029. This package does not execute a route change.

## Draft content in this package

- research-programmes.md: adds a PFH/APLM row to the programmes table (housed in this repository, linking the published PGST record), a short status paragraph grounded in the PGST record's own status language (adopted interpretation, open exegetical obligations, not a demonstrated proof, not canonicalized), and a corrected frontmatter description.
- earth-history.md: replaces the placeholder with an overview grounded in the Earth History world-domain scope statement and the five-epoch history model (special creation, pre-Fall, post-Fall, global Flood, post-Flood), keeping biblical claims distinct from proposed geophysical reconstructions and routing mechanisms to the CHFM repository.

## Doctrine and public-wording decisions reserved to JD

Every sentence below carries doctrine or public-wording weight and requires JD approval before merge:

1. Programmes table row naming and orientation for PFH/APLM, and housing it in the same table as repository-owning programmes rather than a separate section.
2. The status paragraph's characterization of PGST/APLM (adopted, open obligations, not canonicalized) as the public status statement.
3. Earth History five-epoch framing sentence and epoch names as public wording.
4. The sentence stating the biblical claim (special creation, Fall, global Flood, in that order) as the programme's public claim.
5. The observation-versus-reconstruction distinction paragraph as public wording.
6. Whether the Earth History overview should say more, or less, about CHFM mechanisms than a routing pointer.

## Collision and sequencing notes

- PR #132 (WP-BWM-0049 radiocarbon cut) is open under separate governance and is not touched by this package. It modifies the calculation-baseline record, the fossil-footprints response, and this register. This package links to the first two without modifying them; the register row added here may need a trivial rebase if PR #132 merges first.
- PR #114 (WP-BWM-0041 APLM consolidation) is unmerged pending JD acceptance. Draft wording here reflects the published PGST record, not the unmerged consolidation, and does not overstate settlement.

## Verification plan (JD wording approval received 2026-12-30)

Strict build and missing-link checks run in the Publish Biblical WorldModel workflow on the pull request (verify-build.py, mkdocs build --strict, verify-assets.py). Navigation completeness: both pages already sit in mkdocs.yml navigation; no navigation change is proposed. Mobile and desktop verification of the approved wording runs against a local preview build before merge, never by public deployment of the draft: desktop 1280 and 1920 px, mobile 390 and 360 px, covering navigation drawer, table overflow, tap targets, search, heading hierarchy, and link targets, with screenshots at each width as evidence.

## Principal Operator decision, 2026-12-30

JD decision, main chat, 2026-12-30 06:32 Central, verbatim: "Approve BWM wording items 1 to 6 as drafted, publishing route C then A, enforce HTTPS now".

- Wording items 1 to 6 above are approved as drafted: PFH/APLM row naming, orientation, and same-table placement; the PGST/APLM status paragraph as the public status statement; the five-epoch framing and epoch names; the biblical-claim sentence; the observation-versus-reconstruction paragraph; CHFM as a routing pointer only. No wording change beyond the approved draft is authorized by this decision; any wording problem found in execution returns to JD.
- Publishing route, item 7: route C interim, then route A end state. Interim: GitHub Pages is the sanctioned public face of this site, declared on record now, revisited at Charter Gate B freeze exit. End state: ThinxGit is canon, with GitHub Pages remaining the public face, once the WP-ITOPS-0029 migration lands. No serving, domain, or pipeline change is executed by this decision.
- HTTPS enforcement: executed 2026-12-30. GitHub Pages for this repository reports https_enforced true, certificate state approved for worldmodel.thinxai.net, certificate expiry 2027-02-08, and http://worldmodel.thinxai.net/ redirects to https with HTTP 301.

## Sequencing against PR #132

PR #132 (WP-BWM-0049 radiocarbon cut) was open and unmerged when this decision was executed, under separate governance; this package does not touch it or its branch. Both pull requests append one register row after the WP-BWM-0048 row in 04-work-packages/README.md. Whichever merges second will meet a same-anchor append in that register; the resolution is to keep both the WP-BWM-0049 and WP-BWM-0050 rows, verified by readback after each merge. No other file is shared between the two pull requests.

Human-Curated, AI-Enabled (HCAE)
