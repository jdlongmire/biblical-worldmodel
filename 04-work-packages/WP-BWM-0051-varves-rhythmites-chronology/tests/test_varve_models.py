"""Tests for WP-BWM-0051 bounding models. Run: python3 -m pytest tests/ or
python3 tests/test_varve_models.py (no third-party dependency required)."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "models"))
import varve_models as vm


def test_stokes_known_value():
    # 10 um quartz in water: about 7.8 m/day
    v = vm.stokes_velocity(10e-6) * 86400.0
    assert 7.0 < v < 8.5, v


def test_stokes_domain_flag():
    rows = {r["diameter_um"]: r for r in vm.m1_table()}
    assert rows[10]["stokes_domain_ok"]
    assert not rows[100]["stokes_domain_ok"]


def test_settling_time_monotonic():
    times = [vm.settling_time_days(30.0, d * 1e-6) for d in (1, 5, 10, 50)]
    assert times == sorted(times, reverse=True)


def test_required_multiplier():
    mult, excess = vm.required_multiplier(6000000, 55000)
    assert abs(mult - 6000000 / 55000) < 1e-9
    assert excess == 6000000 - 55000
    # S40 rounded span test, not the S38 estimate
    mult, excess = vm.required_multiplier(40000, 55000)
    assert mult == 1.0 and excess == 0.0


def test_seiche_period():
    # L=10 km, h=50 m: 2*10000/sqrt(9.81*50) s = about 903 s = 0.25 h
    p = vm.seiche_period_hours(10000.0, 50.0)
    assert 0.2 < p < 0.3, p


def test_density_current_speed():
    u = vm.density_current_speed(delta_rho=10.0, thickness_m=5.0)
    assert 0.6 < u < 0.8, u


def test_event_deposit_mass_bound():
    # 10 kg/m3 over 5 m, all deposited: 50 kg/m2 at 1200 kg/m3 = 41.7 mm
    mm = vm.event_deposit_mm(10.0, 5.0, 1.0)
    assert abs(mm - 41.667) < 0.01, mm
    assert vm.event_deposit_mm(10.0, 5.0, 0.5) < mm


def test_preservation_mc_expectation():
    r = vm.preservation_mc(10000, 0.9, exposures=1, trials=500)
    assert abs(r["median_kept"] - 9000) < 150, r
    assert r["p05_kept"] < r["median_kept"] < r["p95_kept"]


def test_composite_identity_no_double_count():
    assert vm.composite_accounting(50000, 2000, 100, 3000, 500) == 48600


def test_decompaction():
    assert abs(vm.decompacted_thickness_m(100.0, 0.5) - 200.0) < 1e-9
    try:
        vm.decompacted_thickness_m(100.0, 1.0)
        raise AssertionError("expected ValueError")
    except ValueError:
        pass


def test_accumulation_scenarios():
    s = vm.accumulation_scenarios()
    # 55 kyr at 0.18 mm/yr = 9.9 m compacted
    assert abs(s[55000][0.18] - 9.9) < 1e-9
    assert abs(s[60000][1.0] - 60.0) < 1e-9


def test_pulsed_supply_deterministic():
    a = vm.pulsed_supply(1000, 0.18)
    b = vm.pulsed_supply(1000, 0.18)
    assert a == b and a["n_laminae"] == 1000




def test_suigetsu_scenarios_distinct():
    s = vm.suigetsu_scenarios()
    assert s["S38_estimate"]["years"] == 38000
    assert s["S40_rounded_span_test"]["kind"] == "capacity_test_only"
    assert s["S50_basal_age_marker"]["counted_units_derived"] is None
    # interpolation reported separately and sums to the estimate
    e = s["S38_estimate"]
    assert e["counted_units_derived"] + e["interpolated_units_derived"] == 38000
    lo, hi = e["duration_range"]
    assert abs(lo - 38000 * 0.954) < 1e-6 and abs(hi - 38000 * 1.089) < 1e-6
    # shared parameters identical across scenarios
    assert len({tuple(sorted(v["shared"].items())) for v in s.values()}) == 1


def test_green_river_stress_test_separation():
    r = vm.green_river_stress_test()
    assert abs(r["multiplier"] - 6000000 / 55000) < 1e-9
    assert r["excess"] == 5945000
    assert r["direct_interval_counts"] == (1238, 1661, 1160, 1568)
    assert r["mechanism_defeat_claim"] is None


def test_production_split_local_time():
    r = vm.production_split(ordinary_years=1000, episodic_years=100,
                            episodic_rate=3.0, flood_years=1, flood_rate=500.0,
                            postflood_years=100, missing=50, merged=25,
                            duplicated=10)
    assert r["terms"] == {"ordinary": 1000.0, "episodic": 300.0,
                          "flood": 500.0, "postflood": 100.0}
    assert r["counted_local"] == 1900 - 50 - 25 + 10
    capped = vm.production_split(ordinary_years=1000, material_cap_units=500)
    assert capped["over_material_cap"] is True


def test_differential_preservation_routes():
    extra = vm.differential_preservation(1238, margin_extra=423)
    assert extra["centre_counted"] == 1238 and extra["margin_counted"] == 1661
    loss = vm.differential_preservation(1661, centre_missing=423)
    assert loss["centre_counted"] == 1238 and loss["margin_counted"] == 1661
    pres = vm.differential_preservation(2000, centre_preservation=0.619,
                                        margin_preservation=0.8305)
    assert abs(pres["centre_counted"] - 1238) < 1e-6
    assert abs(pres["margin_counted"] - 1661) < 1e-6


def test_rubric_report_limits():
    partial = vm.rubric_report({1: 2, 6: 1, 7: 1})
    assert partial["weighted_total"] == 7 and partial["verdict"] == "indeterminate"
    assert partial["calibrated"] is False
    assert partial["reachable_range"][0] < 7 < partial["reachable_range"][1]
    full = vm.rubric_report({c: 2 for c in (1, 2, 3, 5, 6, 7, 9, 10)} | {4: 1, 8: 1})
    assert full["verdict"] == "annual_supported" and full["unscored_range"] == 0
    try:
        vm.rubric_report({4: 2})
        raise AssertionError("expected cap ValueError")
    except ValueError:
        pass

if __name__ == "__main__":
    failures = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print("PASS", name)
            except AssertionError as e:
                failures += 1
                print("FAIL", name, e)
    sys.exit(1 if failures else 0)
