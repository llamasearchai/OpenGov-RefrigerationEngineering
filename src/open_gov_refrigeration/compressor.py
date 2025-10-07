from __future__ import annotations

from dataclasses import dataclass

from .utils import c_to_k

# Approx enthalpy lifts for screening (kJ/kg), to be replaced with refrigerant property lookups in detailed design
DELTA_H_EVAP_KJ_PER_KG = {
    "NH3": 1150.0,  # indicative: vaporization + superheat margin (screening only)
    "CO2": 350.0,
    "HFC": 200.0,
}

@dataclass(frozen=True)
class CompressorInputs:
    Q_evap_kW: float
    T_evap_C: float
    T_cond_C: float
    refrigerant: str = "NH3"
    eta_carnot: float = 0.4  # screening efficiency factor

@dataclass(frozen=True)
class CompressorResult:
    m_dot_kg_s: float
    COP: float
    power_kW: float

def screen_compressor(inp: CompressorInputs) -> CompressorResult:
    if inp.Q_evap_kW <= 0:
        raise ValueError("Q_evap_kW must be > 0")
    Te = c_to_k(inp.T_evap_C)
    Tc = c_to_k(inp.T_cond_C)
    if Tc <= Te:
        raise ValueError("T_cond must exceed T_evap")
    COP = inp.eta_carnot * (Te / (Tc - Te))
    COP = max(0.1, COP)
    dh = DELTA_H_EVAP_KJ_PER_KG.get(inp.refrigerant.upper(), DELTA_H_EVAP_KJ_PER_KG["NH3"])
    m_dot = inp.Q_evap_kW / dh  # kW over (kJ/kg) = kg/s
    power = inp.Q_evap_kW / COP
    return CompressorResult(m_dot_kg_s=float(m_dot), COP=float(COP), power_kW=float(power))
