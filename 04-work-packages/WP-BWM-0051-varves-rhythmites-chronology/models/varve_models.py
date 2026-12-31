"""WP-BWM-0051 reproducible bounding models M1-M6.

Purpose: bound what each lamination mechanism can and cannot do, with
explicit physical domains. These are order-of-magnitude accounting and
physics bounds, not site reconstructions. Every function states its
domain; results outside the domain are not evidence.

No third-party dependencies. Run: python3 varve_models.py
"""
import math
import random
import statistics

G = 9.81            # m/s^2
RHO_W = 1000.0      # kg/m^3 water
RHO_S = 2650.0      # kg/m^3 quartz-density sediment
MU = 1.0e-3         # Pa s water viscosity near 20 C


# M1: still-water settling (Stokes domain: particle Reynolds number < ~0.5,
# dilute suspension, spherical-equivalent grains). Flocculation raises the
# effective diameter and lowers effective density; both are parameters.
def stokes_velocity(diameter_m, rho_p=RHO_S, rho_f=RHO_W, mu=MU):
    """Terminal settling velocity, m/s. Domain: Re_p < 0.5 (d < ~0.1 mm quartz)."""
    return (rho_p - rho_f) * G * diameter_m ** 2 / (18.0 * mu)


def particle_reynolds(diameter_m, velocity, rho_f=RHO_W, mu=MU):
    return rho_f * velocity * diameter_m / mu


def settling_time_days(depth_m, diameter_m, rho_p=RHO_S):
    v = stokes_velocity(diameter_m, rho_p)
    return depth_m / v / 86400.0


def m1_table(depth_m=30.0):
    rows = []
    for d_um in (1, 2, 5, 10, 20, 50, 100):
        d = d_um * 1e-6
        v = stokes_velocity(d)
        rows.append({
            "diameter_um": d_um,
            "velocity_m_per_day": v * 86400.0,
            "settling_days_from_depth": settling_time_days(depth_m, d),
            "particle_reynolds": particle_reynolds(d, v),
            "stokes_domain_ok": particle_reynolds(d, v) < 0.5,
        })
    return rows


# M2: pulsed supply. If N pulses arrive over T years, lamina count records
# pulses, not years. The degeneracy is exact: count alone cannot separate
# (annual, T=N) from (k pulses/yr, T=N/k). Discrimination must come from
# couplet internal structure, not count. Thicknesses lognormal by default.
def pulsed_supply(n_pulses, mean_thickness_mm, cv=0.6, seed=51):
    rng = random.Random(seed)
    sigma = math.sqrt(math.log(1.0 + cv ** 2))
    mu = math.log(mean_thickness_mm) - sigma ** 2 / 2.0
    th = [rng.lognormvariate(mu, sigma) for _ in range(n_pulses)]
    return {"n_laminae": n_pulses, "total_mm": sum(th),
            "mean_mm": statistics.mean(th), "median_mm": statistics.median(th)}


def required_multiplier(target_count, years_available, annual_units_per_year=1.0):
    """Subannual multiplier needed if count exceeds annual capacity.
    Returns 1.0 when annual accumulation suffices; excess is an obligation,
    never assigned by subtraction to a preferred mechanism."""
    capacity = years_available * annual_units_per_year
    return max(1.0, target_count / capacity), max(0.0, target_count - capacity)


# M3: basin oscillation (seiche). Merian formula for a rectangular basin:
# period = 2L / sqrt(g h). Bounds how many flow reversals per day a lake of
# given length/depth can supply. Domain: closed basin, small amplitude.
def seiche_period_hours(length_m, depth_m):
    return 2.0 * length_m / math.sqrt(G * depth_m) / 3600.0


def m3_table():
    rows = []
    for length_km, depth_m in ((1, 10), (5, 30), (10, 50), (50, 100), (100, 200)):
        p = seiche_period_hours(length_km * 1000.0, depth_m)
        rows.append({"length_km": length_km, "depth_m": depth_m,
                     "period_hours": p, "reversals_per_day": 24.0 / p * 2.0})
    return rows


# M4: density current front speed (Froude form): U = Fr * sqrt(g' h),
# g' = g * drho/rho. Bounds transport competence and event duration for a
# turbidity current crossing a basin. Domain: dilute to moderately
# concentrated currents, Fr 0.7-1.2.
def density_current_speed(delta_rho, thickness_m, froude=1.0, rho=RHO_W):
    g_prime = G * delta_rho / rho
    return froude * math.sqrt(g_prime * thickness_m)


def event_deposit_mm(concentration_kg_m3, flow_thickness_m, deposition_fraction,
                     dry_bulk_density=1200.0):
    """Mass balance: solids per unit area in the flow, fraction deposited,
    converted to compacted-equivalent thickness. Hard upper bound when
    deposition_fraction = 1."""
    mass_per_area = concentration_kg_m3 * flow_thickness_m * deposition_fraction
    return mass_per_area / dry_bulk_density * 1000.0


# M5: preservation under erosion/redeposition. Each annual unit survives
# with probability p per subsequent event exposure; Monte Carlo with fixed
# seed. Shows counted units <= deposited units when loss dominates, and
# that duplication (redeposited couplets counted twice) needs a separate,
# evidenced term. Domain: independent survival, stated p.
def preservation_mc(n_units, survival_p, exposures=1, seed=51, trials=2000):
    rng = random.Random(seed)
    kept = []
    for _ in range(trials):
        k = sum(1 for _ in range(n_units) if rng.random() < survival_p ** exposures)
        kept.append(k)
    kept.sort()
    return {"median_kept": kept[trials // 2],
            "p05_kept": kept[int(trials * 0.05)],
            "p95_kept": kept[int(trials * 0.95)],
            "expected_kept": n_units * survival_p ** exposures}


# M6: composite accumulation accounting. Identity, no double counting:
#   counted = annual + subannual_event + duplicated - lost - merged
# Each term needs independent evidence; the identity alone assigns nothing.
# Compaction: decompacted thickness = compacted / (1 - porosity_loss).
def composite_accounting(annual, subannual_event, duplicated, lost, merged):
    return annual + subannual_event + duplicated - lost - merged


def decompacted_thickness_m(compacted_m, porosity_loss_fraction):
    if not 0.0 <= porosity_loss_fraction < 1.0:
        raise ValueError("porosity loss fraction must be in [0, 1)")
    return compacted_m / (1.0 - porosity_loss_fraction)


def accumulation_scenarios(years_list=(10000, 25000, 40000, 50000, 55000, 60000),
                           rates_mm_per_year=(0.05, 0.18, 0.5, 1.0, 2.0)):
    """Compacted thickness (m) for ordinary accumulation scenarios.
    0.18 mm/yr is the Bradley Green River mean couplet thickness, used as a
    rate marker, not as an annuality verdict."""
    return {y: {r: y * r / 1000.0 for r in rates_mm_per_year} for y in years_list}


def organic_budget_check(thickness_m, area_km2, organic_fraction, dry_density=1400.0):
    """Mass of organic matter in a laminated unit. Compare against any
    proposed production or transport supply; mass balance is a hard bound."""
    volume = thickness_m * area_km2 * 1e6
    return volume * dry_density * organic_fraction  # kg


if __name__ == "__main__":
    print("M1 settling from 30 m (quartz-density grains):")
    for r in m1_table():
        print("  d={diameter_um:>3} um  v={velocity_m_per_day:9.3f} m/day  "
              "t={settling_days_from_depth:10.2f} d  Re={particle_reynolds:.3f}  "
              "stokes_ok={stokes_domain_ok}".format(**r))
    print("M3 seiche bounds:")
    for r in m3_table():
        print("  L={length_km} km h={depth_m} m period={period_hours:.2f} h "
              "reversals/day={reversals_per_day:.1f}".format(**r))
    print("M6 accumulation scenarios, compacted metres:")
    for y, rates in accumulation_scenarios().items():
        print(" ", y, {r: round(v, 1) for r, v in rates.items()})
    for target, label in ((38000, "Suigetsu S38 duration estimate"), (40000, "Suigetsu S40 rounded span test"), (6000000, "Green River extrapolated-total stress test")):
        for years in (10000, 55000, 60000):
            mult, excess = required_multiplier(target, years)
            print(f"  {label} {target} over {years} yr: multiplier {mult:.2f}, excess {excess:.0f}")


# --- Extended development (2026-12-31): shared-parameter scenarios ---

SUIGETSU_SHARED = {
    "counted_fraction": 0.5,          # about half of annual cycles distinguishable
    "interp_uncertainty_low": -0.046, # Schlolaut et al. interpolation uncertainty
    "interp_uncertainty_high": 0.089,
    "event_layers_excluded": True,
    "radiocarbon_cut": True,          # practical limit is not interval support
}

def suigetsu_scenarios():
    """Three quantities that were conflated, kept distinct with shared
    parameters. S38 is the varve-based duration estimate. S40 is a rounded
    span used only as a capacity test. S50 is a basal-age marker near
    50 ka, which is a timescale position, not a duration or a count.
    Counted and interpolated units are reported separately; the split is
    derived from the shared counted_fraction, not a primary exact count."""
    out = {}
    for key, years, kind in (("S38_estimate", 38000, "duration_estimate"),
                             ("S40_rounded_span_test", 40000, "capacity_test_only"),
                             ("S50_basal_age_marker", 50000, "timescale_position_not_count")):
        counted = years * SUIGETSU_SHARED["counted_fraction"] if kind != "timescale_position_not_count" else None
        out[key] = {
            "years": years, "kind": kind,
            "counted_units_derived": counted,
            "interpolated_units_derived": (years - counted) if counted is not None else None,
            "duration_range": (years * (1 + SUIGETSU_SHARED["interp_uncertainty_low"]),
                               years * (1 + SUIGETSU_SHARED["interp_uncertainty_high"]))
                              if kind == "duration_estimate" else None,
            "shared": dict(SUIGETSU_SHARED),
        }
    return out


def green_river_stress_test(extrapolated_total=6000000, years_available=55000,
                            direct_interval_counts=(1238, 1661, 1160, 1568)):
    """Conditional extrapolation stress test, separated from direct counts
    and from any mechanism-defeat claim. The multiplier is valid only
    under the stated condition that the extrapolated total is treated as
    if counted. Direct tuff-bounded interval counts are returned
    unchanged and carry no total-duration inference by themselves."""
    mult, excess = required_multiplier(extrapolated_total, years_available)
    return {"condition": "extrapolated total treated as if counted",
            "extrapolated_total": extrapolated_total,
            "years_available": years_available,
            "multiplier": mult, "excess": excess,
            "direct_interval_counts": tuple(direct_interval_counts),
            "mechanism_defeat_claim": None}


def production_split(ordinary_years=0, ordinary_rate=1.0,
                     episodic_years=0, episodic_rate=0.0,
                     flood_years=0, flood_rate=0.0,
                     postflood_years=0, postflood_rate=1.0,
                     preservation=1.0, missing=0, merged=0, duplicated=0,
                     material_cap_units=None):
    """Local-time production split. Counted units at one locality equal
    preserved production summed over ordinary, episodic, Flood, and
    post-Flood terms, minus missing and merged units, plus duplicated
    units. Each term is separately evidenced or it stays zero. A material
    cap (facies, carbonate, organic, or clastic supply limit expressed in
    units) flags, but does not silently truncate, an over-cap total."""
    terms = {"ordinary": ordinary_years * ordinary_rate,
             "episodic": episodic_years * episodic_rate,
             "flood": flood_years * flood_rate,
             "postflood": postflood_years * postflood_rate}
    produced = sum(terms.values())
    counted = produced * preservation - missing - merged + duplicated
    return {"terms": terms, "produced": produced, "counted_local": counted,
            "preservation": preservation, "missing": missing,
            "merged": merged, "duplicated": duplicated,
            "over_material_cap": (material_cap_units is not None
                                  and counted > material_cap_units)}


def differential_preservation(years, centre_rate=1.0, margin_rate=1.0,
                              centre_preservation=1.0, margin_preservation=1.0,
                              centre_missing=0, margin_extra=0):
    """Same elapsed local time, unequal counts. Shows three distinct
    routes to a margin-minus-centre gradient: extra margin production,
    centre loss or merging, and differential preservation. Count
    inequality alone does not choose among them."""
    centre = years * centre_rate * centre_preservation - centre_missing
    margin = years * margin_rate * margin_preservation + margin_extra
    return {"years": years, "centre_counted": centre,
            "margin_counted": margin, "gradient": margin - centre,
            "ratio": (margin / centre) if centre else None}


RUBRIC_WEIGHTS = {1: 2, 2: 1, 3: 2, 4: 1, 5: 1, 6: 1, 7: 2, 8: 1, 9: 1, 10: 1}
RUBRIC_CAPS = {4: 1, 8: 1}  # thickness distribution and spectral structure

def rubric_report(scores):
    """Explicit limits for the plus/minus 8 rule. The threshold is an
    uncalibrated screening rule, not a probability and not calibrated on
    a blind set. Reports the weighted total, the maximum attainable from
    scored criteria, and the range still reachable from unscored
    criteria, so a partial table can never masquerade as a verdict."""
    total = 0; scored_max = 0
    for crit, score in scores.items():
        cap = RUBRIC_CAPS.get(crit, 2)
        if abs(score) > cap:
            raise ValueError(f"criterion {crit} capped at {cap}")
        total += score * RUBRIC_WEIGHTS[crit]
        scored_max += cap * RUBRIC_WEIGHTS[crit]
    unscored_max = sum(RUBRIC_CAPS.get(c, 2) * RUBRIC_WEIGHTS[c]
                       for c in RUBRIC_WEIGHTS if c not in scores)
    verdict = ("annual_supported" if total >= 8 and not unscored_max else
               "event_supported" if total <= -8 and not unscored_max else
               "indeterminate")
    return {"weighted_total": total, "scored_max": scored_max,
            "unscored_range": unscored_max,
            "reachable_range": (total - unscored_max, total + unscored_max),
            "threshold": 8, "calibrated": False, "verdict": verdict}
