from __future__ import annotations

import pytest

from open_gov_refrigeration.relief import ReliefScreenInputs, relief_screen
from open_gov_refrigeration.vent import Room, machinery_room_vent_cfm


def test_relief_and_vent() -> None:
    """Test basic relief and ventilation calculations."""
    r = relief_screen(ReliefScreenInputs(wetted_area_m2=10.0))
    assert r.m_dot_kg_s > 0.0
    v = machinery_room_vent_cfm(Room(20.0, 15.0, 10.0))
    assert v.cfm_required > 0.0


def test_relief_invalid_area() -> None:
    """Test relief screen with invalid area raises error."""
    with pytest.raises(ValueError, match="Invalid inputs"):
        relief_screen(ReliefScreenInputs(wetted_area_m2=0.0))


def test_relief_invalid_heat_flux() -> None:
    """Test relief screen with invalid heat flux raises error."""
    with pytest.raises(ValueError, match="Invalid inputs"):
        relief_screen(ReliefScreenInputs(wetted_area_m2=10.0, heat_flux_kW_m2=0.0))


def test_relief_invalid_latent_heat() -> None:
    """Test relief screen with invalid latent heat raises error."""
    with pytest.raises(ValueError, match="Invalid inputs"):
        relief_screen(ReliefScreenInputs(wetted_area_m2=10.0, h_fg_kJ_kg=0.0))


def test_relief_custom_parameters() -> None:
    """Test relief screen with custom parameters."""
    r = relief_screen(ReliefScreenInputs(wetted_area_m2=15.0, heat_flux_kW_m2=60.0, h_fg_kJ_kg=1400.0))
    assert r.m_dot_kg_s > 0.0
    assert "IIAR" in r.notes


def test_vent_area_rule_dominates() -> None:
    """Test ventilation where area rule dominates."""
    # Small room with low height, area rule should dominate
    v = machinery_room_vent_cfm(Room(100.0, 100.0, 8.0), ach=10.0, area_cfm_per_ft2=2.0)
    assert v.cfm_required == v.cfm_area
    assert v.cfm_area > v.cfm_ach


def test_vent_ach_rule_dominates() -> None:
    """Test ventilation where ACH rule dominates."""
    # Tall room with high ACH
    v = machinery_room_vent_cfm(Room(20.0, 15.0, 20.0), ach=40.0, area_cfm_per_ft2=0.5)
    assert v.cfm_required == v.cfm_ach
    assert v.cfm_ach > v.cfm_area