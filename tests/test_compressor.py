from __future__ import annotations

import pytest

from open_gov_refrigeration.compressor import CompressorInputs, screen_compressor


def test_compressor_screening() -> None:
    """Test basic compressor screening."""
    res = screen_compressor(CompressorInputs(Q_evap_kW=100.0, T_evap_C=-10.0, T_cond_C=35.0, refrigerant="NH3", eta_carnot=0.4))
    assert res.COP > 0.0
    assert res.power_kW > 0.0
    assert res.m_dot_kg_s > 0.0


def test_compressor_zero_load() -> None:
    """Test compressor with zero load raises error."""
    with pytest.raises(ValueError, match="Q_evap_kW must be > 0"):
        screen_compressor(CompressorInputs(Q_evap_kW=0.0, T_evap_C=-10.0, T_cond_C=35.0))


def test_compressor_invalid_temps() -> None:
    """Test compressor with invalid temperatures raises error."""
    with pytest.raises(ValueError, match="T_cond must exceed T_evap"):
        screen_compressor(CompressorInputs(Q_evap_kW=100.0, T_evap_C=35.0, T_cond_C=35.0))


def test_compressor_co2() -> None:
    """Test compressor with CO2 refrigerant."""
    res = screen_compressor(CompressorInputs(Q_evap_kW=100.0, T_evap_C=-10.0, T_cond_C=35.0, refrigerant="CO2"))
    assert res.COP > 0.0
    assert res.power_kW > 0.0


def test_compressor_hfc() -> None:
    """Test compressor with HFC refrigerant."""
    res = screen_compressor(CompressorInputs(Q_evap_kW=100.0, T_evap_C=-10.0, T_cond_C=35.0, refrigerant="HFC"))
    assert res.COP > 0.0
    assert res.power_kW > 0.0