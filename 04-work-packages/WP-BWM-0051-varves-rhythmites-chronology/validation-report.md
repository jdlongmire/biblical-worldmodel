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

Adversarial review dispatch and disposition are recorded in this file as a
dated addendum when returned. Until then, classifications are provisional
and the package remains draft and held.

## Known limits

Primary-source access gaps are listed in VAR-10 obligation 3. Rubric blind
calibration has not been run (obligation 4). No site reconstruction is
claimed from bounding models.
