from __future__ import annotations

from dataclasses import dataclass

from .psychro import humidity_ratio, enthalpy_kj_per_kg

@dataclass(frozen=True)
class CoilAirState:
    T_c: float
    RH: float

@dataclass(frozen=True)
class CoilLoadResult:
    sensible_kw: float
    latent_kw: float
    total_kw: float
    SHR: float

def coil_load_kw(enter: CoilAirState, leave: CoilAirState, m_dot_air_kg_s: float) -> CoilLoadResult:
    """
    Estimate coil sensible/latent via enthalpy and sensible from temperature.
    Uses moist air enthalpy difference for total.
    """
    w_in = humidity_ratio(enter.T_c, enter.RH)
    w_out = humidity_ratio(leave.T_c, leave.RH)
    h_in = enthalpy_kj_per_kg(enter.T_c, w_in)
    h_out = enthalpy_kj_per_kg(leave.T_c, w_out)
    total_kW = m_dot_air_kg_s * (h_in - h_out) / 1.0  # kJ/s = kW
    sensible_kW = m_dot_air_kg_s * 1.006 * (enter.T_c - leave.T_c)
    latent_kW = max(0.0, total_kW - sensible_kW)
    SHR = 0.0 if total_kW <= 0 else max(0.0, min(1.0, sensible_kW / total_kW))
    return CoilLoadResult(sensible_kw=float(sensible_kW), latent_kw=float(latent_kW), total_kw=float(total_kW), SHR=float(SHR))
