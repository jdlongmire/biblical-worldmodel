# VAR-02: Ordinary accumulation capacity

## Method

Ordinary accumulation is bounded by arithmetic before it is argued from
geology. Two quantities matter and must not be conflated: thickness, which
supply, accommodation, productivity, compaction, hiatuses, and preservation
jointly govern; and count, which records depositional units. A record can
be thick with few units or thin with many. Chronology claims ride on count
plus annuality evidence, never on thickness alone.

Models: M6 in models/varve_models.py, executed and tested. Rates are
compacted-equivalent millimetres per year. The 0.18 mm/yr column is the
Bradley Green River mean couplet thickness used as a rate marker; using it
as a rate does not concede or deny annuality.

## Thickness scenarios (compacted metres)

| Years | 0.05 mm/yr | 0.18 mm/yr | 0.5 mm/yr | 1.0 mm/yr | 2.0 mm/yr |
|---|---|---|---|---|---|
| 10,000 | 0.5 | 1.8 | 5.0 | 10.0 | 20.0 |
| 25,000 | 1.25 | 4.5 | 12.5 | 25.0 | 50.0 |
| 40,000 | 2.0 | 7.2 | 20.0 | 40.0 | 80.0 |
| 50,000 | 2.5 | 9.0 | 25.0 | 50.0 | 100.0 |
| 55,000 | 2.8 | 9.9 | 27.5 | 55.0 | 110.0 |
| 60,000 | 3.0 | 10.8 | 30.0 | 60.0 | 120.0 |

Reading: at lacustrine rates of 0.5 to 2.0 mm/yr, 50 to 60 kyr of ordinary
accumulation builds 25 to 120 m of compacted section. Thickness is
therefore not, by itself, an obstacle for the test scenario at the scale
of a single lake basin fill. Accommodation (basin subsidence or base-level
rise) must supply the space; where accommodation is absent, accumulation
stops or bypasses regardless of supply, and hiatuses, not laminae, record
the missing time. Compaction works the other way: a 100 m compacted unit
at 50 percent porosity loss was deposited as 200 m (M6 decompaction), so
depositional rates inferred from compacted thickness are minima.

## Count scenarios and required multipliers

Annual capacity is one counted unit per year. Where a claimed count
exceeds the years available under a scenario, the required subannual
multiplier and the excess are obligations to be evidenced mechanism by
mechanism, never assigned by subtraction.

| Claimed count | Over 10 kyr | Over 55 kyr | Over 60 kyr |
|---|---|---|---|
| 38,000 (Suigetsu varve-based interval, about 50 to 10 ka) | multiplier 3.80, excess 28,000 | annual capacity suffices | annual capacity suffices |
| 6,000,000 (Green River scale) | multiplier 600, excess 5,990,000 | multiplier 109.1, excess 5,945,000 | multiplier 100, excess 5,940,000 |

Two conclusions follow, and both cut symmetrically.

1. The Suigetsu varve-based interval of about 38,000 years (basal age
   near 50 ka; the count is not 50,000) is arithmetically compatible with
   annual accumulation inside a 50 to 60 kyr pre-Flood test scenario. That
   compatibility is not evidence that the scenario is correct, and it does
   not locate the Flood boundary inside or outside the sequence. VAR-07
   states the disruption and survival tests that would locate it.
2. A Green River-scale count near six million couplets is not compatible
   with annual accumulation in any scenario this programme holds. Under
   the test scenario it requires a sustained average near 100 to 109
   counted units per year, or a Flood-interval production term of the same
   total, or a recount showing the six-million figure is an extrapolation
   artifact rather than a counted quantity. Which of those is true is an
   empirical question about the deposit (VAR-06), not a definitional one.
   Until one is evidenced, the excess of about 5.95 million units at 55 kyr,
   conditional on count claim C09, stands
   as the single largest open obligation in this package.

## Accounting identity

counted = annual + subannual/event + duplicated - lost - merged

Each term needs independent evidence (VAR-05 rubric). The identity alone
assigns nothing. In particular, lost and merged units make counted time a
minimum under annual reading, while duplicated and subannual units make it
an overestimate; published counting-error studies find the loss terms
dominate in well-chosen varve lakes, which is why conventional chronologies
report counts that run short against independent anchors rather than long
(VAR-08). Any designist reading that needs large subannual terms must
evidence them in the target deposit, not only in analogues (VAR-03).

## Supply, productivity, and mass balance

Mass balance is a hard bound on every mechanism. M4 event_deposit_mm and
M6 organic_budget_check implement it. Example: a 10 kg/m3 suspension in a
5 m flow, depositing everything, yields at most 41.7 mm of compacted
sediment per event per unit area. Organic-rich laminae add a productivity
or transport term: the organic mass in a unit must have been produced or
delivered, at a rate the proposed interval allows, without double counting
the same carbon across laminae. VAR-06 applies this to Green River oil
shale, with derived per-area arithmetic and its density assumption stated
there. The calculation is only as good as those inputs.

## Extended development: scenarios, placeholder, stress test

Suigetsu quantities are now explicit scenarios with shared parameters
(models SUIGETSU_SHARED, tested): S38 duration estimate about 38,000
varve years with counted and interpolated units reported separately
(about 19,000 each as derived split, range 36,252 to 41,382); S40
rounded 40,000 span as capacity test only; S50 basal-age marker near
50 ka, neither duration nor count. The 50 to 60 kyr pre-Flood test
window in the tables above is a capacity harness, distinct from the
50,000 to 60,000 year terrestrial-age placeholder with unmeasured
pre-Fall interval, which is not a lamina budget (VAR-01). The Green
River six-million figure enters only as a conditional extrapolation
stress test (green_river_stress_test): if the extrapolated total were
treated as counted, excess 5,945,000 and multiplier 109.1 at 55 kyr.
Direct tuff-bounded counts (1,238 and 1,661 laminae in 2002; 1,160 to
1,568 in 1988) are separate observations and imply no total by
themselves. The stress test is not a mechanism-defeat claim; defeat
requires the deposit-specific tests in VAR-05, VAR-06, and VAR-09.
