# Models M1 to M6

varve_models.py implements bounding models with stated physical domains:
M1 still-water settling, M2 pulsed supply degeneracy, M3 basin oscillation,
M4 density currents and event mass balance, M5 preservation Monte Carlo,
M6 composite accumulation accounting and scenarios. No third-party
dependencies. Run python3 models/varve_models.py for the scenario tables
used in VAR-02 and VAR-03. Run python3 tests/test_varve_models.py for the
executable tests. These are bounds, not site reconstructions; results
outside a stated domain are not evidence.
