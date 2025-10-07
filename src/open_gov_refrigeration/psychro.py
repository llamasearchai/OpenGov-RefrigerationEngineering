from __future__ import annotations

import math

from .utils import P_ATM_PA

def p_ws_pa(T_c: float) -> float:
    """
    Tetens saturation pressure over water in Pa.
    """
    return float(610.78 * math.exp(17.27 * T_c / (T_c + 237.3)))

def humidity_ratio(T_c: float, RH_frac: float, p_atm_pa: float = P_ATM_PA) -> float:
    """
    Humidity ratio w [kg/kg dry air].
    """
    RH = max(0.0, min(1.0, RH_frac))
    pws = p_ws_pa(T_c)
    pw = RH * pws
    return float(0.62198 * pw / max(1e-6, (p_atm_pa - pw)))

def enthalpy_kj_per_kg(T_c: float, w: float) -> float:
    """
    Moist air enthalpy (kJ/kg dry air) approximate.
    """
    return float(1.006 * T_c + w * (2501.0 + 1.86 * T_c))

def dewpoint_c(T_c: float, RH_frac: float) -> float:
    """
    Approx inverse Tetens for dew point.
    """
    RH = max(1e-6, min(1.0, RH_frac))
    pws = p_ws_pa(T_c)
    pw = RH * pws
    # Invert Tetens
    a = 17.27
    b = 237.3
    alpha = math.log(max(1e-6, pw / 610.78))
    Tdp = (b * alpha) / (a - alpha)
    return float(Tdp)
