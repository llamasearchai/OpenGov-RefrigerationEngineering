from __future__ import annotations

P_ATM_PA = 101325.0
RHO_AIR = 1.2          # kg/m3 (approx)
CP_AIR_KJ_PER_KGK = 1.006
H_FG_WATER_KJ_PER_KG = 2501.0

def c_to_k(T_c: float) -> float:
    return float(T_c + 273.15)

def k_to_c(T_k: float) -> float:
    return float(T_k - 273.15)

def w_to_grains(w: float) -> float:
    # grains per lb dry air
    return float(w * 7000.0 / 0.62198)

def btu_per_hr_from_kw(kW: float) -> float:
    return float(kW * 3412.142)

def kw_from_btu_per_hr(btu_hr: float) -> float:
    return float(btu_hr / 3412.142)
