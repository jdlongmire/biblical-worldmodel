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

## Known limits

Primary-source access gaps are listed in VAR-10 obligation 3. Rubric blind
calibration has not been run (obligation 4). No site reconstruction is
claimed from bounding models.
