# Validation report

## Executed checks

- Model tests: tests/test_varve_models.py executed 2026-12-31, 12 of 12
  pass after correction of one test expectation (seiche period arithmetic
  in the test, not the model; correction recorded here).
- Scenario arithmetic in VAR-02 reproduced by models/varve_models.py
  output: multipliers 1.00, 100, 109.1, 600 for the stated cases.
- Byte scan: all package text files scanned with Python for non-ASCII and
  em dashes before commit; result recorded in the pull request.
- Register check: live BWM tree, register, and open pull requests read
  2026-12-31; no duplicate varve package; WP-BWM-0051 free.

## Independent review

Independent internal validation returned 2026-12-31: arithmetic, tests,
byte discipline, and boundary discipline pass; blocking defects in citation
provenance, grade definitions, rubric verdict labelling, and an uncomputed
budget score. Remediation applied same day: provenance chain corrected
(Church and Buchheim 2002 primary abstract read; reversed secondary
gradient rejected), grade axes separated, both rubric verdicts relabelled
indeterminate under the VAR-05 rule with partial scoring tables shown,
organic budget derived arithmetic stated with assumptions and score reduced
to -1, Suigetsu count corrected to about 38,000 varve years, excess
language made conditional on C09 throughout, bibliography completed for
cited sources, figure generating code added, rounding corrected.
Adversarial review by thinx-003 was dispatched on Legate seat-ops
2026-12-31; disposition will be recorded here as a dated addendum when
returned. Until then the package remains draft and held.

## Clarification application addendum, 2026-12-31

Clarification relayed by thinx-gpt in Legate bwm-dfm, message
71f11fff4aaa4b89a902bad1f45fe246 (2026-12-31T13:07:40Z), held unverified
with no manuscript change, then confirmed by JD in main chat on
2026-12-31 at 07:15 Central and applied in this pass. Substance: the
evidence is open to interpretation and all models have some level of
underdetermination; that is the framing question. Each case distinguishes
observation, assumptions, independent constraints, viable alternatives,
and remaining uncertainty for all models including Designed Functional
Maturity (DFM); local annuality, continuity, and broader chronology are
separated; shared underdetermination does not imply equal evidential
support; adverse findings are preserved and discriminating observations
identified; the review hold remains.

Applied in: README.md (framing question, provenance, application rule),
WP-10B synthesis (framing question, three-question separation, case
framing for Green River, Suigetsu, and the DFM interface), VAR-01
(separation discipline), VAR-05 (meaning of an indeterminate verdict),
VAR-06 and VAR-07 (per-case five-part framing), VAR-08
(broader-chronology underdetermination), VAR-09 (predictions as
discriminating observations, question mapping), VAR-10 (obligation 9,
framing maintenance), package.yaml (action record). No finding, grade,
count, condition, rubric score, or status was changed by this pass; the
Suigetsu capacity fit with location unresolved, the Green River
conditional excess near 5.95 million units at 55 kyr with multiplier near
109 per year, the Fossil Lake lateral gradient, the uranium-thorium
discordance, and both indeterminate rubric verdicts stand exactly as
recorded before the pass. No place was found where applying the
clarification required altering a finding's status; had one appeared, it
would have been held for JD. Package tests rerun on the updated text 2026-12-31: 12 of 12 pass (python3 tests/test_varve_models.py). Byte scan rerun with Python over all package files: zero non-ASCII bytes, zero em dashes. Adversarial
review by thinx-003 (Legate seat-ops dispatch 081b4981) had not returned
at the time of this pass; disposition remains pending and will land in
this branch.

## Known limits

Primary-source access gaps are listed in VAR-10 obligation 3. Rubric blind
calibration has not been run (obligation 4). No site reconstruction is
claimed from bounding models.

## Extended development validation, 2026-12-31

Primary abstract for Church and Buchheim (2002) read at
geoapps.geosociety.org/abstracts/paper/45063 (paper T244-1); C10
direction, unit, thickness, locality, and tuff bound verified there.
Buchheim and Biaggi (1988) printed abstract not obtained; secondary
transcription status stated consistently. Model tests executed:
python3 tests/test_varve_models.py, 17 of 17 pass, including new
regression tests for Suigetsu scenarios, stress-test separation,
production split, differential preservation, and rubric limits.
Byte scan and destination readback results are recorded in the pull
request comment for the revised head. thinx-003 adversarial review
(seat-ops dispatch 081b4981) had not returned at validation time;
re-review of the revised head is requested on seat-ops and findings
will be dispositioned in this branch. Draft held.
