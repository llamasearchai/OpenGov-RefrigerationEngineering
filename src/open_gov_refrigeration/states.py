from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Literal

StateCode = Literal["CA", "IN", "OH"]

@dataclass(frozen=True)
class StateProfile:
    code: StateCode
    name: str
    agencies: List[str]
    notes: str

def _ca() -> StateProfile:
    return StateProfile(
        code="CA",
        name="California",
        agencies=["Cal/OSHA", "Air Districts", "Local Building/Fire", "CEC"],
        notes="Ammonia PSM/RMP contexts and IIAR compliance; Title 24 energy and ASHRAE 90.1 considerations.",
    )

def _in_() -> StateProfile:
    return StateProfile(
        code="IN",
        name="Indiana",
        agencies=["Indiana DOL/IOSHA", "Local Building/Fire"],
        notes="IIAR/ASHRAE compliance and IMC/IFC adoption; utility energy incentive alignment possible.",
    )

def _oh() -> StateProfile:
    return StateProfile(
        code="OH",
        name="Ohio",
        agencies=["Ohio BBS", "Local Fire", "EPA (RMP as applicable)"],
        notes="Machinery room ventilation and detection per ASHRAE 15/IIAR 2; IMC/IFC adoption.",
    )

_REGISTRY: Dict[StateCode, StateProfile] = {"CA": _ca(), "IN": _in_(), "OH": _oh()}

def list_states() -> list[StateProfile]:
    return [p for _, p in sorted(_REGISTRY.items(), key=lambda kv: kv[0])]

def get_state(code: StateCode) -> StateProfile:
    if code not in _REGISTRY:
        raise KeyError(f"Unsupported state '{code}'. Supported: {', '.join(_REGISTRY.keys())}")
    return _REGISTRY[code]
