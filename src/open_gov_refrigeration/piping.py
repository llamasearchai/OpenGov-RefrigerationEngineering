from __future__ import annotations

import math
from dataclasses import dataclass

@dataclass(frozen=True)
class LineDropInputs:
    mass_flow_kg_s: float
    rho_kg_m3: float
    mu_Pa_s: float
    D_m: float
    L_m: float
    f: float = 0.02
    K_minor: float = 0.0

@dataclass(frozen=True)
class LineDropResult:
    dp_Pa: float
    v_mps: float
    Re: float

def line_pressure_drop(inp: LineDropInputs) -> LineDropResult:
    if inp.D_m <= 0 or inp.L_m < 0 or inp.rho_kg_m3 <= 0 or inp.mu_Pa_s <= 0:
        raise ValueError("Invalid inputs.")
    A = math.pi * (inp.D_m ** 2) / 4.0
    v = inp.mass_flow_kg_s / (inp.rho_kg_m3 * A)
    Re = inp.rho_kg_m3 * v * inp.D_m / inp.mu_Pa_s
    dp_fric = inp.f * (inp.L_m / inp.D_m) * 0.5 * inp.rho_kg_m3 * (v ** 2)
    dp_minor = inp.K_minor * 0.5 * inp.rho_kg_m3 * (v ** 2)
    return LineDropResult(dp_Pa=float(dp_fric + dp_minor), v_mps=float(v), Re=float(Re))
