from __future__ import annotations

from dataclasses import dataclass

@dataclass(frozen=True)
class UALoad:
    U_W_m2K: float
    area_m2: float
    deltaT_K: float

def ua_watts(load: UALoad) -> float:
    return float(load.U_W_m2K * load.area_m2 * load.deltaT_K)

def infiltration_cfm_from_ach(ACH: float, volume_ft3: float) -> float:
    """
    CFM = ACH * volume / 60.
    """
    if ACH < 0 or volume_ft3 <= 0:
        raise ValueError("ACH >=0 and volume > 0")
    return float(ACH * volume_ft3 / 60.0)

def infiltration_sensible_btu_per_hr(CFM: float, T_out_F: float, T_in_F: float) -> float:
    """
    Sensible load ≈ 1.08 * CFM * ΔT (Btu/hr).
    """
    return float(1.08 * CFM * (T_out_F - T_in_F))

@dataclass(frozen=True)
class ProductLoad:
    mass_kg: float
    cp_kj_per_kgK: float
    deltaT_K: float
    freezing_load_kj: float = 0.0  # optional phase change

def product_load_kw(p: ProductLoad) -> float:
    Q_kJ = p.mass_kg * p.cp_kj_per_kgK * p.deltaT_K + p.freezing_load_kj
    return float(Q_kJ / 3600.0)
