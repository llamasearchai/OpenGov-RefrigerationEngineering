from __future__ import annotations

from open_gov_refrigeration.psychro import humidity_ratio, enthalpy_kj_per_kg, dewpoint_c

def test_psychro_consistent() -> None:
    w = humidity_ratio(25.0, 0.5)
    h = enthalpy_kj_per_kg(25.0, w)
    Tdp = dewpoint_c(25.0, 0.5)
    assert 0.0 < w < 0.03
    assert h > 0.0
    assert 0.0 < Tdp < 25.0
