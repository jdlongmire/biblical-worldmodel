# VAR-01: Terminology, claim ledger, evidence grades

## Terminology

- Lamina: a single thin layer, millimetre scale or finer. No time meaning.
- Couplet: a paired light-dark or compositionally contrasted unit. No time
  meaning until annuality is evidenced.
- Rhythmite: repeating units of sedimentation. The neutral field term.
- Varve: a couplet demonstrated to represent one year. Annuality is part of
  the definition; calling a unit a varve is therefore a conclusion, not an
  observation, and every varve claim in this package states its evidence.
- Event layer: a unit deposited by a discrete event (flood, turbidite, ash
  fall) and excluded from any annual count under a stated rule.
- Composite section: a sequence spliced from multiple cores or outcrops.
  Splice construction is part of the chronology claim.
- Counted, interpolated, extrapolated: three different epistemic states.
  Interpolated units are estimated where lamination is indistinct;
  extrapolated totals multiply a measured rate or thickness by an assumed
  duration or area. The three are never reported under one word.

## Evidence grades

- Grade A: established in the literature by independent dating or direct
  observation.
- Grade B: supported by convergent evidence with stated uncertainty.
- Grade C: plausible mechanism, not demonstrated for the target deposit.
- Grade U: unverified claim.
Grades describe literature strength. Verification in this cycle is a
separate axis, recorded per claim in the access column of
evidence-ledger.csv and the note field of sources.bib: read in full,
abstract only, secondary summary, or as-cited-in. A Grade A claim verified
only at abstract level in this cycle must not be cited decisively until
primary verification (VAR-10 obligation 3).

## Claim ledger (summary; machine-readable form in evidence-ledger.csv)

| ID | Claim | Grade | Clock dated |
|---|---|---|---|
| C01 | Multiple graded laminae can form in one year in a flood-fed lake (Walensee) | A | Deposition |
| C02 | Annual couplets exist and are independently checked in some lakes (Malawi, Geneva) | A | Deposition |
| C03 | One turbidity current can deposit a graded, internally laminated bed in hours (Grand Banks 1929) | A | Deposition |
| C04 | Successive Missoula flood rhythmites were separated by decades, not pulses of one flood | A | Deposition interval |
| C05 | Flume segregation laminates continuously supplied sediment; superposed laminae need not be successive time layers (Julien et al. 1993) | A for flume, C for any target deposit | Deposition mechanism |
| C06 | Typical varve counting uncertainty is percent-level, worse in indistinct sequences | B | Counting process |
| C07 | Suigetsu SG06 chronology is floating, tied by radiocarbon, with about half of annual cycles indistinct and interpolation uncertainty stated | B | Deposition, with calibration dependence |
| C08 | Green River couplets average about 0.18 mm (Bradley 1929) | B | Thickness, not time |
| C09 | Green River total near six million couplets | C until counted vs extrapolated status is primary-verified | Count claim |
| C10 | Lamina count rises toward basin margin between the same tuffs in the Fossil Butte Member middle unit, Fossil Basin (Church and Buchheim 2002 primary abstract, GSA paper T244-1: margin 1,661 laminae in 30 cm, centre 1,238 laminae in 10 cm, 5 localities over about 15 km, tuffs 2 cm; Buchheim and Biaggi 1988 Lower Sandwich Horizon near Kemmerer: 1,160 to 1,568 laminae, 8.3 to 22.6 cm, tuffs 2 to 3 cm, printed abstract not obtained) | B for 2002 direction and unit as primary-abstract read; C for 1988 until printed abstract obtained | Lateral behaviour |
| C11 | Green River cyclicity: metre-scale orbital pacing supported, ENSO/sunspot couplet cycles contested (Ripepe et al. 1991 against Walters et al. 2020 and Church and Buchheim 2002) | B for metre-scale pacing, C for couplet annuality proof | Periodicity, tuning-dependent |
| C15 | Suigetsu varve model short against uranium-thorium constraints by about 300 years (15 to 18 ka) and 700 years (29.3 to 32.6 ka); radiocarbon offset against Hulu negligible at 12 plus or minus 17 years | B | Concordance and discordance |
| C16 | Lake Van, Baikal, and Messel long spans are not varve counts; they rest on alignment, polarity matching, orbital tuning, and radiometric anchors | B | Dependency structure |
| C12 | Suigetsu S38 estimate and S40 rounded span test within annual capacity of test window; S50 is basal-age marker, not a count | A as arithmetic, no evidential weight for scenario truth | Capacity |
| C13 | Conditional stress test: if extrapolated Green River total (C09) were treated as counted, test scenario does not account for it without an evidenced subannual term near 100 per year; direct counts separate, no mechanism defeat by itself | A as conditional arithmetic, dependent on C09 | Capacity |
| C14 | Baltic annual mechanism sound, long chronology contains systematic missing-varve gaps | B | Deposition and correlation |

## Separation discipline

Observations, assumptions, inferences, model outputs, and open obligations
are labelled as such throughout VAR-02 to VAR-10. Where a source was
unavailable, the ledger says so and attribution is as-cited-in. Negative
evidence is preserved with the same prominence as positive evidence.

Under the confirmed clarification (README.md, framing question), each
case additionally distinguishes observation, assumptions, independent
constraints, viable alternatives, and remaining uncertainty, for all
models including Designed Functional Maturity (DFM). Three questions are
never merged: local annuality (does this couplet represent one year),
continuity (is the sequence continuous across the claimed interval), and
broader chronology (what total time and placement follow from independent
anchors). A claim in the ledger above speaks to the clock and question
its row states, and to no other. Shared underdetermination does not imply
equal evidential support: two viable alternatives can stand at different
evidential strength, and the grades record that difference rather than
levelling it.

## Placeholder and test-window distinction (extended development)

Three different quantities share the numerals 50 to 60 and must never be
substituted for one another. (1) The 50,000 to 60,000 year terrestrial-age
frame with an unmeasured pre-Fall interval is a placeholder for duration
not yet measured; it is not a lamina budget and no count is fitted to it.
(2) The 50 to 60 kyr pre-Flood test window is a scenario harness for
ordinary accumulation capacity only; fitting a count inside it is
arithmetic, not evidence for the window, and the window plus a 4 to 5 kyr
post-Flood interval exceeds the placeholder frame, which is obligation 5
in VAR-10 for JD. (3) A basal age near 50 ka for a sequence (Suigetsu) is
a position on a timescale, not a duration and not a count. Every use in
this package now names which of the three is meant.
