from __future__ import annotations

from open_gov_refrigeration.utils import c_to_k, k_to_c, w_to_grains, btu_per_hr_from_kw, kw_from_btu_per_hr


def test_c_to_k() -> None:
    """Test Celsius to Kelvin conversion."""
    assert c_to_k(0.0) == 273.15
    assert c_to_k(25.0) == 298.15
    assert c_to_k(-10.0) == 263.15


def test_k_to_c() -> None:
    """Test Kelvin to Celsius conversion."""
    assert k_to_c(273.15) == 0.0
    assert k_to_c(298.15) == 25.0
    assert k_to_c(263.15) == -10.0


def test_w_to_grains() -> None:
    """Test humidity ratio to grains conversion."""
    w = 0.01
    grains = w_to_grains(w)
    assert grains > 0.0
    assert abs(grains - 112.54) < 1.0


def test_btu_per_hr_from_kw() -> None:
    """Test kW to Btu/hr conversion."""
    kW = 10.0
    btu_hr = btu_per_hr_from_kw(kW)
    assert btu_hr > 0.0
    assert abs(btu_hr - 34121.42) < 1.0


def test_kw_from_btu_per_hr() -> None:
    """Test Btu/hr to kW conversion."""
    btu_hr = 34121.42
    kW = kw_from_btu_per_hr(btu_hr)
    assert kW > 0.0
    assert abs(kW - 10.0) < 0.01
