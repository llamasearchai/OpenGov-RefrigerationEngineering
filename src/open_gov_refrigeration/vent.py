from __future__ import annotations

from dataclasses import dataclass

@dataclass(frozen=True)
class Room:
    length_ft: float
    width_ft: float
    height_ft: float

def volume_ft3(r: Room) -> float:
    return float(r.length_ft * r.width_ft * r.height_ft)

@dataclass(frozen=True)
class VentResult:
    cfm_ach: float
    cfm_area: float
    cfm_required: float

def machinery_room_vent_cfm(room: Room, ach: float = 30.0, area_cfm_per_ft2: float = 1.0) -> VentResult:
    """
    Screening ventilation rate: max(ACH-based, area-based).
    Configure per AHJ/standard. Not a substitute for ASHRAE 15/IIAR 2 calcs.
    """
    vol = volume_ft3(room)
    cfm_ach = ach * vol / 60.0
    area = room.length_ft * room.width_ft
    cfm_area = area * area_cfm_per_ft2
    return VentResult(cfm_ach=float(cfm_ach), cfm_area=float(cfm_area), cfm_required=float(max(cfm_ach, cfm_area)))
