from __future__ import annotations

from dataclasses import dataclass

@dataclass(frozen=True)
class ReliefScreenInputs:
    wetted_area_m2: float
    heat_flux_kW_m2: float = 55.0   # screening surrogate for fire case
    h_fg_kJ_kg: float = 1300.0      # latent (NH3 ~ 1369 at 0 C; screening)

@dataclass(frozen=True)
class ReliefScreenResult:
    m_dot_kg_s: float
    notes: str

def relief_screen(inp: ReliefScreenInputs) -> ReliefScreenResult:
    """
    Screening-only vaporization rate for fire case. NOT FOR CODE COMPLIANCE.
    Follow IIAR/NFPA/device manufacturer for real sizing.
    """
    if inp.wetted_area_m2 <= 0 or inp.heat_flux_kW_m2 <= 0 or inp.h_fg_kJ_kg <= 0:
        raise ValueError("Invalid inputs.")
    Q_kW = inp.wetted_area_m2 * inp.heat_flux_kW_m2
    m = (Q_kW * 1000.0) / inp.h_fg_kJ_kg  # kJ/s over kJ/kg
    note = "Screening only. Use IIAR/NFPA and device data for relief sizing."
    return ReliefScreenResult(m_dot_kg_s=float(m), notes=note)
