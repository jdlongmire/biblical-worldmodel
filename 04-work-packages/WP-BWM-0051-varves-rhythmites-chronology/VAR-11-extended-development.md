# VAR-11: Extended development record, 2026-12-31

Status: draft, held. Merge, publication, doctrine, and public wording
remain gated to JD. This record executes item 2 of the JD-confirmed
five-PR disposition (JD confirmation in main chat 2026-12-31 07:25
Central) plus the authorized source leads. The clarification framing
stands throughout: evidence is open to interpretation, all models are
underdetermined to some level, shared underdetermination is not equal
support, adverse findings are preserved, and the radiocarbon cut
(WP-BWM-0049) remains in force. A later harvest brief claiming a JD
proceed was not treated as authority; facts used here were verified
from the primary or publisher sources cited.

## Disposition mapping

| Sub-item | Files |
|---|---|
| C10 correction and primary identifiers | VAR-01, VAR-06, evidence-ledger.csv, sources.bib, this file |
| Suigetsu 38k, 50k, 40k alignment, interpolation separate | VAR-02, VAR-07, models, tests |
| Pre-Fall placeholder vs pre-Flood test window | README, VAR-01, VAR-02, VAR-10, package.yaml |
| Six-million stress test separated | VAR-02, VAR-06, synthesis, models |
| Production split, local time, preservation, facies limits | VAR-03, VAR-04, VAR-06, models, tests |
| Unequal counts under differential preservation | VAR-04, VAR-06, models, tests |
| Plus/minus 8 scoring limits | VAR-05, models, tests |
| Symmetric underdetermination per interpretation | VAR-06, VAR-07, VAR-08, synthesis, this file |
| Source leads with provenance | VAR-03, VAR-06, sources.bib, this file |
| Tests, byte scan, readback, review status | validation-report.md, PR record |

## C10 corrected record

Primary identifier obtained. Church, M. and Buchheim, H. Paul (2002),
"Varves and varve-derived climate cycles? Evidence from Eocene Fossil
Lake, Green River Formation", Geological Society of America Abstracts
with Programs 34(6):555, paper T244-1, 2002 Denver Annual Meeting,
primary abstract read in full at
https://geoapps.geosociety.org/abstracts/paper/45063 on 2026-12-31.
Exact locality reference: middle unit of the Fossil Butte Member in
southwest Wyoming; a time-synchronous unit bounded top and bottom by
2 cm thick tuffs, sampled from 5 localities in Fossil Basin over about
15 km from basin centre to basin margin; laminae counted by petrographic
microscope. Result in the authors' units: at basin margin unit
thickness 30 cm and laminae number as great as 1,661; at basin centre
unit thickness 10 cm and as few as 1,238 laminae. No cyclicity
correlating with the 11-year sunspot cycle, including distal samples.
Authors' model: calcite precipitation in response to episodic inflow,
with an explicit warning for small lakes.

Corrections that follow. (1) The unit is laminae, not couplets; every
"couplets" label for C10 in this package is corrected. (2) Direction is
margin higher than centre. Oard and Klevberg (2008, Answers Research
Journal 1:99-107, full text read at
https://answersresearchjournal.org/green-river-not-postdiluvial-lake/)
report the reverse, 1,238 at the edge to 1,661 at the centre, and call
the units couplets; that secondary report is preserved here as a
documented reversal and is not used for numbers. (3) The impossible
attribution "Church and Buchheim 2002 as cited in Garner 1997" is
removed everywhere. Garner (1997, Creation 19(3):18-19) summarizes only
Buchheim and Biaggi (1988) and cannot cite a 2002 abstract.

1988 distinguished. Buchheim and Biaggi (1988), GSA Abstracts with
Programs 20(7):A317: Lower Sandwich Horizon near Kemmerer, Wyoming,
bounded by two tuffs about 2 to 3 cm thick, localities up to 15 km
apart, laminae 1,160 to 1,568 increasing from basin centre to margin,
thickness 8.3 to 22.6 cm, kerogen decreasing centre to margin, lamina
thickness about 0.07 mm kerogen-rich to 0.11-0.19 mm kerogen-poor, as
transcribed in secondary sources. The printed abstract was not
obtained in this pass despite search; status is B, secondary
transcription, consistently in VAR-01, VAR-06, the CSV, and the
bibliography. Oard and Klevberg (2008) give 8.1 cm and "couplets" for
1988; 8.3 cm in Garner (1997) and in the transcribed abstract is
retained, and 8.1 is recorded as a likely transcription error, not
averaged away. The 1988 and 2002 intervals are not assumed to be the
same tuff pair; counts and thicknesses differ and are reported
separately.

Before any duration inference from unequal counts, three local checks
are required at each locality and are currently unrun: missing seasonal
layers (non-formation or non-preservation), split layers (one season
counted as two laminae), and merged layers (two seasons counted as
one). The gradient defeats strict annual attribution for every lamina
at every locality in the sampled unit. It does not by itself defeat
annual laminae at basin centre, in distal Greater Green River or Uinta
facies, or in other members; Fossil Lake is the smallest basin and
transfer needs a facies argument. Equally, it does not establish a
Flood or post-Flood placement.

## Suigetsu alignment

Shared parameters live in models/varve_models.py as SUIGETSU_SHARED:
counted fraction about 0.5, interpolation uncertainty -4.6 to +8.9
percent, event layers excluded, radiocarbon cut in force. Scenarios:
S38, the varve-based duration estimate of about 38,000 varve years,
counted about 19,000 and interpolated about 19,000 as derived split,
duration range 36,252 to 41,382 under the stated interpolation
uncertainty; S40, a rounded 40,000 span used only as a capacity test
in tests and text, not an estimate; S50, a basal-age marker near
50 ka, a timescale position that is neither duration nor count. The
former code label "Suigetsu-scale count 50000" is removed. Interpolation
is reported separately in every use; interpolated units are never
described as counted. Regression tests assert the three kinds stay
distinct, the split sums to S38, and shared parameters are identical.

## Production split and local time

Counted units at one locality are modelled as preserved production
summed over four separately evidenced terms, ordinary, episodic,
Flood, and post-Flood, minus missing and merged units, plus duplicated
units (production_split in models, tested). Local time is explicit:
each term carries its own duration at that locality, so a basin-wide
rate cannot be read off one margin section. Facies and material limits
enter as caps in units (carbonate supply, organic production or import,
clastic supply, accommodation); an over-cap total is flagged, never
silently truncated. Ordinary production is capped near one couplet per
year where seasonal order is demonstrated. Episodic production at
2 to 5 per year is documented in flood-fed analogues (Walensee) and
needs deposit-specific evidence above that. Flood and post-Flood terms
start at zero in every calculation until evidenced in the target
facies; no excess is assigned to them by subtraction.

## Unequal counts reassessed

differential_preservation in models shows the 1,238 to 1,661 gradient
is reachable by three distinct routes over identical elapsed local
time: 423 extra margin units, 423 centre units missing or merged, or
differential preservation (for example 0.619 centre against 0.8305
margin on 2,000 produced units). Count inequality alone does not
choose among extra production, centre loss, splitting, or preservation
contrast. Discriminators: seasonal succession at centre versus margin,
lamina thickness and kerogen gradients (1988 transcription already
shows both), event diagnostics frequency by locality, and recounts
under a stated missing, split, and merged rule. Until those are run,
the honest statement is narrower than either side's slogan: strict
every-lamina annuality in the sampled Fossil Lake unit is defeated;
centre annuality, distal annuality, and placement remain open.

## Scoring limits

The plus/minus 8 threshold is explicitly limited. It is an uncalibrated
screening rule: no blind calibration set has been run (VAR-H07), the
threshold is not a probability, criteria are not independent, and
double weighting of criteria 1, 3, and 7 is a judgement, not a measured
weight. rubric_report in models returns the weighted total, the
maximum attainable from scored criteria, and the reachable range from
unscored criteria; a partial table is always indeterminate. Green River
partial +1 and Suigetsu partial +7 therefore remain indeterminate
labels with different evidential strength, published with their tables.

## Symmetric underdetermination, per interpretation

| Interpretation | Independent constraints | Shared anchors | Adverse evidence preserved |
|---|---|---|---|
| Conventional annual, Green River | Tuff order and radioisotopic concordance under stated calibration; metre-scale orbital pacing | Decay constants, Fish Canyon calibration, couplet annuality in extrapolated total | Lateral lamina gradient in Fossil Lake; no 11-year cycle in 2002 abstract or Uinta core; total extrapolated, Grade C |
| Annual-plus-storm or facies mixture | Centre seasonal succession if demonstrated; facies mapping | Same tuff framework | Centre annual marker not yet demonstrated; margin event frequency unquantified |
| Post-Flood lake (Whitmore) | Fish taphonomy timing from Whitmore 2003 experiments as cited; in-strata lake features | Non-annual laminae; rapid accumulation | Hundreds-of-years lake duration and climate implications; stromatolites, tracks, nests, desiccation features need time accounting |
| Flood deposition (Oard) | Basin-scale erosion and geomorphology arguments; San Rafael Swell erosion | Non-annual laminae; large sediment volume | Authors' own listed in-strata difficulties; C10 reversal in secondary reporting; heat and preservation tensions |
| Test scenario composite | Capacity arithmetic; mass balance bounds | Scenario durations are assumed, not anchored | Conditional excess near 5.95 million units; budget unclosed; boundary signature unsearched |
| Suigetsu conventional | Seasonal succession, tephra order, macrofossil radiocarbon with dependence stated | Radiocarbon calibration partly built on varve sequences | About half interpolated; uranium-thorium discordance about 300 and 700 years in two intervals |
| Suigetsu pre-Flood survival | Capacity fit only | Scenario window assumed | No boundary signature searched at a specified position; continuity credited within detection limits |
| Designed Functional Maturity interface | Same rubric, budget, and anchor tests as every model | Initialization is an assumption, not an observation | Unrestricted initialization not available; no separate count claim assigned |

Shared underdetermination across this table is not equal support. Each
row keeps its adverse evidence at full strength with conditions
explicit.

## Source leads, provenance, and limits

Method: observation-to-history separation following the WP-BWM-0021
harvest discipline; direct data and precedents credited; borrowed
claims traced to original source where obtainable; conflicting
interpretations preserved; author chronologies not imported.

- Whitmore against Oard, Journal of Creation 20(1) 2006 forum,
  pages 45-85: Oard argues Flood deposition, Whitmore argues a large
  post-Flood lake system, with responses both ways. Forum structure
  and abstracts verified; full forum not read in this pass. The
  disagreement inside creationist geology is itself recorded: Green
  River placement is contested, so neither placement is used as a
  premise. Oard and Klevberg (2008) full text read; their listed
  adverse in-strata features (stromatolites, caddis fly cases, tracks,
  nests, raindrop impressions, desiccation cracks, bullseye pattern)
  are preserved in the table above.
- Whitmore and Wise, ICC 2008, pages 449-457: decay claims traced to
  Whitmore (2003), unpublished doctoral dissertation, Loma Linda
  University, not read. Exploded fish at depths of 3 m or less and
  scale sloughing after several days on the lake bottom are therefore
  as-cited-in, Grade C for target use until the dissertation or a
  peer-reviewed version is read. Credit: direct experimental precedent
  for fish decay timing, which bounds burial delay, not lamina rate.
- Julien, Lan, and Berthault (1993), Hoskin (1997), Berthault (1997):
  already in sources.bib as julien1993, hoskin1997, berthault1997;
  dedup check done, no duplicates added. Flume segregation is a
  possibility claim for sand mixtures; Hoskin's extrapolation limits
  (lamination at most 1.3 cm, water column at most 84 cm in the cited
  experiments) bound transfer to carbonate-organic couplets.
- Spencer, ICC 1998, pages 553-566 and 567-579: priority credited for
  the catastrophic bombardment proposal surrounding the Flood,
  including possible coupling to breakup and onset of subduction and
  atmospheric water delivery. Recorded as a lead to test, not adopted.
  Coupling test: impact flux, timing against subduction onset, and
  energy budget must close together; bombardment heat is part of the
  Worraker constraint below, so the lead carries its own cost.
- Clarey and Werner (2017, Answers Research Journal 10:271-283) and
  related 2018 work: about 1,544 compiled stratigraphic columns across
  North America, South America, and Africa. Reproducibility status:
  underlying column-level data were not obtained as a reproducible
  dataset in this pass, so published areas and volumes are as-published
  claims and are not recomputed or used as inputs here. Obtaining the
  column data is an open obligation before quantitative use.
- Worraker (2018, Answers Research Journal 11:171-191; 2019, 12:211-254):
  thermal constraints recorded. Heat sources named are accelerated
  nuclear decay, catastrophic plate tectonics mantle surfacing, and
  space bombardment, each estimated by the author as overwhelming
  without an unidentified cooling mechanism; deep-ocean temperatures
  not exceeding about 13 C through the Cenozoic on combined proxy
  evidence, with proxy uncertainties stated. These bound any Flood
  term in the production split: a Flood lamination term that requires
  the same energetics inherits the heat obligation. No author
  chronology is imported.

## Review status

Adversarial review by thinx-003, dispatched on Legate seat-ops as
message 081b4981, had not returned when this record was written.
Disposition path stays open in this branch: findings, when returned,
are remediated or recorded as open obligations here, and re-review of
the revised head is requested on seat-ops. Draft held throughout.
