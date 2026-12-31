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
    for target, label in ((50000, "Suigetsu-scale count"), (6000000, "Green River-scale count")):
        for years in (10000, 55000, 60000):
            mult, excess = required_multiplier(target, years)
            print(f"  {label} {target} over {years} yr: multiplier {mult:.2f}, excess {excess:.0f}")
